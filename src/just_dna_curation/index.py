"""The joint index: every variant and every article across all modules, so a curator or the scout sees what another
module already holds or cites before taking it up (the person, 2026-11-29: "a joint table of already reviewed variants
and studies in all modules to avoid duplicates").

Generated from the modules' seeds, rows and the corpus, never edited by hand; `curate index --check` says whether the
committed copy is current."""

from __future__ import annotations

import csv
import io
import re
from collections import defaultdict
from pathlib import Path

from just_dna_curation.check import _load_row, load_corpus

INDEX_DIR = "index"
VARIANT_COLUMNS = ("rsid", "module", "in_seed", "seed_tier", "curated", "verdict", "tier")
STUDY_COLUMNS = ("key", "pmid", "doi", "title", "depth", "curated_in", "seed_cites_in", "rsids")
RSID_NUMBER = re.compile(r"^rs(\d+)$")


def _rsid_key(rsid: str) -> tuple[int, int, str]:
    m = RSID_NUMBER.match(rsid)
    return (0, int(m.group(1)), "") if m else (1, 0, rsid)


def _seed_tiers(seed: Path) -> dict[str, str]:
    """Each seed rsid with the tier its flags give, empty when none."""
    tiers: dict[str, str] = {}
    if not seed.is_file():
        return tiers
    with seed.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rsid = row.get("rsid") or ""
            if not rsid:
                continue
            tier = next((t[5:] for t in re.split(r"[|;]", row.get("flags") or "") if t.startswith("tier:")), "")
            tiers.setdefault(rsid, tier)
    return tiers


def _seed_citations(seed: Path) -> list[tuple[str, str]]:
    """Each (PMID, rsid) a seed's studies.csv cites; a line with no numeric PMID (NONE, a DOI only) is left out."""
    if not seed.is_file():
        return []
    with seed.open(newline="", encoding="utf-8") as f:
        return sorted({(r["pmid"].strip(), r.get("rsid") or "") for r in csv.DictReader(f)
                       if (r.get("pmid") or "").strip().isdigit()})


def _csv(columns: tuple[str, ...], rows: list[dict]) -> str:
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=columns, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


def build(root: Path) -> dict[str, str]:
    """The index's two tables, as their file names and text."""
    modules_dir = root / "modules"
    variants: list[dict] = []
    cites: dict[str, dict[str, set[str]]] = defaultdict(lambda: {"curated": set(), "seed": set(), "rsids": set()})
    for module in sorted(d.name for d in modules_dir.iterdir() if d.is_dir()):
        mdir = modules_dir / module
        seed = _seed_tiers(mdir / "seed" / "variants.csv")
        curated: dict[str, dict] = {}
        for path in sorted((mdir / "rows").glob("*.yaml")):
            row = _load_row(path)
            if not isinstance(row, dict):
                continue
            rsid = row.get("rsid") if isinstance(row.get("rsid"), str) else path.stem
            curated[rsid] = row
            for study in row.get("studies") or []:
                if isinstance(study, dict) and isinstance(study.get("note"), str):
                    cites[study["note"]]["curated"].add(module)
                    cites[study["note"]]["rsids"].add(rsid)
        for pmid, rsid in _seed_citations(mdir / "seed" / "studies.csv"):
            cites[f"pmid-{pmid}"]["seed"].add(module)
            cites[f"pmid-{pmid}"]["rsids"].add(rsid)
        for rsid in sorted(set(seed) | set(curated), key=_rsid_key):
            row = curated.get(rsid, {})
            tier = row.get("tier")
            variants.append({
                "rsid": rsid, "module": module, "in_seed": "yes" if rsid in seed else "no",
                "seed_tier": seed.get(rsid, ""), "curated": "yes" if rsid in curated else "no",
                "verdict": row.get("verdict", "") if row else "",
                "tier": (tier.get("value", "") if isinstance(tier, dict) else "") if row else "",
            })
    variants.sort(key=lambda v: (_rsid_key(v["rsid"]), v["module"]))
    notes, _ = load_corpus(root / "corpus")
    studies = []
    for key in sorted(set(notes) | set(cites)):
        note = notes.get(key)
        fm = _front(note.path) if note else {}
        c = cites.get(key, {"curated": set(), "seed": set(), "rsids": set()})
        studies.append({
            "key": key, "pmid": fm.get("pmid") or (key.removeprefix("pmid-") if key.startswith("pmid-") else ""),
            "doi": fm.get("doi", ""), "title": (note.title or "") if note else "", "depth": note.depth if note else "",
            "curated_in": "|".join(sorted(c["curated"])), "seed_cites_in": "|".join(sorted(c["seed"])),
            "rsids": "|".join(sorted(c["rsids"], key=_rsid_key)),
        })
    return {"variants.csv": _csv(VARIANT_COLUMNS, variants), "studies.csv": _csv(STUDY_COLUMNS, studies)}


def _front(path: Path) -> dict:
    from just_dna_curation.check import _front_matter
    fm, _ = _front_matter(path.read_text(encoding="utf-8"))
    return {k: "" if v is None else str(v) for k, v in fm.items()}


def write(root: Path) -> list[Path]:
    out = root / INDEX_DIR
    out.mkdir(exist_ok=True)
    written = []
    for name, text in build(root).items():
        (out / name).write_text(text, encoding="utf-8")
        written.append(out / name)
    return written


def stale(root: Path) -> list[str]:
    """The index files whose committed text differs from what the modules and corpus give now (missing included)."""
    out = root / INDEX_DIR
    return [name for name, text in build(root).items()
            if not (out / name).is_file() or (out / name).read_text(encoding="utf-8") != text]
