"""A non-human variant's identity, from the species' own records (ROADMAP RM48).

Anton, 2026-12-24: "The enrichment step MUST LOOK IN SPECIES SPECIFIC databases. So if it is human it searches
human, if it is dogs it searches dogs." He is right, and the source exists. Ensembl keeps a variation database per
species, and the dog's is fed by EVA, the dbSNP archive, DGVa and OMIA; EVA is where NCBI moved non-human
variation when dbSNP became human-only. So "dbSNP has no dog" is true and "a dog variant has no record" is not.

What it gives is **identity**: the record's name, its alleles and what it does to a protein. It gives no frequency
in a breed and no catalogue of trait associations, so nothing here lets a row say how common anything is.

Two steps stand between our row and that record, and each can fail silently, so each is checked.

**The build.** Ensembl serves one assembly per species, and nearly every dog paper states an older one. A position
is lifted with a UCSC chain before it is asked about. **A lift never says it went to the wrong place**: the first
one made here returned a clean single mapping, same strand, into another dog assembly entirely, because the chain
nicknamed `canFam6` is `Dog10K_Boxer_Tasha` rather than the current build (measured 2026-12-24). The guard is
`assembly.bases_at`: the base at the destination must be the base the row claims, or the lift is not used.

**The table below is ours, not the library's.** It names which assembly Ensembl serves per species and which chain
file reaches it, because nothing we install states either. It is checked by the base check rather than trusted.
"""

from __future__ import annotations

import json
import urllib.error
from functools import lru_cache
from pathlib import Path
from typing import Callable

# Ensembl's name for a species, and the one assembly its variation database is keyed on
ENSEMBL = {
    9615: ("canis_lupus_familiaris", "ROS_Cfam_1.0"),
    9685: ("felis_catus", "Felis_catus_9.0"),
    9913: ("bos_taurus", "ARS-UCD1.2"),
    9796: ("equus_caballus", "EquCab3.0"),
    10090: ("mus_musculus", "GRCm39"),
}

# the UCSC chain that reaches the assembly Ensembl serves, by the build a row is written on; the file is looked
# for under <assemblies>/chains/
CHAINS = {
    ("CanFam3.1", "ROS_Cfam_1.0"): "canFam3ToGCF_014441545.1.over.chain.gz",
    ("UU_Cfam_GSD_1.0", "ROS_Cfam_1.0"): "canFam4ToGCF_014441545.1.over.chain.gz",
    ("Felis_catus_9.0", "F.catus_Fca126_mat1.0"): "felCat9ToGCF_018350175.1.over.chain.gz",
}

# which species an assembly belongs to, for deciding **which database to ask** when nothing else states it. A
# module's spec never takes a species from here: what we publish comes from the library or from a curator. The
# answer this table leads to is checked twice over — the base at the position, and the record's alleles — so a
# wrong row here cannot turn into a confident claim, only into a record that does not match.
BUILD_TAXON = {
    "CanFam3.1": 9615, "ROS_Cfam_1.0": 9615, "UU_Cfam_GSD_1.0": 9615,
    "Felis_catus_9.0": 9685, "F.catus_Fca126_mat1.0": 9685,
    "ARS-UCD1.2": 9913, "ARS-UCD2.0": 9913, "UMD3.1": 9913,
    "EquCab3.0": 9796, "EquCab2.0": 9796,
    "GRCm39": 10090, "GRCm38": 10090,
}

REGION = ("https://rest.ensembl.org/overlap/region/{species}/{chrom}:{lo}-{hi}"
          "?feature=variation;content-type=application/json")


def ensembl_of(taxon: int | None) -> tuple[str, str] | None:
    """The species' name and the assembly Ensembl serves for it, or None for a species it is not asked about."""
    return ENSEMBL.get(taxon) if taxon is not None else None


def chain_for(root: Path, build: str, target: str) -> Path | None:
    """The chain file reaching the assembly Ensembl serves, or None where none is named or none is on disk."""
    name = CHAINS.get((build, target))
    if name is None:
        return None
    path = root / "chains" / name
    return path if path.is_file() else None


@lru_cache(maxsize=4)
def _chain(path: str):
    """A chain file parsed once: parsing it takes seconds and a module asks about every one of its rows."""
    from pyliftover import LiftOver
    return LiftOver(path)


def lift(chain: Path, chrom: str, position: int) -> tuple[str, int, str] | None:
    """The same site on the chain's target assembly as (sequence name, position, strand), or None where it does
    not map or maps more than once.

    More than one mapping is not a position: it is a region the two assemblies disagree about, and picking the
    first would answer confidently from a disagreement. **The strand is returned because it changes the letters**:
    where the target runs the other way, `G>T` there is `C>A`, and a caller that drops it can read an A/T or C/G
    site as agreeing when it does not."""
    name = chrom if chrom.lower().startswith("chr") else f"chr{chrom}"
    try:
        mapped = _chain(str(chain)).convert_coordinate(name, position - 1)  # pyliftover counts from zero
    except (OSError, ValueError):
        return None
    if not mapped or len(mapped) != 1:
        return None
    target, zero_based, strand, _score = mapped[0]
    return target, zero_based + 1, strand


NEAR = 3   # how far either side of a site its records are read: one codon


def records_at(species: str, chrom: str, position: int, cache: Path, get: Callable[[str], bytes],
               length: int = 1) -> list[dict] | None:
    """Every variant Ensembl records within a codon of that stretch, kept under the cache; None where it could not
    be asked (no network, a refusal, an answer that is not the shape it should be), which is unknown rather than
    none recorded.

    The neighbours are read because the site alone is not enough. Ensembl writes a deletion one position on and
    without its anchor letter, so an exact look answered "0 records" for two dog deletions it holds; and a change
    one base along can carry the same two letters (`matching`, `neighbours`)."""
    held = cache / "ensembl-species" / f"{species}-{chrom}-{position}-{length}-near{NEAR}.json"
    if held.is_file():
        try:
            return json.loads(held.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
    try:
        answer = json.loads(get(REGION.format(species=species, chrom=chrom, lo=max(1, position - NEAR),
                                              hi=position + length - 1 + NEAR)))
    except (urllib.error.URLError, OSError, ValueError, TimeoutError):
        return None
    if not isinstance(answer, list):
        return None
    kept = [{"id": v.get("id"), "alleles": v.get("alleles"), "consequence": v.get("consequence_type"),
             "source": v.get("source"), "start": v.get("start")} for v in answer if isinstance(v, dict)]
    try:
        held.parent.mkdir(parents=True, exist_ok=True)
        held.write_text(json.dumps(kept), encoding="utf-8")
    except OSError:
        pass
    return kept


def _event(position: int, a: str, b: str) -> tuple[int, frozenset[str]]:
    """One change as where it starts and its two alleles, the letters both begin with taken off: `GCTAT>G` at 6 and
    Ensembl's `CTAT/-` at 7 are the same event."""
    a, b = a.upper().replace("-", ""), b.upper().replace("-", "")
    while a and b and a[0] == b[0] and a != b:
        a, b, position = a[1:], b[1:], position + 1
    return position, frozenset({a, b})


def _events(record: dict) -> set[tuple[int, frozenset[str]]]:
    alleles = [str(x) for x in record.get("alleles") or []]
    start = record.get("start")
    return {_event(start, alleles[0], x) for x in alleles[1:]} if isinstance(start, int) and alleles else set()


def matching(records: list[dict], position: int, ref: str, alt: str) -> dict | None:
    """The record that is this very change, by its place and its letters, or None."""
    want = _event(position, ref, alt)
    return next((r for r in records if want in _events(r)), None)


def neighbours(records: list[dict], position: int, ref: str, alt: str) -> list[dict]:
    """The records within a codon that carry the same letters at another place. **Reading the reference cannot tell
    these from the row's own change.** The dog module's PDE6B row stood one base off its paper's (`TGG>TGA` for
    `TGG>TAG`): both sites read C, both are C>T, both end the protein at the same codon, and every check passed."""
    at, letters = _event(position, ref, alt)
    return [r for r in records if any(x == letters and p != at for p, x in _events(r))]
