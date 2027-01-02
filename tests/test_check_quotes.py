"""`curate check quotes` on the repository's real corpus: against the real cached articles in $CURATION_CACHE when
the machine has them (skipped, with the reason, when it does not), and against a temporary cache built from the
notes' own quotes, mutated per test. No article text is written into the repository."""

from __future__ import annotations

import os
import re
import shutil
from datetime import date
from pathlib import Path

import pytest
from typer.testing import CliRunner

from just_dna_curation.check import (
    Kind, check_quotes, cited_notes, load_corpus, load_note, located, text_forms,
)
from just_dna_curation.cli import app

REPO = Path(__file__).resolve().parent.parent
MODULE = "coronary"


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    shutil.copytree(REPO / "corpus", tmp_path / "corpus")
    (tmp_path / "modules" / MODULE).mkdir(parents=True)
    shutil.copytree(REPO / "modules" / MODULE / "rows", tmp_path / "modules" / MODULE / "rows")
    (tmp_path / "cache").mkdir()
    return tmp_path


def notes(tree: Path) -> dict:
    found, broken = load_corpus(tree / "corpus")
    assert not broken
    return found


def fill_cache(tree: Path) -> None:
    """Each note's quotes, joined into a text with other words between them, as its key's cached text."""
    for key, note in notes(tree).items():
        body = "\n".join(f"Preceding words. {q.text} Following words." for q in note.quotes.values())
        (tree / "cache" / f"{key}.txt").write_text(body)


def all_quotes(tree: Path) -> set[tuple[str, str]]:
    return {(n.path.name, qid) for n in notes(tree).values() for qid in n.quotes}


def by_kind(findings, kind: Kind) -> set[tuple[str, str]]:
    return {(f.path.name, f.where) for f in findings if f.kind is kind}


def test_every_quote_located_in_the_real_cache(tree: Path) -> None:
    cache = os.environ.get("CURATION_CACHE", "")
    if not cache or not Path(cache).is_dir():
        pytest.skip("CURATION_CACHE names no directory on this machine: the real articles cannot be read")
    keys = {k for k in notes(tree) if (Path(cache) / f"{k}.txt").is_file()}
    if not keys:
        pytest.skip(f"no note of the corpus has its article in {cache}")
    findings = check_quotes(tree / "corpus", Path(cache), keys)
    want = {(n.path.name, q) for k, n in notes(tree).items() if k in keys for q in n.quotes}
    assert by_kind(findings, Kind.LOCATED) == want


def test_quotes_located_in_a_built_cache(tree: Path) -> None:
    fill_cache(tree)
    assert by_kind(check_quotes(tree / "corpus", tree / "cache"), Kind.LOCATED) == all_quotes(tree)


def test_a_quote_the_text_lacks_is_not_found(tree: Path) -> None:
    fill_cache(tree)
    # the first quote looked for in the article (a supplement- or record-depth quote is looked for elsewhere)
    key, note, qid, quote = next((k, n, i, q) for k, n in sorted(notes(tree).items())
                                 for i, q in sorted(n.quotes.items()) if q.depth not in ("supplement", "record"))
    text = (tree / "cache" / f"{key}.txt").read_text()
    words = quote.text.split()
    (tree / "cache" / f"{key}.txt").write_text(text.replace(quote.text, " ".join(words[:-1] + ["not"] + words[-1:])))
    findings = check_quotes(tree / "corpus", tree / "cache")
    assert by_kind(findings, Kind.NOT_FOUND) == {(note.path.name, qid)}
    assert by_kind(findings, Kind.LOCATED) == all_quotes(tree) - {(note.path.name, qid)}


def test_a_full_text_quote_missing_from_a_cached_abstract_is_unknown(tree: Path) -> None:
    fill_cache(tree)
    key, note = next((k, n) for k, n in sorted(notes(tree).items()) if n.depth == "full_text")
    qid, quote = sorted(note.quotes.items())[0]
    text = tree / "cache" / f"{key}.txt"
    text.write_text(text.read_text().replace(quote.text, "an abstract's sentence"))
    assert (note.path.name, qid) in by_kind(check_quotes(tree / "corpus", tree / "cache"), Kind.NOT_FOUND)
    (tree / "cache" / f"{key}.source.json").write_text('{"source": "abstract"}')
    found = check_quotes(tree / "corpus", tree / "cache")
    assert by_kind(found, Kind.SHALLOW_TEXT) == {(note.path.name, qid)} and not by_kind(found, Kind.NOT_FOUND)


def test_no_cached_text_is_unknown_and_exits_4(tree: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    findings = check_quotes(tree / "corpus", tree / "cache")
    assert by_kind(findings, Kind.NO_TEXT) == all_quotes(tree)
    assert not by_kind(findings, Kind.LOCATED) and not by_kind(findings, Kind.NOT_FOUND)
    monkeypatch.setenv("CURATION_CACHE", str(tree / "cache"))
    result = CliRunner().invoke(app, ["check", "quotes", "--root", str(tree), "-q"])
    assert result.exit_code == 4, result.output
    fill_cache(tree)
    assert CliRunner().invoke(app, ["check", "quotes", "--root", str(tree), "-q"]).exit_code == 0


@pytest.mark.parametrize("value", [None, "", "missing-directory"])
def test_cache_unset_or_missing_exits_2(tree: Path, monkeypatch: pytest.MonkeyPatch, value: str | None) -> None:
    if value is None:
        monkeypatch.delenv("CURATION_CACHE", raising=False)
    else:
        monkeypatch.setenv("CURATION_CACHE", str(tree / value) if value else "")
    result = CliRunner().invoke(app, ["check", "quotes", "--root", str(tree)])
    assert result.exit_code == 2 and "CURATION_CACHE" in result.output


def test_module_limits_to_the_notes_its_rows_cite(tree: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fill_cache(tree)
    donor = sorted((tree / "corpus").glob("pmid-*.md"))[0]
    (tree / "corpus" / "pmid-1.md").write_text(donor.read_text().replace(f"key: {donor.stem}", "key: pmid-1"))
    keys, bad = cited_notes(tree, MODULE)
    assert not bad and "pmid-1" not in keys
    found = check_quotes(tree / "corpus", tree / "cache", keys, MODULE)
    quoted = {k for k in keys if notes(tree)[k].quotes}  # a cited note may hold no quote yet: it gives no finding
    assert {f.path.stem for f in found} == quoted
    monkeypatch.setenv("CURATION_CACHE", str(tree / "cache"))
    out = CliRunner().invoke(app, ["check", "quotes", "--module", MODULE, "--root", str(tree), "-q"])
    assert out.exit_code == 0 and "pmid-1.md" not in out.output
    assert CliRunner().invoke(app, ["check", "quotes", "--module", "nope", "--root", str(tree), "-q"]).exit_code == 2


def test_a_cited_note_missing_from_the_corpus_fails(tree: Path) -> None:
    fill_cache(tree)
    found = check_quotes(tree / "corpus", tree / "cache", {"pmid-1"})
    assert {(f.kind, f.path.name) for f in found} == {(Kind.NO_NOTE, "pmid-1.md")}


def test_a_supplement_quote_is_looked_for_in_the_supplement(tree: Path) -> None:
    fill_cache(tree)
    path = sorted((tree / "corpus").glob("pmid-*.md"))[0]
    key = path.stem
    sentence = "Table S9 row: the variant and its odds ratio as printed in the supplement."
    text = path.read_text().replace("depth: abstract", "depth: supplement").replace("depth: full_text", "depth: supplement")
    # dated today: readings go oldest first, and the note may hold a reading of any earlier day
    path.write_text(text + f"\n## Reading {date.today().isoformat()}, supplement, {MODULE}\n\n> [q90] {sentence}\n")
    found = check_quotes(tree / "corpus", tree / "cache", {key})
    assert (path.name, "q90") in by_kind(found, Kind.NO_TEXT)  # not in the article, and no supplement cached
    (tree / "cache" / f"{key}.supp-other.txt").write_text("another table\n")
    found = check_quotes(tree / "corpus", tree / "cache", {key})
    assert (path.name, "q90") in by_kind(found, Kind.NOT_FOUND)
    (tree / "cache" / f"{key}.supp-table_s9.txt").write_text(f"header\n{sentence}\n")
    found = check_quotes(tree / "corpus", tree / "cache", {key})
    assert [f.detail for f in found if f.where == "q90" and f.kind is Kind.LOCATED] == [f"in {key}.supp-table_s9.txt"]


# ---- the note grammar

def test_reading_heading_module_part_is_optional(tree: Path) -> None:
    path = sorted((tree / "corpus").glob("pmid-*.md"))[0]
    before = load_note(path).quotes
    path.write_text(path.read_text().replace(f", {MODULE}\n", "\n"))
    assert load_note(path).quotes == before


@pytest.mark.parametrize("breakage", [
    lambda t: re.sub(r"## Reading (\d{4})-(\d\d)-(\d\d)", r"## Reading \3.\2.\1", t, count=1),
    lambda t: t.replace("> [q2]", "> [q1]"),
    lambda t: t.replace("depth: ", "depth: record_", 1),
    lambda t: t.replace("key: ", "key: x", 1),
])
def test_a_note_that_breaks_its_grammar_is_malformed(tree: Path, breakage) -> None:
    fill_cache(tree)
    path = sorted((tree / "corpus").glob("pmid-*.md"))[0]
    path.write_text(breakage(path.read_text()))
    found = check_quotes(tree / "corpus", tree / "cache")
    assert (Kind.MALFORMED, path.name) in {(f.kind, f.path.name) for f in found}


# ---- what "verbatim" survives

def test_normalisation_and_word_boundaries() -> None:
    raw = "the risk was “genome-\nwide” signif-\nicant (P = 3×10−8) in carriers"
    forms = text_forms(raw)
    assert located('the risk was "genome-wide"', forms)  # typographic quotes, the hyphen at the break kept
    assert located("signif-icant", forms) and located("significant (P", forms)  # and joined
    assert located("(P = 3×10-8) in carriers", forms)
    assert not located("he risk was", forms)  # starts inside a word
    assert not located("in carrier", forms)  # ends inside a word
    assert not located("the risk is", forms)


@pytest.mark.parametrize("cut", [
    lambda title: title, lambda title: title.rstrip(".") + ".", lambda title: title.upper(),
    lambda title: " ".join(title.split()[:5]), lambda title: " ".join(title.split()[2:]),
], ids=["whole", "with a full stop", "in capitals", "its first words", "its last words"])
def test_a_quote_that_is_the_title_or_a_piece_of_it_is_refused(tmp_path: Path, cut) -> None:
    """A title stands in its own article, so the quote check can never fail on one: 40 rows quoting only their
    paper's title validated and compiled clean (2026-12-30)."""
    real = REPO / "corpus" / "pmid-36154123.md"
    note = load_note(real)
    quote = next(iter(note.quotes.values()))
    path = tmp_path / real.name
    path.write_text(real.read_text().replace(f"> [{quote.qid}] {quote.text}", f"> [{quote.qid}] {cut(note.title)}", 1))
    with pytest.raises(ValueError, match=f"quote {quote.qid} is the article's title"):
        load_note(path)


def test_a_passage_that_names_the_title_is_a_quote(tmp_path: Path) -> None:
    real = REPO / "corpus" / "pmid-36154123.md"
    note = load_note(real)
    quote = next(iter(note.quotes.values()))
    path = tmp_path / real.name
    longer = f"{note.title} {quote.text}"
    path.write_text(real.read_text().replace(f"> [{quote.qid}] {quote.text}", f"> [{quote.qid}] {longer}", 1))
    assert load_note(path).quotes[quote.qid].text == longer.strip()


def test_a_quote_after_main_outcome_measures_glued_to_it_is_located() -> None:
    """JAMA's abstracts head the outcomes "Main outcome measures", and Europe PMC runs it into the sentence after it
    (pmid-11866648, 2027-01-02: the quote stood in the article letter for letter and was called not found)."""
    forms = text_forms("at baseline (1976-1998).Main outcome measuresResidual lifetime risk for hypertension.ResultsThe risks")
    assert located("Residual lifetime risk for hypertension.", forms)
    assert not located("esidual lifetime risk", forms)             # starts inside a word
    assert not located("residual lifetime risk for hypertension", text_forms("measuresresidual lifetime risk for hypertension"))
    assert not located("Residual lifetime", text_forms("unmeasuresResidual lifetime"))  # only the whole heading counts
