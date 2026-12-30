"""`curate fetch`'s handling of what Europe PMC answers. A local HTTP server plays the service (each case an answer
the service or a proxy can give); the code under test runs whole, the HTTP request included. One live test against
Europe PMC itself, skipped when the network does not answer."""

from __future__ import annotations

import hashlib
import io
import json
import threading
import zipfile
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

import pytest
from typer.testing import CliRunner

from just_dna_curation.check import load_note
from just_dna_curation.cli import app
from just_dna_curation.fetch import Fetched, Outcome, Source, Supplement, fetch, jats_to_text, strip_tags

REPO = Path(__file__).resolve().parent.parent
PMID = 24941081
PMCID = "PMC4180269"
HIT = {"pmcid": PMCID, "isOpenAccess": "Y", "title": "A title.", "abstractText": "An <i>abstract</i> with P<0.001 here."}
JATS = ('<?xml version="1.0"?><!DOCTYPE article><article><body><sec><title>Results</title><p>Full text.</p>'
        "<table><tr><td>rs1</td><td>0.6</td></tr></table></sec></body><back><ref-list>refs</ref-list></back></article>")


def listing(store: dict[str, bytes], prefix: str) -> bytes:
    """The store's own answer to a list request: every key under the prefix with its size (S3's ListObjectsV2)."""
    rows = "".join(f"<Contents><Key>{k}</Key><Size>{len(v)}</Size></Contents>"
                   for k, v in sorted(store.items()) if k.startswith(prefix))
    return ('<?xml version="1.0"?><ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/">'
            f"<IsTruncated>false</IsTruncated>{rows}</ListBucketResult>").encode()


class Service:
    """Answers by path: the search, and the full text, each a (status, body)."""

    def __init__(self) -> None:
        self.search: tuple[int, bytes] = (200, b"")
        self.full: tuple[int, bytes] = (404, b"")
        self.ncbi: tuple[int, bytes] = (404, b"")  # NCBI's efetch of the PMC copy
        self.supplementary: tuple[int, bytes] = (404, b"")  # Europe PMC's archive of supplementary files
        self.crossref: tuple[int, bytes] = (404, b"")  # the publisher's own record of the article
        self.cdn: dict[str, bytes] = {}  # the publisher's static host, by path; anything else answers 404
        self.store: dict[str, bytes] = {}  # PMC's open-data store, by key; its list is written from these
        self.store_status = 200  # what its list answers
        self.requests: list[str] = []
        self.agents: set[str] = set()  # the User-Agent of each request, so a silent client is seen


@pytest.fixture()
def service(monkeypatch: pytest.MonkeyPatch) -> Iterator[tuple[Service, str]]:
    for var in ("no_proxy", "NO_PROXY"):
        monkeypatch.setenv(var, "127.0.0.1,localhost")
    state = Service()

    class Handler(BaseHTTPRequestHandler):
        def answer(self) -> tuple[int, bytes]:
            state.requests.append(self.path)
            state.agents.add(self.headers.get("User-Agent", ""))
            if "-mmc" in self.path:  # the publisher's static host: only the paths it was given
                body = state.cdn.get(self.path)
                return (200, body) if body is not None else (404, b"")
            if self.path.startswith(("/doi/", "/esm/")):  # an article's page and Springer Nature's static host
                body = state.cdn.get(self.path)
                return (200, body) if body is not None else (404, b"")
            if self.path.startswith("/open-data/?"):
                return state.store_status, listing(state.store, self.path.split("prefix=")[1])
            if self.path.startswith("/open-data/"):
                body = state.store.get(unquote(self.path.removeprefix("/open-data/")))
                return (200, body) if body is not None else (503, b"")
            return (state.full if self.path.endswith("/fullTextXML") else
                    state.supplementary if "/supplementaryFiles" in self.path else
                    state.crossref if self.path.startswith("/crossref") else
                    state.ncbi if self.path.startswith("/efetch") else state.search)

        def do_GET(self) -> None:  # noqa: N802
            status, body = self.answer()
            self.send_response(status)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_HEAD(self) -> None:  # noqa: N802
            status, body = self.answer()
            self.send_response(status)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()

        def log_message(self, *args) -> None:
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    monkeypatch.setattr("just_dna_curation.fetch.OPEN_DATA", base + "/open-data")  # no test reaches the real store
    yield state, base
    server.shutdown()
    server.server_close()


def search(hits: list[dict]) -> tuple[int, bytes]:
    return 200, json.dumps({"resultList": {"result": hits}}).encode()


def cached(cache: Path) -> tuple[str, dict]:
    return (cache / f"pmid-{PMID}.txt").read_text(), json.loads((cache / f"pmid-{PMID}.source.json").read_text())


def test_jats_to_text() -> None:
    text = jats_to_text(JATS)
    assert "Full text.\n" in text and "rs1\t0.6\t" in text and "Results\n" in text
    assert "refs" not in text and "DOCTYPE" not in text and "<" not in text
    assert strip_tags("P<0.001 and HR >1 in <i>carriers</i>") == "P<0.001 and HR >1 in carriers"


def test_full_text_written_with_its_sidecar(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([HIT]), (200, JATS.encode())
    got = fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch')
    assert (got.outcome, got.source, got.title) == (Outcome.FETCHED, Source.FULL_TEXT, HIT["title"])
    text, side = cached(tmp_path)
    assert text == jats_to_text(JATS)
    assert side["sha256"] == hashlib.sha256(text.encode()).hexdigest()
    assert (side["source"], side["pmcid"], side["key"]) == ("full_text", PMCID, f"pmid-{PMID}")
    assert side["fetched"].endswith("+00:00")  # stored in UTC
    assert any(r.endswith(f"/{PMCID}/fullTextXML") for r in state.requests)
    assert not list(tmp_path.glob("*.part"))


@pytest.mark.parametrize("full", [(404, b""), (200, b"<article></article>")])
def test_no_full_text_falls_back_to_the_abstract(service, tmp_path: Path, full) -> None:
    state, base = service
    state.search, state.full = search([HIT]), full
    got = fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch')
    assert (got.outcome, got.source) == (Outcome.FETCHED, Source.ABSTRACT)
    assert cached(tmp_path)[0] == strip_tags(HIT["abstractText"])


def test_not_open_access_reads_the_abstract_without_asking_for_full_text(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([{**HIT, "isOpenAccess": "N"}])
    assert fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch').source is Source.ABSTRACT
    assert not any(r.endswith("fullTextXML") for r in state.requests)


@pytest.mark.parametrize(("search_answer", "full", "outcome"), [
    (search([]), (404, b""), Outcome.NOT_FOUND),
    (search([{"title": "No text."}]), (404, b""), Outcome.NO_TEXT),
    ((200, b"<html>proxy login</html>"), (404, b""), Outcome.MALFORMED),
    ((200, json.dumps({"changed": True}).encode()), (404, b""), Outcome.MALFORMED),
    ((400, b"bad request"), (404, b""), Outcome.REFUSED),
    ((503, b"busy"), (404, b""), Outcome.UNREACHABLE),
    ((429, b"slow down"), (404, b""), Outcome.UNREACHABLE),
    (search([HIT]), (502, b""), Outcome.UNREACHABLE),  # a failing full text never falls back to the abstract
])
def test_outcomes_are_sorted_and_nothing_is_cached(service, tmp_path: Path, search_answer, full, outcome) -> None:
    state, base = service
    state.search, state.full = search_answer, full
    got = fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch')
    assert got.outcome is outcome and not got
    assert list(tmp_path.iterdir()) == []


def test_an_unreachable_service_keeps_the_cached_text(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([HIT]), (200, JATS.encode())
    fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch')
    before = cached(tmp_path)
    state.full = (503, b"")
    assert fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch').outcome is Outcome.UNREACHABLE
    assert cached(tmp_path) == before


def _by_browser(cache: Path, text: str, **side: object) -> None:
    """A text put into the cache by another route than `fetch`, with the sidecar its curator wrote."""
    (cache / f"pmid-{PMID}.txt").write_text(text, encoding="utf-8")
    record = {"source": "full_text", "via": "headless browser", "sha256": hashlib.sha256(text.encode()).hexdigest(), **side}
    (cache / f"pmid-{PMID}.source.json").write_text(json.dumps(record), encoding="utf-8")


def test_an_abstract_never_replaces_a_full_text_that_came_by_another_route(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([HIT])
    _by_browser(tmp_path, "short")  # recorded as the full text: it stays even where the abstract is longer
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    got = fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch')
    assert (got.outcome, got.source) == (Outcome.FETCHED, Source.FULL_TEXT) and "headless browser" in got.kept
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before


def test_a_longer_text_its_sidecar_does_not_describe_stays_and_is_not_called_whole(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([HIT])
    abstract = strip_tags(HIT["abstractText"])
    _by_browser(tmp_path, abstract + " and more", sha256="0")
    got = fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch')
    assert got.source is Source.ABSTRACT and got.kept
    assert (tmp_path / f"pmid-{PMID}.txt").read_text() == abstract + " and more"
    _by_browser(tmp_path, "x", sha256="0")  # nothing is lost with a shorter one
    assert not fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch').kept
    assert cached(tmp_path)[0] == abstract


def test_a_served_full_text_still_replaces_one_that_came_by_another_route(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([HIT]), (200, JATS.encode())
    _by_browser(tmp_path, "the page as a browser shows it, menus included " * 9)
    got = fetch(PMID, tmp_path, base=base + '/rest', ncbi=base + '/efetch')
    assert got.source is Source.FULL_TEXT and not got.kept and "Full text." in cached(tmp_path)[0]


def test_nothing_listens_is_unreachable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("no_proxy", "127.0.0.1")
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    got = fetch(PMID, tmp_path, timeout=5, base="http://127.0.0.1:9/rest")
    assert got.outcome is Outcome.UNREACHABLE


def test_fetch_command_needs_the_cache(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CURATION_CACHE", raising=False)
    result = CliRunner().invoke(app, ["fetch", str(PMID)])
    assert result.exit_code == 2 and "CURATION_CACHE" in result.output


@pytest.mark.network
def test_live_europe_pmc(tmp_path: Path) -> None:
    """One real article of the corpus, fetched from Europe PMC: its title is the one its note checked."""
    got = fetch(9603795, tmp_path, timeout=30)
    if got.outcome is Outcome.UNREACHABLE:
        pytest.skip(f"Europe PMC unreachable (no network, or no proxy in the environment): {got.detail}")
    note = load_note(REPO / "corpus" / "pmid-9603795.md")
    assert got.outcome is Outcome.FETCHED and got.title == note.title
    assert (tmp_path / "pmid-9603795.txt").read_text().strip()


@pytest.mark.parametrize("open_access", ["Y", "N"])
def test_no_europe_pmc_full_text_reads_pmcs_own_copy(service, tmp_path: Path, open_access: str) -> None:
    """An article in PMC that Europe PMC serves no full text for: NCBI's JATS of it, the sidecar saying so."""
    state, base = service
    state.search, state.ncbi = search([{**HIT, "isOpenAccess": open_access}]), (200, JATS.encode())
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch")
    assert (got.outcome, got.source) == (Outcome.FETCHED, Source.FULL_TEXT)
    text, side = cached(tmp_path)
    assert side["via"] == "ncbi-pmc" and jats_to_text(JATS) in text
    assert text.startswith(strip_tags(HIT["abstractText"]))  # JATS without the abstract: Europe PMC's, first
    with_abstract = JATS.replace("<body>", f"<front><abstract><p>{strip_tags(HIT['abstractText'])}</p></abstract></front><body>")
    state.ncbi = (200, with_abstract.encode())
    fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch")
    assert cached(tmp_path)[0] == jats_to_text(with_abstract)  # the copy's own abstract, not a second one
    assert side["url"].endswith(f"/efetch?db=pmc&id={PMCID[3:]}")


@pytest.mark.parametrize("ncbi", [(404, b""), (200, b"<pmc-articleset><article><front>no body: not allowed</front></article></pmc-articleset>")])
def test_pmcs_copy_without_a_body_falls_back_to_the_abstract(service, tmp_path: Path, ncbi) -> None:
    state, base = service
    state.search, state.ncbi = search([{**HIT, "isOpenAccess": "N"}]), ncbi
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch")
    assert got.source is Source.ABSTRACT and cached(tmp_path)[1]["via"] == "europepmc"


def test_pmcs_copy_unreachable_caches_nothing(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.ncbi = search([{**HIT, "isOpenAccess": "N"}]), (503, b"")
    assert fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch").outcome is Outcome.UNREACHABLE
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("full", [(500, b""), (503, b"busy")])
def test_a_failing_europe_pmc_full_text_reads_pmcs_own_copy(service, tmp_path: Path, full) -> None:
    """Europe PMC's full text answering 5xx (Klarin 2017, PMC5577383): NCBI's copy is read, never the abstract."""
    state, base = service
    state.search, state.full, state.ncbi = search([HIT]), full, (200, JATS.encode())
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch")
    assert (got.outcome, got.source) == (Outcome.FETCHED, Source.FULL_TEXT)
    assert cached(tmp_path)[1]["via"] == "ncbi-pmc"


@pytest.mark.parametrize("ncbi", [(404, b""), (503, b""), (200, b"<pmc-articleset><article><front>no body</front></article></pmc-articleset>")])
def test_a_failing_europe_pmc_full_text_without_pmcs_copy_stays_unreachable(service, tmp_path: Path, ncbi) -> None:
    state, base = service
    state.search, state.full, state.ncbi = search([HIT]), (500, b""), ncbi
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch")
    assert got.outcome is Outcome.UNREACHABLE and list(tmp_path.iterdir()) == []


# ---- an abstract is not the full text that was asked for (2026-12-23)
#
# `curate fetch` wrote an abstract and exited 0, so an agent asking for full text read success and had to open the
# sidecar to learn it had two thousand characters of abstract. Three agents hit this on one morning chasing
# coefficient tables. Our own rule says a check that could not run is not a check that passed; the same holds for a
# fetch that could not reach what was asked for. 4 is this repository's code for "not all of it, unknown".
#
# What is under test here is the exit decision the command makes from its results, so the fetches themselves are
# stood in for; every other test in this file drives the real fetch against the local service.

def _result(source: Source) -> Fetched:
    return Fetched(key=f"pmid-{PMID}", outcome=Outcome.FETCHED, source=source, title="A title.", detail="")


def _invoke(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, *sources: Source):
    monkeypatch.setenv("CURATION_CACHE", str(tmp_path))
    answers = iter(sources)
    monkeypatch.setattr("just_dna_curation.cli.fetch", lambda *a, **k: _result(next(answers)))
    return CliRunner().invoke(app, ["fetch", *[str(PMID)] * len(sources)])


def test_an_abstract_only_fetch_exits_4_rather_than_reporting_success(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    result = _invoke(monkeypatch, tmp_path, Source.ABSTRACT)
    assert "abstract" in result.output and result.exit_code == 4


def test_a_full_text_fetch_still_exits_0(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    result = _invoke(monkeypatch, tmp_path, Source.FULL_TEXT)
    assert "full_text" in result.output and result.exit_code == 0


def test_one_abstract_among_full_texts_still_says_so(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A batch is only as fetched as its weakest article; a caller reading 0 would miss the one that is thin."""
    result = _invoke(monkeypatch, tmp_path, Source.FULL_TEXT, Source.ABSTRACT, Source.FULL_TEXT)
    assert result.exit_code == 4


# ------------------------------------------------------------------------------------------------------------
# Supplementary files: what Europe PMC holds, which is never what the article has (RM40)

def archive() -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("Table_S3.xlsx", b"coefficients")
        z.writestr("Methods_S1.pdf", b"%PDF-1.4")
    return buf.getvalue()


def test_europe_pmc_holding_none_is_not_written_down_as_the_article_having_none(service, tmp_path: Path) -> None:
    # Walsh 2014 is the measured case: Europe PMC answers hasSuppl N, and the publisher serves its Table 3 openly
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "N"}]), (200, JATS.encode())
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch")
    assert got.supplement is Supplement.NOT_IN_EUROPEPMC
    assert cached(tmp_path)[1]["supplement"] == "not_in_europepmc"
    assert not any("/supplementaryFiles" in r for r in state.requests)


def test_a_held_supplement_is_reported_and_not_fetched_unasked(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "Y"}]), (200, JATS.encode())
    state.supplementary = (200, archive())
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch")
    assert (got.supplement, got.supplement_files) == (Supplement.HELD, ())
    assert not any("/supplementaryFiles" in r for r in state.requests)
    assert not list(tmp_path.glob("*.zip"))


def test_the_supplement_asked_for_lands_in_the_cache_with_its_names(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "Y"}]), (200, JATS.encode())
    state.supplementary = (200, archive())
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch", supplement=True)
    assert got.supplement is Supplement.IN_HAND
    assert got.supplement_files == ("Methods_S1.pdf", "Table_S3.xlsx")  # sorted, so two runs say the same
    held = tmp_path / f"pmid-{PMID}.supplement.zip"
    assert zipfile.ZipFile(held).namelist()  # the archive itself, written and never unpacked
    assert cached(tmp_path)[1]["supplement_files"] == ["Methods_S1.pdf", "Table_S3.xlsx"]
    assert any(r.startswith(f"/rest/{PMCID}/supplementaryFiles") for r in state.requests)
    assert not list(tmp_path.glob("*.part"))


def test_an_article_europe_pmc_has_no_copy_of_is_said_so_without_a_request(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([{**HIT, "pmcid": None, "isOpenAccess": "N", "hasSuppl": "Y"}])
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch", supplement=True)
    assert got.supplement is Supplement.NOT_IN_EUROPEPMC
    assert not any("/supplementaryFiles" in r for r in state.requests)


def test_the_store_is_asked_rather_than_its_index_when_the_archive_is_wanted(service, tmp_path: Path) -> None:
    # PMC5334499 is the measured case the other way round: hasSuppl N, and the endpoint answers for itself
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "N"}]), (200, JATS.encode())
    state.supplementary = (200, archive())
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch", supplement=True)
    assert got.supplement is Supplement.IN_HAND
    assert any(r.endswith("/supplementaryFiles?includeInlineImage=false") for r in state.requests), \
        "the article's own figures are not its supplement"


def test_an_empty_answer_is_none_held_and_an_error_bean_is_held(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "Y"}]), (200, JATS.encode())
    state.supplementary = (200, b'<?xml version="1.0"?><ns4:fullTextXMLBean/>')  # nothing to serve
    assert fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch",
                 supplement=True).supplement is Supplement.NOT_IN_EUROPEPMC


def test_an_archive_that_did_not_arrive_is_unreachable_and_never_would_not_serve(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "Y"}]), (200, JATS.encode())
    for answer in ((503, b""), (200, b"PK\x03\x04 cut short")):
        state.supplementary = answer
        got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch", supplement=True)
        assert (got.supplement, got.supplement_files) == (Supplement.UNREACHABLE, ())
        assert not list(tmp_path.glob("*.zip"))


def test_an_answer_that_is_not_an_archive_leaves_nothing_behind(service, tmp_path: Path) -> None:
    # measured against the live service: an article it holds but does not call open access answers 200 with an
    # XML error bean in place of the archive
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "Y"}]), (200, JATS.encode())
    state.supplementary = (200, b'<?xml version="1.0"?><errorBean><errMsg>not open access one</errMsg></errorBean>')
    got = fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch", supplement=True)
    assert (got.supplement, got.supplement_files) == (Supplement.HELD, ())
    assert not list(tmp_path.glob("*.zip"))


def test_the_command_says_what_is_held_rather_than_leaving_it_in_the_sidecar(
        service, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "Y"}]), (200, JATS.encode())
    monkeypatch.setenv("CURATION_CACHE", str(tmp_path))
    monkeypatch.setattr("just_dna_curation.cli.fetch",
                        lambda p, cache, supplement=False: fetch(p, cache, base=base + "/rest",
                                                                 ncbi=base + "/efetch", supplement=supplement))
    out = CliRunner().invoke(app, ["fetch", str(PMID)])
    assert out.exit_code == 0
    assert "supplement:held" in out.stdout and "--supplement" in out.stdout


def test_the_command_does_not_tell_a_run_that_asked_to_ask_again(
        service, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # measured on PMID 21672959: asked for, held, and not served — saying "fetch --supplement brings them" there
    # sends the reader round the same loop instead of on to the ladder's next step
    state, base = service
    state.search, state.full = search([{**HIT, "hasSuppl": "Y"}]), (200, JATS.encode())
    state.supplementary = (200, b"<errorBean><errMsg>not open access one</errMsg></errorBean>")
    monkeypatch.setenv("CURATION_CACHE", str(tmp_path))
    monkeypatch.setattr("just_dna_curation.cli.fetch",
                        lambda p, cache, supplement=False: fetch(p, cache, base=base + "/rest",
                                                                 ncbi=base + "/efetch", supplement=supplement))
    out = CliRunner().invoke(app, ["fetch", "--supplement", str(PMID)])
    assert "supplement:held" in out.stdout
    assert "would not serve them" in out.stdout and "--supplement brings them" not in out.stdout


def test_a_reading_that_stops_at_the_abstract_is_given_the_next_rung(
        service, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # the whole cost of RM40 was a ladder that stopped with no step in front of it
    state, base = service
    state.search = search([{**HIT, "isOpenAccess": "N", "hasSuppl": "N", "doi": "10.1016/j.fsigen.2013.12.006"}])
    monkeypatch.setenv("CURATION_CACHE", str(tmp_path))
    monkeypatch.setattr("just_dna_curation.cli.fetch",
                        lambda p, cache, supplement=False: fetch(p, cache, base=base + "/rest",
                                                                 ncbi=base + "/efetch", supplement=supplement))
    out = CliRunner().invoke(app, ["fetch", str(PMID)])
    assert out.exit_code == 4  # the abstract alone, as before
    assert "https://doi.org/10.1016/j.fsigen.2013.12.006" in out.stdout and "browser step" in out.stdout


def test_a_full_text_run_is_not_sent_to_the_publisher(service, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    state, base = service
    state.search, state.full = search([{**HIT, "doi": "10.1000/x"}]), (200, JATS.encode())
    monkeypatch.setenv("CURATION_CACHE", str(tmp_path))
    monkeypatch.setattr("just_dna_curation.cli.fetch",
                        lambda p, cache, supplement=False: fetch(p, cache, base=base + "/rest",
                                                                 ncbi=base + "/efetch", supplement=supplement))
    out = CliRunner().invoke(app, ["fetch", str(PMID)])
    assert out.exit_code == 0 and "doi.org" not in out.stdout


# The publisher's own route (RM40): the paywalled article Europe PMC has no copy of, whose supplementary files its
# publisher serves openly. Measured on Walsh 2014 (PMID 24528593, DOI 10.1016/j.fsigen.2013.12.006, Crossref's
# alternative-id S1872497313002536): mmc1 to mmc3 answer 404 and mmc4 to mmc7 are served, mmc7.xls the 60,928-byte
# Excel tool whose macro sheet holds the HIrisPlex coefficients.
DOI = "10.1016/j.fsigen.2013.12.006"
IDENT = "S1872497313002536"
PAYWALLED = {"title": "A title.", "abstractText": "An abstract.", "isOpenAccess": "N", "hasSuppl": "N", "doi": DOI}


def crossref(ident: str | None) -> tuple[int, bytes]:
    message: dict = {"DOI": DOI, "publisher": "Elsevier BV"}
    if ident:
        message["alternative-id"] = [ident]
    return 200, json.dumps({"message": message}).encode()


def cdn_path(n: int, ext: str) -> str:
    return f"/cdn/1-s2.0-{IDENT}-mmc{n}{ext}"


def run(base: str, tmp_path: Path, **kw):
    return fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch", crossref=base + "/crossref",
                 cdn=base + "/cdn", **kw)


def test_the_publisher_serves_a_supplement_for_an_article_europe_pmc_has_no_copy_of(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([PAYWALLED])
    state.crossref = crossref(IDENT)
    state.cdn = {cdn_path(4, ".xls"): b"\xd0\xcf first", cdn_path(7, ".xls"): b"\xd0\xcf coefficients"}
    got = run(base, tmp_path, supplement=True)
    assert (got.supplement, got.supplement_from) == (Supplement.IN_HAND, "publisher")
    assert got.supplement_files == ("mmc4.xls", "mmc7.xls"), "the gap at mmc1 to mmc3 is not the end of the numbering"
    assert (tmp_path / f"pmid-{PMID}.suppl-mmc7.xls").read_bytes() == b"\xd0\xcf coefficients"
    assert json.loads((tmp_path / f"pmid-{PMID}.source.json").read_text())["supplement_from"] == "publisher"


def test_a_miss_in_the_numbering_is_a_gap_and_never_the_end_of_it(service, tmp_path: Path) -> None:
    # Walsh 2014's first three indices answer 404 and its files are four to seven, so a scan that read a miss as
    # the end would find nothing; nothing in the numbering says where it stops, so the whole range is asked
    state, base = service
    state.search, state.crossref = search([PAYWALLED]), crossref(IDENT)
    state.cdn = {cdn_path(2, ".pdf"): b"%PDF-1.4", cdn_path(9, ".xlsx"): b"PK data"}
    assert run(base, tmp_path, supplement=True).supplement_files == ("mmc2.pdf", "mmc9.xlsx")
    asked = [r for r in state.requests if "-mmc" in r]
    assert len({r.split("-mmc")[1].split(".")[0] for r in asked}) == 10, "ten indices, and no more than ten"
    assert sum(1 for r in asked if "-mmc2." in r) == 2, "an index stops at the extension that answers: a HEAD, a GET"


def test_the_publisher_is_not_asked_unless_the_supplement_was(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.crossref = search([PAYWALLED]), crossref(IDENT)
    state.cdn = {cdn_path(1, ".xls"): b"\xd0\xcf first"}
    got = run(base, tmp_path)
    assert got.supplement is Supplement.NOT_IN_EUROPEPMC and got.supplement_files == ()
    assert not any("/crossref" in r or "-mmc" in r for r in state.requests)


def test_a_publisher_whose_pattern_is_unknown_is_said_so_rather_than_guessed_at(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([{**PAYWALLED, "doi": "10.1001/jama.2016.0291"}])
    got = run(base, tmp_path, supplement=True)
    assert got.supplement is Supplement.NOT_IN_EUROPEPMC
    assert "no supplementary-file pattern is known" in got.supplement_detail
    assert not any("/crossref" in r or "-mmc" in r for r in state.requests), "nothing is probed on a guess"


# Springer Nature's route (RM47), measured 2026-12-30 on Nikpay 2015 (DOI 10.1038/ng.3396): the article's page names
# five files under its DOI on the static host, numbered 54 to 58, four workbooks and a PDF.
SN_DOI = "10.1038/ng.3396"
SN_FOLDER = "/esm/art%3A10.1038%2Fng.3396/MediaObjects/"
SN_NAMES = ("41588_2015_BFng3396_MOESM54_ESM.xlsx", "41588_2015_BFng3396_MOESM57_ESM.pdf")


def sn_page(*links: str) -> bytes:
    return ("<html><body>" + "".join(f'<a href="https://static-content.springer.com{x}">file</a>' for x in links)
            + "</body></html>").encode()


def sn_run(base: str, tmp_path: Path, **kw):
    return fetch(PMID, tmp_path, base=base + "/rest", ncbi=base + "/efetch", crossref=base + "/crossref",
                 cdn=base + "/cdn", resolver=base + "/doi", esm=base + "/esm", **kw)


def test_springer_natures_files_are_read_off_the_articles_own_page(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([{**PAYWALLED, "doi": SN_DOI}])
    other = "/esm/art%3A10.1038%2Fng.9999/MediaObjects/41588_2015_BFng9999_MOESM1_ESM.xlsx"  # another article's file
    picture = SN_FOLDER + "41588_2015_BFng3396_Fig1_ESM.jpg"
    state.cdn = {"/doi/" + SN_DOI: sn_page(*(SN_FOLDER + n for n in SN_NAMES), other, picture, SN_FOLDER + SN_NAMES[0]),
                 **{SN_FOLDER + n: f"body of {n}".encode() for n in SN_NAMES},
                 other: b"not ours", picture: b"a picture"}
    got = sn_run(base, tmp_path, supplement=True)
    assert (got.supplement, got.supplement_from) == (Supplement.IN_HAND, "publisher")
    assert got.supplement_files == SN_NAMES, "each file once, in name order; no other article's file and no picture"
    for n in SN_NAMES:
        assert (tmp_path / f"pmid-{PMID}.suppl-{n}").read_bytes() == f"body of {n}".encode()
    asked = [r for r in state.requests if r.startswith(("/doi/", "/esm/"))]
    assert asked == ["/doi/" + SN_DOI, *(SN_FOLDER + n for n in SN_NAMES)], "one page, then its files, and nothing else"
    assert not any("/crossref" in r for r in state.requests)


def test_a_page_that_names_no_file_says_so_and_asks_the_host_for_nothing(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([{**PAYWALLED, "doi": SN_DOI}])
    state.cdn = {"/doi/" + SN_DOI: sn_page()}
    got = sn_run(base, tmp_path, supplement=True)
    assert got.supplement is Supplement.NOT_IN_EUROPEPMC and got.supplement_files == ()
    assert "names no supplementary file" in got.supplement_detail
    assert not any(r.startswith("/esm/") for r in state.requests)


def test_a_page_that_does_not_answer_is_said_so_and_is_not_no_supplement(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([{**PAYWALLED, "doi": SN_DOI}])
    got = sn_run(base, tmp_path, supplement=True)
    assert got.supplement_files == () and "page did not answer (HTTP 404" in got.supplement_detail


def test_a_file_the_page_names_and_the_host_does_not_serve_is_left_out_and_the_rest_kept(service, tmp_path: Path) -> None:
    state, base = service
    state.search = search([{**PAYWALLED, "doi": SN_DOI}])
    state.cdn = {"/doi/" + SN_DOI: sn_page(*(SN_FOLDER + n for n in SN_NAMES)), SN_FOLDER + SN_NAMES[1]: b"%PDF-1.4"}
    assert sn_run(base, tmp_path, supplement=True).supplement_files == (SN_NAMES[1],)


def test_no_publisher_identifier_means_no_path_is_built(service, tmp_path: Path) -> None:
    # the identifier is the publisher's own, from its own record of the article; with none, there is no path to
    # ask for, and a path invented from the DOI that happened to answer would be worse than a miss (RM40)
    state, base = service
    state.search, state.crossref = search([PAYWALLED]), crossref(None)
    got = run(base, tmp_path, supplement=True)
    assert got.supplement_files == () and "no publisher identifier" in got.supplement_detail
    assert not any("-mmc" in r for r in state.requests)


def test_an_archive_from_europe_pmc_means_the_publisher_is_left_alone(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([{**HIT, "doi": DOI, "hasSuppl": "Y"}]), (200, JATS.encode())
    state.supplementary, state.crossref = (200, archive()), crossref(IDENT)
    got = run(base, tmp_path, supplement=True)
    assert (got.supplement, got.supplement_from) == (Supplement.IN_HAND, "europepmc")
    assert not any("/crossref" in r or "-mmc" in r for r in state.requests)


def test_the_command_says_where_the_publishers_file_landed(
        service, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    state, base = service
    state.search, state.crossref = search([PAYWALLED]), crossref(IDENT)
    state.cdn = {cdn_path(7, ".xls"): b"\xd0\xcf coefficients"}
    monkeypatch.setenv("CURATION_CACHE", str(tmp_path))
    monkeypatch.setattr("just_dna_curation.cli.fetch",
                        lambda p, cache, supplement=False: run(base, cache, supplement=supplement))
    out = CliRunner().invoke(app, ["fetch", "--supplement", str(PMID)])
    assert out.exit_code == 4  # the abstract alone is still not the full text
    assert "suppl-mmc7.xls" in out.stdout and "the publisher's file mmc7.xls" in out.stdout
    assert "browser step" not in out.stdout, "a supplement in hand is not a dead end to be sent onward from"


def test_every_request_says_what_the_client_is(service, tmp_path: Path) -> None:
    # measured: the library's default name is refused 403 by the publisher's static host and any ordinary one is
    # served, so a silent client found nothing on the very paper this rung was built for
    state, base = service
    state.agents.clear()
    state.search, state.crossref = search([PAYWALLED]), crossref(IDENT)
    state.cdn = {cdn_path(1, ".pdf"): b"%PDF-1.4"}
    run(base, tmp_path, supplement=True)
    assert state.agents and all(a.startswith("curate/") for a in state.agents), state.agents


def test_a_download_that_stops_early_is_unreachable_rather_than_a_crash(monkeypatch: pytest.MonkeyPatch) -> None:
    """The scout, 2026-12-24: `curate fetch --supplement` on three PMIDs crashed with an uncaught IncompleteRead
    when one download broke off, where each PMID finished when run alone. IncompleteRead is an HTTPException, not
    an OSError, so it fell through the handler that sorts a failure into what the caller should do next."""
    import http.client
    from just_dna_curation import fetch as mod

    def breaks_off(*_args: object, **_kwargs: object) -> bytes:
        raise http.client.IncompleteRead(b"half a table", 4096)

    monkeypatch.setattr(mod, "_get", breaks_off)
    reply = mod._request("https://example.invalid/table.xlsx", timeout=5)
    assert reply.outcome is mod.Outcome.UNREACHABLE          # retry, never "the paper has no supplement"
    assert "IncompleteRead" in (reply.detail or "")


# PMC's open-data store (RM47), measured on Cho 2024 (PMC11043400): the article under `<PMC id>.<version>.`, its
# figures as jpg, and its supplementary files under the publisher's names, all in one folder.
def folder(version: int, files: dict[str, bytes], pmcid: str = PMCID) -> dict[str, bytes]:
    own = {f"{pmcid}.{version}.{ext}": b"the article" for ext in ("json", "pdf", "txt", "xml")}
    return {f"{pmcid}.{version}/{name}": body for name, body in (own | files).items()}


def in_cache(cache: Path) -> dict[str, bytes]:
    head = f"pmid-{PMID}.suppl-"
    return {p.name.removeprefix(head): p.read_bytes() for p in cache.glob(head + "*")}


TABLES = {"41467_MOESM1_ESM.pdf": b"%PDF methods", "Table S4 (all).xlsx": b"PK table"}


@pytest.mark.parametrize("answer", [(503, b""), (200, b'<?xml version="1.0"?><ns4:fullTextXMLBean/>')])
def test_the_open_data_store_serves_what_europe_pmc_does_not(service, tmp_path: Path, answer) -> None:
    state, base = service
    state.search, state.full, state.supplementary = search([HIT | {"hasSuppl": "Y"}]), (200, JATS.encode()), answer
    state.store = (folder(1, {"old.xlsx": b"first version"}) | folder(2, TABLES | {"a_Fig1_HTML.jpg": b"a figure"})
                   | folder(1, {"other.xlsx": b"another article"}, PMCID + "0"))
    got = run(base, tmp_path, supplement=True)
    assert (got.supplement, got.supplement_from) == (Supplement.IN_HAND, "pmc-open-data")
    assert in_cache(tmp_path) == TABLES, "the newest version's supplement: no article, no figure, no other article"
    assert got.supplement_files == tuple(sorted(TABLES))
    assert "1 picture(s) left out" in got.open_data_detail
    assert not any(r.startswith("/crossref") for r in state.requests), "nothing is left to ask the publisher for"


def test_a_file_the_store_breaks_off_is_a_retry_and_never_the_whole_supplement(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full = search([HIT]), (200, JATS.encode())
    whole = folder(1, TABLES)
    lost = f"{PMCID}.1/41467_MOESM1_ESM.pdf"

    class Lossy(dict):  # listed, and answering 503 when asked for
        def get(self, k, default=None):
            return default if k == lost else super().get(k, default)

    state.store = Lossy(whole)
    got = run(base, tmp_path, supplement=True)
    assert got.supplement is Supplement.UNREACHABLE
    assert set(in_cache(tmp_path)) == set(got.supplement_files) == set(TABLES) - {"41467_MOESM1_ESM.pdf"}
    assert "41467_MOESM1_ESM.pdf did not arrive" in got.open_data_detail


@pytest.mark.parametrize(("store", "status", "said", "known"), [
    ({}, 200, "does not hold", Supplement.NOT_IN_EUROPEPMC),
    (folder(1, {}), 200, "no supplementary file", Supplement.NOT_IN_EUROPEPMC),
    (folder(1, TABLES), 503, "did not arrive", Supplement.UNREACHABLE)])
def test_a_store_that_gives_nothing_says_which_nothing_and_the_publisher_is_asked(
        service, tmp_path: Path, store, status, said, known) -> None:
    state, base = service
    state.search = search([PAYWALLED | {"pmcid": PMCID}])
    state.supplementary = (200, b'<?xml version="1.0"?><ns4:fullTextXMLBean/>')
    state.store, state.store_status, state.crossref = store, status, crossref(IDENT)
    got = run(base, tmp_path, supplement=True)
    assert said in got.open_data_detail and got.supplement is known and got.supplement_files == ()
    state.cdn = {cdn_path(1, ".pdf"): b"%PDF-1.4"}
    got = run(base, tmp_path, supplement=True)
    assert (got.supplement, got.supplement_from) == (Supplement.IN_HAND, "publisher")


def test_the_store_is_not_asked_unless_the_supplement_was(service, tmp_path: Path) -> None:
    state, base = service
    state.search, state.full, state.store = search([HIT]), (200, JATS.encode()), folder(1, TABLES)
    run(base, tmp_path)
    assert not any(r.startswith("/open-data") for r in state.requests)


def test_the_command_says_where_the_stores_files_landed(service, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    state, base = service
    state.search, state.full, state.store = search([HIT]), (200, JATS.encode()), folder(1, TABLES)
    monkeypatch.setenv("CURATION_CACHE", str(tmp_path))
    monkeypatch.setattr("just_dna_curation.cli.fetch",
                        lambda p, cache, supplement=False: run(base, cache, supplement=supplement))
    out = CliRunner().invoke(app, ["fetch", "--supplement", str(PMID)])
    assert out.exit_code == 0, out.stdout
    for name in TABLES:
        assert f"{tmp_path / f'pmid-{PMID}.suppl-{name}'}  from PMC's open-data store" in out.stdout
