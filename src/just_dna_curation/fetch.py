"""The article cache: an article's text fetched from Europe PMC into `$CURATION_CACHE/<key>.txt`, with a sidecar
`<key>.source.json` saying what was fetched (the open-access full text, or the abstract only), when, and the
text's sha256, so a text and a sidecar that do not belong together are seen.

The text is the article's, not ours: it stays in the cache, never in the repository, a message or an issue.
Ported from longevity-loci's `loci fetch`; the service's base address is a parameter, so the tests serve answers
from a local HTTP server and the code that reads them runs whole."""

from __future__ import annotations

import hashlib
import html
import json
import logging
import os
import re
import urllib.error
import urllib.request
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


def _get(url: str, timeout: float, body: bytes | None = None) -> bytes:
    """A GET, or with `body` a POST of JSON (a GraphQL API that answers no GET)."""
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"} if body is not None else {})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _request(url: str, timeout: float, body: bytes | None = None) -> _Reply:
    """One GET (or POST of `body`), its failure sorted by what the caller should do next."""
    try:
        return _Reply(None, _get(url, timeout) if body is None else _get(url, timeout, body))
    except urllib.error.HTTPError as e:
        kind = Outcome.UNREACHABLE if e.code in RETRYABLE_HTTP else Outcome.REFUSED
        return _Reply(kind, status=e.code, detail=f"HTTP {e.code} from {url}")
    except (OSError, TimeoutError) as e:  # URLError, a reset or a timeout while reading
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
    except zipfile.BadZipFile:
        path.unlink(missing_ok=True)
        return Supplement.HELD, ()
    return Supplement.IN_HAND, names


def fetch(pmid: int | str, cache: Path, timeout: float = 60, base: str = EUROPE_PMC, ncbi: str = NCBI_EFETCH,
          supplement: bool = False) -> Fetched:
    """Fetch one article's text into the cache; the open full text when Europe PMC has one, else PMC's own copy at
    NCBI where the article is in PMC (the sidecar's `via` says which), else the abstract.
    A full text Europe PMC does not serve (404) falls back to the abstract; a busy or failing service does not
    (PMC's copy at NCBI is still asked then, and only its full text is taken),
    so a transient fault never replaces a cached full text by an abstract. `pmid` is a PMID, or a preprint's Europe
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
    abstract = strip_tags(hit.get("abstractText") or "")
    if text is None and abstract.strip():
        text, source, url, via = abstract, Source.ABSTRACT, search, "europepmc"
    if text is None or source is None:
        return Fetched(Outcome.NO_TEXT, key, title=hit.get("title"), supplement=supp, supplement_files=supp_files,
                       doi=hit.get("doi"))
    sidecar = {"key": key, "pmid": None if preprint else pmid, "preprint": pmid if preprint else None, "pmcid": pmcid, "source": source.value, "via": via, "url": url,
               "title": hit.get("title"), "fetched": datetime.now(UTC).isoformat(timespec="seconds"),
               "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
               # what Europe PMC holds by way of supplementary files, never what the article has (RM40)
               "supplement": supp.value, "supplement_files": list(supp_files)}
    _write(cache / f"{key}.txt", text)
    _write(cache / f"{key}.source.json", json.dumps(sidecar, indent=2) + "\n")
    return Fetched(Outcome.FETCHED, key, source, hit.get("title"), supplement=supp, supplement_files=supp_files,
                   doi=hit.get("doi"))
