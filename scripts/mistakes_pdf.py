"""The mistakes found in published papers and databases as one PDF, grouped by type.

Everything is read from docs/PAPER_DISCREPANCIES.md, scout/database-discrepancies.tsv, scout/mistakes_reported.yaml (other teams' counts), the corpus notes and the modules'
validation.csv; no count is typed here. It refuses when the list's own table by type does not cover its entries.

    uv run --no-project --with playwright --with pyyaml --with markdown-it-py python scripts/mistakes_pdf.py OUT.pdf
"""

from __future__ import annotations

import csv
import html
import os
import re
import sys
from datetime import date
from pathlib import Path

import yaml
from markdown_it import MarkdownIt

REPO = Path(__file__).resolve().parent.parent
FIELDS = ("Where", "Printed", "Probably should say", "How we know")
INLINE = MarkdownIt()


def entries(text: str) -> dict[int, dict[str, str]]:
    out = {}
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        number, title = re.match(r"(\d+)\. (.+)", block).groups()
        fields = dict(re.findall(r"^- \*\*(.+?):\*\* (.+)$", block, flags=re.M))
        out[int(number)] = {"title": title, **fields}
    return out


def types(text: str) -> dict[str, list[int]]:
    table = text.split("**By type**")[1].split("**How to read")[0]
    rows = re.findall(r"^\| ([^|*]+?) \| \d+ \| \d+ \| ([\d, ]+) \|$", table, flags=re.M)
    return {name: [int(n) for n in numbers.split(",")] for name, numbers in rows}


def paper(e: dict[str, str]) -> str:
    return e["Paper"].split(", PMID")[0].split(", DOI")[0]


def link(e: dict[str, str]) -> str:
    doi, pmid = re.search(r"DOI (\S+)", e["Paper"]), re.search(r"PMID (\d+)", e["Paper"])
    return f"https://doi.org/{doi[1]}" if doi else f"https://pubmed.ncbi.nlm.nih.gov/{pmid[1]}/"


def said(s: str) -> str:
    s = s.replace("the curator read", "we read")
    s = INLINE.renderInline(s)
    return s[0].upper() + s[1:]


def result(e: dict[str, str]) -> bool:
    return "change" in e["Class"]


def table(head: list[str], rows: list[list], last: bool = False) -> str:
    cells = lambda r, t: "<tr>" + "".join(f"<{t}>{c}</{t}>" for c in r) + "</tr>"
    body = [cells(r, "td") for r in rows]
    if last:
        body[-1] = body[-1].replace("<tr>", '<tr class="sum">')
    return f"<table><thead>{cells(head, 'th')}</thead><tbody>{''.join(body)}</tbody></table>"


def page() -> str:
    text = (REPO / "docs/PAPER_DISCREPANCIES.md").read_text()
    all_, kinds = entries(text), types(text)
    standing = {n: e for n, e in all_.items() if e["State"] != "withdrawn"}
    listed = sorted(n for ns in kinds.values() for n in ns)
    if listed != sorted(standing):
        sys.exit(f"the table by type and the entries differ: {sorted(set(listed) ^ set(standing))}")
    checked = {n for n, e in standing.items() if e["State"] == "checked"}
    suspected = set(standing) - checked
    heads = [yaml.safe_load(p.read_text().split("---")[1]) for p in (REPO / "corpus").glob("*.md")]
    depth = {str(h["pmid"]): h["depth"] for h in heads if h.get("pmid")}
    full = {p for p, d in depth.items() if d in ("full_text", "supplement")}
    abstracts = sum(d == "abstract" for d in depth.values())
    papers = {paper(standing[n]) for n in checked}
    pmids = {m[1] for n in checked if (m := re.search(r"PMID (\d+)", standing[n]["Paper"]))}
    hit = pmids & full
    with (REPO / "scout/database-discrepancies.tsv").open() as fh:
        records = list(csv.DictReader(fh, delimiter="\t"))
    sure = [r for r in records if "confirmed by" in r["state"] and "on hold" not in r["state"]]
    if other := [r["record"] for r in records if r not in sure and not r["state"].startswith("open") and "on hold" not in r["state"]
                 and "waits for a second reader" not in r["state"].replace("the second", "a second")]:
        sys.exit(f"a database record is confirmed, open or waits for a second reader, and these are none of them: {other}")
    compared = sum(r["status"] in ("agrees", "p_differs") for f in (REPO / "modules").glob("*/validation.csv")
                   for r in csv.DictReader(f.open()))

    o = [f"<h1>Mistakes found in published papers and databases</h1><p class=by>just-dna-curation, {date.today():%d %B %Y}</p>"]
    o.append(f"<p><b>We found {len(checked)} confirmed mistakes in {len(papers)} published papers, and {len(suspected)} more are "
             f"suspected.</b> {sum(result(standing[n]) for n in checked)} of the confirmed ones change a result, such as which "
             f"version of a gene raises a risk. In the records of two databases we confirmed {len(sure)} and suspect {len(records) - len(sure)} more. The counts of our other teams follow after them.</p>")
    o.append("<h2>Papers, by type of mistake</h2>")
    rows = [[k, len(checked & set(ns)), len(suspected & set(ns)), sum(result(standing[n]) for n in ns if n in checked)]
            for k, ns in kinds.items()]
    rows.append(["All", *(sum(r[i] for r in rows) for i in (1, 2, 3))])
    o.append(table(["What is wrong", "Confirmed", "Suspected", "Confirmed ones that change a result"], rows, True))
    o.append("<p><b>Confirmed</b> means that a second reader saw the contradiction in the paper. It does not mean that the "
             "authors agree: none has been asked yet. <b>Suspected</b> means that the second check, or an explanation only "
             "the authors can give, is still missing.</p>")
    o.append("<h2>Out of how many papers</h2>")
    o.append(table(["Papers in our notes", "How many", "With a confirmed mistake"],
                   [["Read in full", len(full), len(hit)], ["Only the abstract read", abstracts, len(pmids & set(depth)) - len(hit)]]))
    o.append(f"<p>That is about {100 * len(hit) / len(full):.0f} in 100 papers read in full. The true share may be higher: we read "
             "the papers to build gene modules and did not check every table for mistakes. "
             f"Papers with a confirmed mistake and no reading note, left out of this share: {len(papers) - len(hit)}.</p>")
    o.append("<h2>Databases</h2><p>One reader found each of these by comparing the record with the paper behind it or with the genome. A confirmed one "
             "was checked by a second reader. A suspected one was not yet, so some may turn out to be our own error.</p>")
    o.append(table(["Database", "Confirmed", "Suspected", "What does not fit"], [
        ["OMIA, inherited traits of animals", *(sum(r["database"] == "OMIA" and (r in sure) == c for r in records) for c in (True, False)), "The record of a dog variant differs from its paper, or from what the genome allows. Most often a residue name was turned into the wrong letter."],
        *([html.escape(r["database"]), int(r in sure), int(r not in sure), said(f"{r['record']}: {r['kind']}")] for r in records if r["database"] != "OMIA")]))
    o.append(f"<p>We compared {compared} results of the GWAS Catalog with our own rows. Where the probabilities differ, we "
             "read the papers: they print both numbers, from two analyses, so none of those is a mistake.</p>")
    told = yaml.safe_load((REPO / "scout/mistakes_reported.yaml").read_text())
    for t in told["sections"]:
        sums = [sum(r[i] for r in t["rows"]) for i in (1, 2)]
        if not all(re.search(rf"\b{n}\b", t["finding"]) for n in sums):
            sys.exit(f"{t['title']}: its finding does not state the sums of its own table, {sums}")
        o.append(f"<h2>{html.escape(t['title'])}</h2><p><b>{html.escape(t['finding'])}</b> Counted by {t['reported_by']}, "
                 f"{t['reported']:%d %B %Y}; <a href='{html.escape(t['source'])}'>{html.escape(t['source_says'])}</a>.</p>")
        o.append(table(t["columns"], [*t["rows"], ["All", *sums, *[""] * (len(t["columns"]) - 3)]], True))
        o.append("<ul>" + "".join(f"<li>{html.escape(n)}</li>" for n in t["notes"]) + "</ul>")
    if told["waiting"]:
        o.append("<h2>Still missing from this document</h2><ul>" + "".join(f"<li>{html.escape(w)}: asked, no answer yet</li>" for w in told["waiting"]) + "</ul>")
    for i, (kind, ns) in enumerate(kinds.items()):
        o.append(f"<h2{' class=new' if not i else ''}>{kind}</h2>")
        for n in sorted(ns, key=lambda n: (n not in checked, not result(standing[n]), n)):
            e = standing[n]
            tags = f"<span class={'ok' if n in checked else 'may'}>{'Confirmed' if n in checked else 'Suspected'}</span>"
            tags += "<span class=res>Changes a result</span>" if result(e) else "<span class=minor>Minor</span>"
            o.append(f"<section><h3>{said(e['title'])}</h3><p class=meta>{tags} <a href='{html.escape(link(e))}'>{html.escape(paper(e))}</a></p><dl>"
                     + "".join(f"<dt>{f}</dt><dd>{said(e[f])}</dd>" for f in FIELDS) + "</dl></section>")
    gone = [e for e in all_.values() if e["State"] == "withdrawn"]
    o.append("<h2>Looked at, and no mistake shown</h2><ul>" + "".join(f"<li>{said(e['title'])} ({html.escape(paper(e))})</li>" for e in gone) + "</ul>")
    return f"<!doctype html><html lang=en><meta charset=utf-8><title>Mistakes found in published papers and databases</title><style>{CSS}</style>{''.join(o)}</html>"


CSS = """
body{font:10.5pt/1.45 'DejaVu Sans',Arial,sans-serif;color:#1c2330}h1{font-size:19pt;line-height:1.2;margin:0}
.by{color:#5b6475;margin:.2em 0 1.2em}h2{font-size:13.5pt;margin:1.5em 0 .5em;break-after:avoid}h2.new{break-before:page}
h3{font-size:11pt;margin:0 0 .25em}table{border-collapse:collapse;width:100%;margin:.6em 0}th{text-align:left;background:#eef1f6}
th,td{padding:.4em .6em;border-bottom:1px solid #d5dae3;vertical-align:top}.sum td{font-weight:bold;border-top:2px solid #8892a5}
section{break-inside:avoid;border-left:3px solid #c3cad8;padding:.1em 0 .1em .9em;margin:0 0 1.2em}.meta{margin:0 0 .4em}
.meta span{font-size:8.5pt;padding:.1em .5em;border-radius:3px;margin-right:.4em}.ok{background:#d9efdf}.may{background:#fdeecb}
.res{background:#f8d9d6}.minor{background:#e8ebf0}dl{display:grid;grid-template-columns:8.5em 1fr;gap:.2em .8em;margin:0;font-size:9.5pt}
dt{color:#5b6475}dd{margin:0;overflow-wrap:anywhere}a{color:#1f4f9e}
"""


def main() -> None:
    out = Path(sys.argv[1])
    from playwright.sync_api import sync_playwright
    proxy = os.environ.get("https_proxy")
    with sync_playwright() as p:
        browser = p.chromium.launch(**({"proxy": {"server": proxy}} if proxy else {}))
        tab = browser.new_page()
        tab.set_content(page())
        tab.pdf(path=str(out), format="A4", print_background=True, margin=dict(top="18mm", bottom="18mm", left="17mm", right="17mm"),
                display_header_footer=True, header_template="<span></span>",
                footer_template="<div style='font-size:8px;width:100%;text-align:center'><span class=pageNumber></span> / <span class=totalPages></span></div>")
        browser.close()
    print(out)


if __name__ == "__main__":
    main()
