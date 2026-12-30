"""The article cache: an article's text fetched from Europe PMC into `$CURATION_CACHE/<key>.txt`, with a sidecar
`<key>.source.json` saying what was fetched (the open-access full text, or the abstract only), when, and the
text's sha256, so a text and a sidecar that do not belong together are seen.

The text is the article's, not ours: it stays in the cache, never in the repository, a message or an issue.
Ported from longevity-loci's `loci fetch`; the service's base address is a parameter, so the tests serve answers
from a local HTTP server and the code that reads them runs whole."""

from __future__ import annotations

import hashlib
import html
import http.client
import json
import logging
import os
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum
from pathlib import Path

log = logging.getLogger(__name__)

EUROPE_PMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
SEARCH = "{base}/search?query=EXT_ID:{pmid}%20AND%20SRC:{src}&resultType=core&format=json"
PREPRINT = re.compile(r"^PPR\d+$")  # a preprint's Europe PMC id; its text, where Europe PMC holds one, is JATS as an article's
FULLTEXT = "{base}/{pmcid}/fullTextXML"
# NCBI's own copy of a PMC article: it serves the JATS of many an article Europe PMC holds as not open access (an
# author manuscript, a free-to-read article), and says so with no <body> where the publisher forbids it
NCBI_EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
PMC_EFETCH = "{ncbi}?db=pmc&id={number}"
RETRYABLE_HTTP = frozenset({408, 425, 429, 500, 502, 503, 504})
# Europe PMC serves an open-access article's supplementary files as one archive, under the PMC id alone: neither
# `MED/<pmid>` nor `PMC/<pmcid>` is that path (both answer 404), and an article it holds but does not call open
# access answers 200 with an XML error in place of the archive, so the body is what says whether a fetch worked
# `includeInlineImage=false` keeps the article's own figures out of the archive: without it one paper's
# supplement came as three megabytes of gifs and jpgs with two real files among them (PMC3258128, measured)
SUPPLEMENTARY = "{base}/{pmcid}/supplementaryFiles?includeInlineImage=false"
# PMC's open-data store: the files of an article PMC holds as open access, one by one, under `<PMC id>.<version>/`.
# Asked between Europe PMC's archive and the publisher (RM47): on Cho 2024 (PMC11043400) the archive broke off three
# times where this store served each file. An article it does not hold lists no file at all, which is an answer of
# its own and says nothing about the publisher.
OPEN_DATA = "https://pmc-oa-opendata.s3.amazonaws.com"
OPEN_DATA_LIST = "{store}/?list-type=2&prefix={pmcid}."  # the dot ends the id: PMC110434 is not PMC11043400
PICTURES = (".jpg", ".jpeg", ".gif", ".png", ".tif", ".tiff")  # the article's figures, in the same folder
# The publisher's own route, for the paywalled article Europe PMC will not serve a supplement for — the case RM40
# was written about. The path is built from the publisher's own identifier for the article, which Crossref carries
# as `alternative-id` (Elsevier's PII), never from anything we invent: the host keys an article's supplementary
# files by that identifier, so a file answering under it is that article's, and a path with the wrong index or the
# wrong extension answers 404 rather than something else's file.
CROSSREF = "https://api.crossref.org/works"
ELSEVIER_CDN = "https://ars.els-cdn.com/content/image"
# by DOI prefix, which is exact, rather than by a publisher's name; only a prefix a route was measured on is here
PUBLISHER_BY_PREFIX = {"10.1016": "elsevier", "10.1038": "springer_nature"}
# Springer Nature (measured 2026-12-30 on Nikpay 2015, DOI 10.1038/ng.3396): the files sit on a static host under the
# article's DOI, named `<journal>_<year>_<identifier>_MOESM<N>_ESM.<ext>`. The journal's number and the year are
# nowhere in Crossref's record, and the numbering does not start at one (that paper's run 54 to 58), so a path
# cannot be built and a scan would be a crawl. The article's own page names its files, so that one page is read,
# through the DOI resolver, and only links under this article's DOI are taken from it.
DOI_RESOLVER = "https://doi.org"
SPRINGER_ESM = "https://static-content.springer.com/esm"
SUPPLEMENT_EXTENSIONS = (".pdf", ".xlsx", ".xls", ".docx", ".doc", ".zip")
# The numbering has gaps: Walsh 2014's files are mmc4 to mmc7 while mmc1 to mmc3 answer 404, so a scan that
# stopped at the first miss would find nothing at all. Nothing in the numbering says where it ends either, so the
# whole small range is asked and no miss is read as the end. That is at most ten indices for one article a curator
# is going after, each index stopping at the extension that answers: one article's own files, never a crawl.
SUPPLEMENT_INDICES = 10
SUPPLEMENT_MAX_BYTES = 64 * 1024 * 1024
USER_AGENT = "curate/1 (just-dna-curation; one article at a time)"


class Source(StrEnum):
    FULL_TEXT = "full_text"
    ABSTRACT = "abstract"


class Supplement(StrEnum):
    """What is known about the article's supplementary files, which is never the same as whether it has any (RM40).

    `NOT_IN_EUROPEPMC` is the one that misleads if it is read as "no supplement": Europe PMC answers `hasSuppl: N`
    for Walsh 2014 (PMID 24528593), whose Supplementary Table 3 the publisher serves openly to anyone who asks for
    it. The field says what Europe PMC holds, and nothing about the publisher."""

    IN_HAND = "in_hand"  # fetched into the cache beside the text
    HELD = "held"  # Europe PMC holds supplementary files for this article; `fetch --supplement` brings them
    NOT_IN_EUROPEPMC = "not_in_europepmc"  # Europe PMC holds none; the publisher may still serve one
    UNKNOWN = "unknown"  # nothing was asked, or the answer did not say
    UNREACHABLE = "unreachable"  # asked for, and the archive did not arrive whole: retry, it says nothing else


class Outcome(StrEnum):
    FETCHED = "fetched"
    NOT_FOUND = "not_found"  # Europe PMC holds no record of the PMID
    NO_TEXT = "no_text"  # a record, with neither an open full text nor an abstract
    UNREACHABLE = "unreachable"  # no answer, or a busy or failing service: retryable, says nothing of the article
    REFUSED = "refused"  # the service refused the request (a 4xx): not retryable as it stands
    MALFORMED = "malformed"  # an answer that is not what the service sends (a proxy's page, a changed schema)


@dataclass(frozen=True)
class Fetched:
    outcome: Outcome
    key: str
    source: Source | None = None
    title: str | None = None
    detail: str = ""
    supplement: Supplement = Supplement.UNKNOWN
    supplement_files: tuple[str, ...] = ()  # the names inside the fetched archive, listed and never extracted
    supplement_from: str | None = None  # who served them: "europepmc", "pmc-open-data", or "publisher" for its own host
    supplement_detail: str = ""  # why the publisher's route found none, where it was asked and found none
    open_data_detail: str = ""  # why PMC's open-data store gave none, or not all, where it was asked
    kept: str = ""  # why the text already in the cache stayed, where only the abstract arrived this time
    doi: str | None = None  # the article's own identifier, so a reading that stops here is told where to go next

    def __bool__(self) -> bool:
        return self.outcome is Outcome.FETCHED


@dataclass(frozen=True)
class _Reply:
    outcome: Outcome | None  # None: the body is there
    body: bytes = b""
    status: int | None = None
    detail: str = ""


# A markup tag: a name after the bracket. A bare "<" in an abstract's text ("P<0.001 ... HR >1") is no tag, and a
# looser pattern cut everything from it to the next ">" (Benn 2019's abstract, 2026-11-14).
TAG = re.compile(r"</?[A-Za-z][\w:.-]*(?:\s[^<>]*)?/?>|<[?!][^>]*>")


def strip_tags(text: str) -> str:
    """Markup removed, entities decoded; a "<" or ">" that opens no tag kept."""
    return html.unescape(TAG.sub("", text))


def jats_to_text(xml: str) -> str:
    """JATS as plain text: a table cell ends in a tab, a row, paragraph, title or section in a line break."""
    xml = re.sub(r"<(ref-list|back)\b.*?</\1>", "", xml, flags=re.S)
    xml = re.sub(r"</(td|th)>", "\t", xml)
    xml = re.sub(r"</(tr|p|title|sec|caption|label)>", "\n", xml)
    return strip_tags(xml)


def _get(url: str, timeout: float, body: bytes | None = None, method: str | None = None) -> bytes:
    """A GET, or with `body` a POST of JSON (a GraphQL API that answers no GET); `method` for a HEAD.

    Every request says what the client is. The library's own default (`Python-urllib/3.13`) is refused 403 by the
    publisher's static host, where the same request with any ordinary name is served (measured 2026-12-24), so a
    silent client made the supplement rung find nothing at all on the paper it was written for. The name says the
    tool and nothing about the person running it."""
    headers = {"User-Agent": USER_AGENT}
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _request(url: str, timeout: float, body: bytes | None = None, method: str | None = None) -> _Reply:
    """One GET (or POST of `body`, or a HEAD), its failure sorted by what the caller should do next."""
    try:
        return _Reply(None, _get(url, timeout, body, method) if body is not None else _get(url, timeout, method=method))
    except urllib.error.HTTPError as e:
        kind = Outcome.UNREACHABLE if e.code in RETRYABLE_HTTP else Outcome.REFUSED
        return _Reply(kind, status=e.code, detail=f"HTTP {e.code} from {url}")
    except (OSError, TimeoutError, http.client.HTTPException) as e:
        # URLError, a reset or a timeout while reading, and a body that stopped early: `IncompleteRead` is an
        # HTTPException rather than an OSError, so it fell through this and crashed a run of three PMIDs that each
        # finished when run alone (the scout, 2026-12-24). A download that broke off is the retryable case, not a
        # refusal and not an absence.
        return _Reply(Outcome.UNREACHABLE, detail=f"{type(e).__name__}: {e}")


def _write(path: Path, text: str) -> None:
    tmp = path.with_name(path.name + ".part")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def _supplement(hit: dict, key: str, cache: Path, timeout: float, base: str, wanted: bool) -> tuple[Supplement, tuple[str, ...]]:
    """What is known about this article's supplementary files, and with `wanted` the archive itself in the cache.

    Says what Europe PMC holds and never what the article has: `hasSuppl: N` is written down as "Europe PMC holds
    none", because the publisher of a paywalled paper commonly serves its supplement openly all the same (RM40)."""
    held = hit.get("hasSuppl")
    pmcid = hit.get("pmcid")
    if not pmcid:  # Europe PMC serves supplementary files from its own PMC copy, and it has none of this article
        return Supplement.NOT_IN_EUROPEPMC, ()
    if not wanted:
        return (Supplement.HELD if held == "Y" else
                Supplement.NOT_IN_EUROPEPMC if held == "N" else Supplement.UNKNOWN), ()
    # asked for, so the store is asked rather than its index: the two can disagree, and one request settles it
    reply = _request(SUPPLEMENTARY.format(base=base.rstrip("/"), pmcid=pmcid), timeout)
    if reply.outcome is Outcome.UNREACHABLE:
        # a timeout or a download that broke off is not "would not serve": PMID 40216741's archive was refused in
        # words here and came down by a plain request a minute later (the curator, 2026-12-25)
        log.info("%s: the supplementary archive for %s did not arrive (%s)", key, pmcid, reply.detail)
        return Supplement.UNREACHABLE, ()
    if reply.outcome is not None or not reply.body.startswith(b"PK"):
        # two different 200s that are not an archive: an error bean where the article is not open access, which
        # says it is held and not ours to take; and an empty bean where there is nothing to serve (measured on
        # PMC5334499, whose only files were the article's own figures)
        served = reply.outcome is None and b"errorBean" not in reply.body
        log.info("%s: no supplementary archive for %s (%s)", key, pmcid, reply.detail or "not an archive")
        return (Supplement.NOT_IN_EUROPEPMC if served else Supplement.HELD), ()
    path = cache / f"{key}.supplement.zip"
    tmp = path.with_name(path.name + ".part")
    tmp.write_bytes(reply.body)
    os.replace(tmp, path)
    try:  # the names only: an archive from outside is listed, never extracted here
        with zipfile.ZipFile(path) as z:
            names = tuple(sorted(z.namelist()))
    except zipfile.BadZipFile:  # it began as an archive and is not one: cut short on the way
        path.unlink(missing_ok=True)
        return Supplement.UNREACHABLE, ()
    return Supplement.IN_HAND, names


def _open_data_supplement(pmcid: str | None, key: str, cache: Path, timeout: float,
                          store: str) -> tuple[tuple[str, ...], str, bool]:
    """The supplementary files PMC's open-data store holds for this article, into the cache: their names, what is
    missing in words, and whether something did not arrive (retry) rather than not being there.

    The folder holds the article itself (`<PMC id>.<version>.pdf` and its like) and its figures beside the
    supplement, and both are left out; pictures are counted aloud, since one could be a supplementary figure."""
    if not pmcid or not pmcid.startswith("PMC"):
        return (), "PMC has no copy of the article", False
    store = store.rstrip("/")
    listing = _request(OPEN_DATA_LIST.format(store=store, pmcid=pmcid), timeout)
    if listing.outcome is not None:
        return (), f"its list did not arrive ({listing.detail})", listing.outcome is Outcome.UNREACHABLE
    try:
        tree = ET.fromstring(listing.body)
    except ET.ParseError:
        return (), "its answer is not a list of files", False
    if not tree.tag.endswith("ListBucketResult"):
        return (), "its answer is not a list of files", False
    held: dict[int, list[tuple[str, int]]] = {}  # the files of each version of the article, with their sizes
    for entry in tree.iterfind("{*}Contents"):
        path = re.fullmatch(re.escape(pmcid) + r"\.(\d+)/([^/]+)", entry.findtext("{*}Key") or "")
        if path:
            held.setdefault(int(path[1]), []).append((path[2], int(entry.findtext("{*}Size") or 0)))
    if not held:
        return (), f"it does not hold {pmcid}", False
    version = max(held)
    others = [(n, size) for n, size in sorted(held[version]) if not n.startswith(f"{pmcid}.{version}.")]
    files = [(n, size) for n, size in others if not n.lower().endswith(PICTURES)]
    pictures = len(others) - len(files)
    missing = [f"{pictures} picture(s) left out"] if pictures else []
    cut = tree.findtext("{*}IsTruncated") == "true"
    if cut:
        missing.append("its list was cut short")
    if not files:
        return (), "; ".join([f"it holds {pmcid} and no supplementary file", *missing]), cut
    names: list[str] = []
    broken = cut
    for name, size in files:
        if size > SUPPLEMENT_MAX_BYTES:
            missing.append(f"{name} is {size} bytes, past the limit")
            continue
        reply = _request(f"{store}/{pmcid}.{version}/{urllib.parse.quote(name)}", timeout)
        if reply.outcome is not None or len(reply.body) != size:
            missing.append(f"{name} did not arrive ({reply.detail or f'{len(reply.body)} of {size} bytes'})")
            broken = True
            continue
        path = cache / f"{key}.suppl-{name}"
        tmp = path.with_name(path.name + ".part")
        tmp.write_bytes(reply.body)
        os.replace(tmp, path)
        names.append(name)
    return tuple(names), "; ".join(missing), broken


def _publisher_identifier(doi: str, timeout: float, crossref: str) -> tuple[str | None, str]:
    """The publisher's own identifier for this article, from Crossref's record of it, with why not when there is none."""
    reply = _request(f"{crossref.rstrip('/')}/{urllib.parse.quote(doi)}", timeout)
    if reply.outcome is not None:
        return None, f"Crossref did not answer ({reply.detail})"
    try:
        message = json.loads(reply.body.decode("utf-8"))["message"]
    except (UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError) as e:
        return None, f"Crossref's answer: {type(e).__name__}"
    ident = next((str(i) for i in (message.get("alternative-id") or []) if i), None)
    return (ident, "") if ident else (None, "Crossref's record carries no publisher identifier for it")


def _springer_supplement(doi: str, key: str, cache: Path, timeout: float, resolver: str,
                         esm: str) -> tuple[tuple[str, ...], str]:
    """Springer Nature's supplementary files for one article: its own page read once for their names, then each
    file from the static host. A link under another article's DOI is not this article's file and is not taken."""
    page = _request(f"{resolver.rstrip('/')}/{urllib.parse.quote(doi)}", timeout)
    if page.outcome is not None:
        return (), f"the article's page did not answer ({page.detail})"
    folder = f"art%3A{urllib.parse.quote(doi, safe='')}"
    found = re.findall(rf"/esm/{re.escape(folder)}/MediaObjects/([A-Za-z0-9_.-]+)",
                       page.body.decode("utf-8", "replace"), flags=re.IGNORECASE)
    wanted = sorted({n for n in found if n.lower().endswith(SUPPLEMENT_EXTENSIONS)})
    other = sorted(set(found) - set(wanted))
    if other:
        log.info("%s: %d file(s) of another kind left on the publisher's host: %s", key, len(other), ", ".join(other))
    if not wanted:
        return (), f"the article's page names no supplementary file on the publisher's host for {doi}"
    names: list[str] = []
    for name in wanted:
        body = _request(f"{esm.rstrip('/')}/{folder}/MediaObjects/{name}", timeout)
        if body.outcome is not None:
            log.info("%s: %s was named on the page and not served (%s)", key, name, body.detail)
            continue
        if len(body.body) > SUPPLEMENT_MAX_BYTES:
            log.info("%s: %s is %d bytes, past the limit; not written", key, name, len(body.body))
            continue
        path = cache / f"{key}.suppl-{name}"
        tmp = path.with_name(path.name + ".part")
        tmp.write_bytes(body.body)
        os.replace(tmp, path)
        names.append(name)
    return tuple(names), "" if names else f"the publisher's host served none of the {len(wanted)} file(s) the page names"


def _publisher_supplement(doi: str | None, key: str, cache: Path, timeout: float, crossref: str,
                          cdn: str, resolver: str = DOI_RESOLVER, esm: str = SPRINGER_ESM) -> tuple[tuple[str, ...], str]:
    """The supplementary files the publisher itself serves for this article, into the cache; the names and why not.

    This is the rung the HIrisPlex day was lost for: the article is paywalled, Europe PMC has no copy of it, and
    the publisher serves its supplementary files openly from a static host all the same. The names say which file
    of the article's each one is and nothing about which table it holds — that only the file itself says."""
    if not doi:
        return (), "the record carries no DOI, so nothing identifies the article to its publisher"
    publisher = PUBLISHER_BY_PREFIX.get(doi.split("/")[0])
    if publisher == "springer_nature":
        return _springer_supplement(doi, key, cache, timeout, resolver, esm)
    if publisher != "elsevier":  # a pattern not measured is unknown, not absent
        return (), f"no supplementary-file pattern is known for the publisher of {doi}"
    ident, why = _publisher_identifier(doi, timeout, crossref)
    if not ident:
        return (), why
    names: list[str] = []
    for n in range(1, SUPPLEMENT_INDICES + 1):
        found = None
        for ext in SUPPLEMENT_EXTENSIONS:
            url = f"{cdn.rstrip('/')}/1-s2.0-{ident}-mmc{n}{ext}"
            head = _request(url, timeout, method="HEAD")
            if head.outcome is None:
                found = (url, f"mmc{n}{ext}")
                break
        if found is None:
            continue  # a miss is a gap, never the end: the files of the paper this item was written for start at 4
        url, name = found
        body = _request(url, timeout)
        if body.outcome is not None:
            log.info("%s: %s answered a HEAD and not a GET (%s)", key, name, body.detail)
            continue
        if len(body.body) > SUPPLEMENT_MAX_BYTES:
            log.info("%s: %s is %d bytes, past the limit; not written", key, name, len(body.body))
            continue
        path = cache / f"{key}.suppl-{name}"
        tmp = path.with_name(path.name + ".part")
        tmp.write_bytes(body.body)
        os.replace(tmp, path)
        names.append(name)
    return tuple(names), "" if names else f"the publisher's host serves no numbered supplement for {ident}"


def _held_text(key: str, cache: Path, abstract: str) -> tuple[str, bool, dict] | None:
    """The text the cache already holds where an abstract must not replace it: (why it stays, whether its sidecar
    records it as the full text, the sidecar). None where nothing is lost by writing the abstract.

    A full text that came by the browser is served by no route here, so fetching the paper again ended at the abstract
    and wrote it over the article (PMID 17460247, the curator, 2026-12-29)."""
    path, side = cache / f"{key}.txt", cache / f"{key}.source.json"
    if not path.is_file():
        return None
    held = path.read_bytes()
    try:
        record = json.loads(side.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        record = {}
    record = record if isinstance(record, dict) else {}
    recorded = record.get("sha256") == hashlib.sha256(held).hexdigest()
    if recorded and record.get("source") == Source.FULL_TEXT.value:
        return f"the full text already in the cache stays (it came via {record.get('via') or 'a route not recorded'})", True, record
    if not recorded and len(held) > len(abstract.encode("utf-8")):
        return "a longer text already in the cache stays; its sidecar does not describe it, so whether it is whole is unknown", False, record
    return None


def fetch(pmid: int | str, cache: Path, timeout: float = 60, base: str = EUROPE_PMC, ncbi: str = NCBI_EFETCH,
          supplement: bool = False, crossref: str = CROSSREF, cdn: str = ELSEVIER_CDN,
          open_data: str | None = None, resolver: str = DOI_RESOLVER, esm: str = SPRINGER_ESM) -> Fetched:
    """Fetch one article's text into the cache; the open full text when Europe PMC has one, else PMC's own copy at
    NCBI where the article is in PMC (the sidecar's `via` says which), else the abstract.
    A full text Europe PMC does not serve (404) falls back to the abstract; a busy or failing service does not
    (PMC's copy at NCBI is still asked then, and only its full text is taken),
    so a transient fault never replaces a cached full text by an abstract. Nor does an abstract that is all there is
    to fetch: a longer text already in the cache stays, and `kept` says so. `pmid` is a PMID, or a preprint's Europe
    PMC id (`PPR…`), cached under the preprint's note key `doi-<DOI>` (`/` as `_`)."""
    preprint = isinstance(pmid, str)
    if preprint and not PREPRINT.match(pmid):
        return Fetched(Outcome.REFUSED, str(pmid), detail="an id is a PMID or a Europe PMC preprint id (PPR…)")
    key = str(pmid) if preprint else f"pmid-{pmid}"
    search = SEARCH.format(base=base.rstrip("/"), pmid=pmid, src="PPR" if preprint else "MED")
    reply = _request(search, timeout)
    if reply.outcome is not None:
        return Fetched(reply.outcome, key, detail=reply.detail)
    try:
        hits = json.loads(reply.body.decode("utf-8"))["resultList"]["result"]
    except (UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError) as e:
        return Fetched(Outcome.MALFORMED, key, detail=f"search answer: {type(e).__name__}")
    if not hits:
        return Fetched(Outcome.NOT_FOUND, key)
    hit = hits[0]
    if preprint:
        if not hit.get("doi"):
            return Fetched(Outcome.MALFORMED, key, title=hit.get("title"), detail="the preprint's record has no DOI")
        key = "doi-" + hit["doi"].replace("/", "_")
    text, source, url = None, None, None
    failing: _Reply | None = None  # Europe PMC's full text failing (5xx, timeout), not refusing it
    pmcid = hit.get("pmcid")
    if preprint and pmid in (hit.get("fullTextIdList") or {}).get("fullTextId", []):
        pmcid = pmid
    if pmcid and (preprint or hit.get("isOpenAccess") == "Y"):
        url = FULLTEXT.format(base=base.rstrip("/"), pmcid=pmcid)
        full = _request(url, timeout)
        if full.outcome is Outcome.UNREACHABLE:
            failing = full  # PMC's own copy at NCBI may still serve it; never the abstract in its place
            if preprint or not pmcid.startswith("PMC"):
                return Fetched(full.outcome, key, title=hit.get("title"), detail=full.detail)
        if full.outcome is None:
            body = jats_to_text(full.body.decode("utf-8", errors="replace"))
            if body.strip():
                text, source = body, Source.FULL_TEXT
        if text is None:
            log.info("%s: no full text from Europe PMC for %s (%s)", key, pmcid, full.detail or "empty")
    via = "europepmc" if text is not None else None
    if text is None and pmcid and not preprint and pmcid.startswith("PMC"):
        url = PMC_EFETCH.format(ncbi=ncbi, number=pmcid[3:])
        pmc = _request(url, timeout)
        if pmc.outcome is Outcome.UNREACHABLE:
            return Fetched(pmc.outcome, key, title=hit.get("title"), detail=pmc.detail)
        xml = pmc.body.decode("utf-8", errors="replace") if pmc.outcome is None else ""
        if re.search(r"<body\b", xml):
            body = jats_to_text(xml)  # the whole article, front matter and its abstract too, as Europe PMC's path
            abstract_first = strip_tags(hit.get("abstractText") or "").strip()
            if abstract_first and " ".join(abstract_first.split()) not in " ".join(body.split()):
                body = abstract_first + "\n\n" + body  # a copy whose front lacks the abstract: Europe PMC's first
            if body.strip():
                text, source, via = body, Source.FULL_TEXT, "ncbi-pmc"
        if text is None and failing is not None:
            return Fetched(failing.outcome, key, title=hit.get("title"), detail=failing.detail)
        if text is None:
            log.info("%s: no full text from NCBI for %s (%s); the abstract instead", key, pmcid, pmc.detail or "no body")
    supp, supp_files = _supplement(hit, key, cache, timeout, base, supplement)
    supp_from = "europepmc" if supp is Supplement.IN_HAND else None
    supp_detail = ""
    open_detail = ""
    if supplement and supp is not Supplement.IN_HAND:
        found, open_detail, broken = _open_data_supplement(hit.get("pmcid"), key, cache, timeout, open_data or OPEN_DATA)
        if found:  # some of the files are here; "in hand" is said only when none of them broke off
            supp, supp_files, supp_from = Supplement.IN_HAND, found, "pmc-open-data"
        if broken:
            supp = Supplement.UNREACHABLE
    if supplement and not supp_files:
        # Europe PMC would not serve one, which says nothing about the publisher: its own host is the next rung,
        # and the one this item was written for, since it is the paywalled article that lands here (RM40)
        found, supp_detail = _publisher_supplement(hit.get("doi"), key, cache, timeout, crossref, cdn, resolver, esm)
        if found:
            supp, supp_files, supp_from, supp_detail = Supplement.IN_HAND, found, "publisher", ""
    abstract = strip_tags(hit.get("abstractText") or "")
    if text is None and abstract.strip():
        text, source, url, via = abstract, Source.ABSTRACT, search, "europepmc"
    if text is None or source is None:
        return Fetched(Outcome.NO_TEXT, key, title=hit.get("title"), supplement=supp, supplement_files=supp_files,
                       doi=hit.get("doi"), supplement_from=supp_from, supplement_detail=supp_detail,
                   open_data_detail=open_detail)
    held = _held_text(key, cache, text) if source is Source.ABSTRACT else None
    if held is not None:
        why, whole, record = held
        if whole and supp is Supplement.IN_HAND:  # the text stays; what was fetched beside it is still recorded
            record |= {"supplement": supp.value, "supplement_files": list(supp_files), "supplement_from": supp_from}
            _write(cache / f"{key}.source.json", json.dumps(record, indent=2) + "\n")
        return Fetched(Outcome.FETCHED, key, Source.FULL_TEXT if whole else Source.ABSTRACT, hit.get("title"),
                       supplement=supp, supplement_files=supp_files, doi=hit.get("doi"), supplement_from=supp_from,
                       supplement_detail=supp_detail, open_data_detail=open_detail, kept=why)
    sidecar = {"key": key, "pmid": None if preprint else pmid, "preprint": pmid if preprint else None, "pmcid": pmcid, "source": source.value, "via": via, "url": url,
               "title": hit.get("title"), "fetched": datetime.now(UTC).isoformat(timespec="seconds"),
               "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
               # what Europe PMC holds by way of supplementary files, never what the article has (RM40)
               "supplement": supp.value, "supplement_files": list(supp_files), "supplement_from": supp_from}
    _write(cache / f"{key}.txt", text)
    _write(cache / f"{key}.source.json", json.dumps(sidecar, indent=2) + "\n")
    return Fetched(Outcome.FETCHED, key, source, hit.get("title"), supplement=supp, supplement_files=supp_files,
                   doi=hit.get("doi"), supplement_from=supp_from, supplement_detail=supp_detail,
                   open_data_detail=open_detail)
