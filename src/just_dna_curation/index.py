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

from just_dna_curation.check import _load_row, load_corpus, seed_tiers

INDEX_DIR = "index"
VARIANT_COLUMNS = ("rsid", "module", "in_seed", "seed_tier", "curated", "verdict", "tier")
STUDY_COLUMNS = ("key", "pmid", "doi", "title", "depth", "curated_in", "seed_cites_in", "rsids")
CONDITION_COLUMNS = ("module", "trait", "rows", "rows_with_odds", "per_copy", "other_model", "measures",
                     "largest_odds", "largest_odds_row")
ODDS_MEASURES = ("OR", "HR")  # a ratio a reader's own chance can be worked out from; a beta is not one
RSID_NUMBER = re.compile(r"^rs(\d+)$")


def _rsid_key(rsid: str) -> tuple[int, int, str]:
    m = RSID_NUMBER.match(rsid)
    return (0, int(m.group(1)), "") if m else (1, 0, rsid)


def _seed_tiers(seed: Path) -> dict[str, str]:
    """Each seed rsid with the tier its flags give, empty when none."""
    return seed_tiers(seed.parent.parent) or {}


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
    lines = conditions(root)
    out = {"variants.csv": _csv(VARIANT_COLUMNS, variants), "studies.csv": _csv(STUDY_COLUMNS, studies),
           "conditions.csv": _csv(CONDITION_COLUMNS, lines)}
    facts = condition_facts(root, lines)
    if facts is not None:
        out["condition_facts.csv"] = _csv(*facts)
    return out


FACTS, NAMES = "scout/leads/condition-age-sex.tsv", "scout/leads/condition-traits.tsv"
OURS = ("rows_with_odds", "per_copy", "other_model", "measures", "largest_odds", "largest_odds_row")


def condition_facts(root: Path, lines: list[dict]) -> tuple[tuple[str, ...], list[dict]] | None:
    """One line per condition a reader would name: how common it is and at what age, as the scout's table holds
    it, beside what our rows say of its odds. None where the tree holds neither table (a module tree in a test).

    The scout's table names a condition in a reader's words and ours names a trait per module, so a third file
    says which traits a condition takes; one condition may take several (a stroke from a clot is three traits) and
    in several modules. The scout's own count of rows is left out, since it was true the day it was written.
    **A name in either file that the other side does not have is an error, never a line left out**: a condition
    silently missing from a chart reads as one nobody studied."""
    import csv
    facts_path, names_path = root / FACTS, root / NAMES
    if not facts_path.is_file() and not names_path.is_file():
        return None
    with facts_path.open(encoding="utf-8", newline="") as fh:
        facts = list(csv.DictReader(fh, delimiter="\t"))
    with names_path.open(encoding="utf-8", newline="") as fh:
        names = list(csv.DictReader(fh, delimiter="\t"))
    by_key = {(c["module"], c["trait"]): c for c in lines}
    takes: dict[str, list[tuple[str, str]]] = {}
    for n in names:
        takes.setdefault(n["condition"], []).append((n["module"], n["trait"] or ""))
    wrong = [f"{NAMES} names {m}/{t or '(no trait)'} for {c}, and no row has it"
             for c, keys in sorted(takes.items()) for m, t in keys if (m, t) not in by_key]
    wrong += [f"{NAMES} names {c}, which {FACTS} does not hold" for c in sorted(set(takes) - {f["condition"] for f in facts})]
    wrong += [f"{FACTS} holds {f['condition']}, which {NAMES} gives no trait" for f in facts if f["condition"] not in takes]
    if wrong:
        raise ValueError("; ".join(wrong))
    theirs = tuple(c for c in (facts[0] if facts else {}) if c not in ("condition", "modules", "rows_with_odds"))
    out = []
    for f in facts:
        ours = [by_key[k] for k in sorted(takes[f["condition"]])]
        far = max((c for c in ours if c["largest_odds"]),
                  key=lambda c: max(float(c["largest_odds"]), 1 / float(c["largest_odds"])), default=None)
        line = {"condition": f["condition"], "modules": "|".join(sorted({c["module"] for c in ours})),
                "traits": "|".join(f"{c['module']}/{c['trait']}" for c in ours),
                "rows_with_odds": sum(int(c["rows_with_odds"]) for c in ours),
                "per_copy": sum(int(c["per_copy"]) for c in ours),
                "other_model": sum(int(c["other_model"]) for c in ours),
                "measures": "|".join(sorted({m for c in ours for m in str(c["measures"]).split("|") if m})),
                "largest_odds": far["largest_odds"] if far else "",
                "largest_odds_row": f"{far['module']}/{far['largest_odds_row']}" if far else ""}
        line.update({c: f[c] for c in theirs})
        out.append(line)
    return ("condition", "modules", "traits", *OURS, *theirs), out


def _ratio(row: dict) -> tuple[str, float, str] | None:
    """A row's ratio as (measure, size, model), or None where it states none a chance can be worked out from."""
    effect = row.get("effect")
    if not isinstance(effect, dict) or effect.get("effect_measure") not in ODDS_MEASURES:
        return None
    try:
        size = float(effect.get("effect_size"))
    except (TypeError, ValueError):
        return None
    return (effect["effect_measure"], size, str(effect.get("effect_model") or "")) if size > 0 else None


def conditions(root: Path) -> list[dict]:
    """One line per module and trait: how many of its kept rows state a ratio, how many of those per copy, and the
    one furthest from 1 in either direction.

    What a chart of conditions can draw is exactly this: a trait whose rows state betas has no tile to colour, and
    a ratio that is not per copy cannot be multiplied by a count of copies. Dropped rows are left out. The rows of
    a module of one condition name no trait and stand on a line whose trait is empty."""
    found: dict[tuple[str, str], dict] = {}
    for mdir in sorted(d for d in (root / "modules").iterdir() if d.is_dir()):
        for path in sorted((mdir / "rows").glob("*.yaml")):
            row = _load_row(path)
            if not isinstance(row, dict) or row.get("verdict") == "dropped":
                continue
            # a module of one condition writes no trait on its rows: they count under an empty one, never nowhere
            trait = row["trait"] if isinstance(row.get("trait"), str) else ""
            line = found.setdefault((mdir.name, trait), {
                "module": mdir.name, "trait": trait, "rows": 0, "rows_with_odds": 0, "per_copy": 0,
                "other_model": 0, "measures": set(), "far": 0.0, "largest_odds": "", "largest_odds_row": ""})
            line["rows"] += 1
            ratio = _ratio(row)
            if ratio is None:
                continue
            measure, size, model = ratio
            line["rows_with_odds"] += 1
            line["per_copy" if model == "per_allele" else "other_model"] += 1
            line["measures"].add(measure)
            far = max(size, 1 / size)
            if far > line["far"]:
                line["far"], line["largest_odds"], line["largest_odds_row"] = far, f"{size:g}", path.stem
    out = []
    for key in sorted(found):
        line = found[key]
        line["measures"] = "|".join(sorted(line["measures"]))
        del line["far"]
        out.append(line)
    return out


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
