"""`curate check seed`: every frozen seed table against the pull it came from, cell by cell.

A seed is the module's tables as the registry shipped them, frozen before any curated row, and the whole worth of
that freeze is that a reader can take what it says as the panel's own words. Three days of CYP2C9's alleles and
3,705 lines of diplotype prose went the other way: cells we wrote sit in a frozen file wearing the panel's
authority, because nothing compares the freeze against what was pulled (654130660, RM33, D29).

So this check names **every differing cell**, never a count, and answers the question that matters, which is not
"does this cell differ" but **whose words are these**:

- `seed_ours`     the module declares the difference as ours, with its reason (`seed/DECLARED.csv`).
- `seed_undeclared`  it differs and nothing says whose words it holds. That is unknown, not a fault and not a pass:
                  a cell rewritten on purpose for a reader and a cell filled from a guess look identical here.
- `no_pull`       the module records no pull to compare against. A module pulled before the record existed has
                  none, which is honest; nothing is guessed from git by this code.

Nothing here is a failure, and that is deliberate. A difference is evidence, and who decides what it means is the
person reading the listing.
"""

from __future__ import annotations

import csv
import io
import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

from just_dna_curation.check import Finding, Kind
from just_dna_curation.seed import PANEL_TABLES, SEED_TABLES

PULL_RECORD = "PULL.json"  # written into seed/ by `curate pull` (RM33): where this module came from
DECLARED = "DECLARED.csv"  # written into seed/ by hand: which differences are ours, and why
DECLARED_HEADER = ("table", "key", "column", "whose", "why")
WHOSE = ("ours",)  # the pull's own words need no declaration; only our hand in a frozen file does
EVERY_ROW = "*"  # a declaration's key, where a whole column of a table is ours

# The columns that identify a row, so a cell can be compared against the cell that means the same thing rather than
# against whatever sits on the same line. A table not named here is paired by line, and the check says so.
KEY_COLUMNS: dict[str, tuple[str, ...]] = {
    "variants.csv": ("rsid", "chrom", "start"),
    "studies.csv": ("rsid", "chrom", "start", "pmid"),
    "haplotypes.csv": ("gene", "haplotype_name", "chrom", "start"),
    "allele_function.csv": ("gene", "allele"),
    "diplotypes.csv": ("gene", "haplotype_a", "haplotype_b", "drug"),
}
SEEDABLE = (*SEED_TABLES, *PANEL_TABLES)


@dataclass(frozen=True)
class Pull:
    """What `seed/PULL.json` records: where the module was pulled from, and the commit the pull landed in."""
    registry: str
    namespace: str
    name: str
    version: str
    commit: str
    note: str = ""  # how the record was established, where it was not written by the pull itself

    def shown(self) -> str:
        return f"{self.namespace}/{self.name} {self.version} at {self.commit[:8]}"


@dataclass(frozen=True)
class Cell:
    """One differing cell, or one row present on a single side."""
    table: str
    key: str
    column: str  # "(row)" where a whole row is on one side only
    pull: str
    seed: str


def read_pull(seed_dir: Path) -> tuple[Pull | None, str]:
    """The module's pull record, and the reason there is none. Never guessed: a module with no record returns
    (None, reason), and the check says so rather than searching git for a commit that looks like a pull."""
    path = seed_dir / PULL_RECORD
    if not path.is_file():
        return None, f"no {PULL_RECORD}: nothing records which pull this seed was frozen from"
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, OSError) as e:
        return None, f"{PULL_RECORD} does not parse: {e}"
    if not isinstance(raw, dict):
        return None, f"{PULL_RECORD} is not an object"
    missing = [k for k in ("registry", "namespace", "name", "version") if not str(raw.get(k, "")).strip()]
    if missing:
        return None, f"{PULL_RECORD} has no {', '.join(missing)}"
    commit = str(raw.get("commit", "")).strip()
    if not commit:
        # `curate pull` cannot know the commit it will land in and does not guess one. The commit that added this
        # file is that commit, and git holds it, so it is read rather than remembered. Before the pull is
        # committed there is no such commit, and that is said rather than filled in (RM33).
        commit = added_in(seed_dir, PULL_RECORD) or ""
        if not commit:
            return None, (f"{PULL_RECORD} names no commit and is not committed yet, so the pull it records cannot "
                          f"be read back")
    return Pull(registry=str(raw["registry"]), namespace=str(raw["namespace"]), name=str(raw["name"]),
                version=str(raw["version"]), commit=commit, note=str(raw.get("note", ""))), ""


def added_in(seed_dir: Path, name: str) -> str | None:
    """The commit that added `seed_dir/name`, or None where git cannot say (uncommitted, or not a repository)."""
    done = subprocess.run(["git", "-C", str(seed_dir), "log", "--diff-filter=A", "-1", "--format=%H", "--", name],
                          capture_output=True, text=True, check=False)
    return done.stdout.strip() or None if done.returncode == 0 else None


def git_show(root: Path, commit: str, path: str) -> str | None:
    """A file as one commit holds it, or None where that commit does not hold it (or git cannot read the commit)."""
    done = subprocess.run(["git", "-C", str(root), "show", f"{commit}:{path}"],
                          capture_output=True, text=True, check=False)
    return done.stdout if done.returncode == 0 else None


def read_table(text: str) -> tuple[list[str], list[dict[str, str]]]:
    """A CSV's header and rows, every cell a string, missing cells read as empty."""
    rows = list(csv.reader(io.StringIO(text, newline="")))
    if not rows:
        return [], []
    header = [c.strip("﻿") for c in rows[0]]
    out = []
    for line in rows[1:]:
        if not line or (len(line) == 1 and not line[0].strip()):
            continue
        out.append({h: (line[i] if i < len(line) else "") for i, h in enumerate(header)})
    return header, out


def _shown(value: str, width: int = 100) -> str:
    """A cell's value for one line of a terminal. The whole value is in `--csv`'s listing, never only here: a
    conclusion cell runs to several hundred characters and a line that wraps four times hides what it carries."""
    return value if len(value) <= width else value[:width] + f"… (+{len(value) - width} characters)"


def _key_of(row: dict[str, str], cols: tuple[str, ...]) -> str:
    return "|".join(row.get(c, "") for c in cols)


def _paired(pull_rows: list[dict[str, str]], seed_rows: list[dict[str, str]], cols: tuple[str, ...]
            ) -> tuple[list[tuple[dict[str, str], dict[str, str]]], list[dict[str, str]], list[dict[str, str]]]:
    """Rows of the two sides paired by key, in the seed's order; then the rows only the pull has, and only the seed.

    A key held by several rows (a variant with two lines) pairs them in file order, so a duplicate key costs the
    pairing nothing and the extras are reported as rows on one side only."""
    by_key: dict[str, list[dict[str, str]]] = {}
    for row in pull_rows:
        by_key.setdefault(_key_of(row, cols), []).append(row)
    taken: dict[str, int] = {}
    pairs, only_seed = [], []
    for row in seed_rows:
        k = _key_of(row, cols)
        i = taken.get(k, 0)
        if i < len(by_key.get(k, [])):
            taken[k] = i + 1
            pairs.append((by_key[k][i], row))
        else:
            only_seed.append(row)
    only_pull = [row for k, rows in by_key.items() for row in rows[taken.get(k, 0):]]
    return pairs, only_pull, only_seed


def compare_table(table: str, pull_text: str, seed_text: str) -> tuple[list[Cell], bool]:
    """Every cell of one table that the seed and the pull disagree on, and whether rows were paired by key.

    A column only one side has is compared against an empty cell, so a column we added (`requires_callable`) shows
    its filled cells and nothing else."""
    pull_header, pull_rows = read_table(pull_text)
    seed_header, seed_rows = read_table(seed_text)
    cols = KEY_COLUMNS.get(table, ())
    keyed = bool(cols) and all(c in pull_header for c in cols) and all(c in seed_header for c in cols)
    if keyed:
        pairs, only_pull, only_seed = _paired(pull_rows, seed_rows, cols)
    else:  # no key both sides carry: pair by line, which is honest only because the listing says it did
        pairs = list(zip(pull_rows, seed_rows))
        only_pull, only_seed = pull_rows[len(pairs):], seed_rows[len(pairs):]
    columns = list(dict.fromkeys([*pull_header, *seed_header]))
    cells: list[Cell] = []
    for pull_row, seed_row in pairs:
        key = _key_of(seed_row, cols) if keyed else _key_of(seed_row, tuple(seed_header[:1]))
        for column in columns:
            a, b = pull_row.get(column, ""), seed_row.get(column, "")
            if a != b:
                cells.append(Cell(table, key, column, a, b))
    for row in only_pull:
        cells.append(Cell(table, _key_of(row, cols or tuple(pull_header[:1])), "(row)", "the pull holds it", ""))
    for row in only_seed:
        cells.append(Cell(table, _key_of(row, cols or tuple(seed_header[:1])), "(row)", "", "the seed holds it"))
    return cells, keyed


@dataclass(frozen=True)
class Declaration:
    table: str
    key: str
    column: str
    whose: str
    why: str

    def covers(self, cell: Cell) -> bool:
        return self.table == cell.table and self.column == cell.column and self.key in (EVERY_ROW, cell.key)


def read_declarations(seed_dir: Path) -> tuple[list[Declaration], list[str]]:
    """`seed/DECLARED.csv`, and the lines of it that are malformed. Absent: no declaration, which is not an error —
    a module whose seed is untouched declares nothing."""
    path = seed_dir / DECLARED
    if not path.is_file():
        return [], []
    header, rows = read_table(path.read_text(encoding="utf-8"))
    if tuple(header) != DECLARED_HEADER:
        return [], [f"{DECLARED} must have the columns {', '.join(DECLARED_HEADER)}, not {', '.join(header) or '(none)'}"]
    out, bad = [], []
    for n, row in enumerate(rows, start=2):
        d = Declaration(*(row.get(c, "").strip() for c in DECLARED_HEADER))
        if d.whose not in WHOSE:
            bad.append(f"{DECLARED} line {n}: whose is {d.whose!r}, not one of {', '.join(WHOSE)}")
        elif not (d.table and d.column and d.key and d.why):
            bad.append(f"{DECLARED} line {n}: table, key, column and why are all required")
        else:
            out.append(d)
    return out, bad


def check_module(root: Path, module: str) -> tuple[list[Finding], list[Cell]]:
    """One module's frozen tables against its pull. Returns the findings and the differing cells, in table order."""
    module_dir = root / "modules" / module
    seed_dir = module_dir / "seed"
    rel = Path("modules") / module / "seed"
    if not module_dir.is_dir():
        return [Finding(Kind.NO_MODULE, module, module_dir, "", "no such module")], []
    if not seed_dir.is_dir():
        return [Finding(Kind.NO_PULL, module, rel, "", "the module has no seed/: nothing is frozen to compare")], []
    pull, why = read_pull(seed_dir)
    if pull is None:
        return [Finding(Kind.NO_PULL, module, rel, "", why)], []
    declarations, malformed = read_declarations(seed_dir)
    findings = [Finding(Kind.MALFORMED, module, rel / DECLARED, "", m) for m in malformed]
    frozen = [t for t in SEEDABLE if (seed_dir / t).is_file()]
    if not frozen:
        findings.append(Finding(Kind.NO_PULL, module, rel, "", "seed/ holds none of the tables a seed freezes"))
        return findings, []
    cells: list[Cell] = []
    used: set[Declaration] = set()
    for table in frozen:
        pull_text = git_show(root, pull.commit, f"modules/{module}/spec/{table}")
        if pull_text is None:
            pull_text = git_show(root, pull.commit, f"modules/{module}/seed/{table}")
        if pull_text is None:
            findings.append(Finding(Kind.NO_PULL, module, rel / table, pull.shown(),
                                    f"the pull's commit holds no modules/{module}/spec/{table}, so this table is "
                                    "not compared"))
            continue
        differing, keyed = compare_table(table, pull_text, (seed_dir / table).read_text(encoding="utf-8"))
        findings.append(Finding(Kind.SEED_TABLE, module, rel / table, pull.shown(),
                                f"{len(differing)} differing cell(s)" + ("" if keyed else ", rows paired by line: "
                                "this table carries no key both sides have, so a row inserted on one side shifts "
                                "every cell after it")))
        for cell in differing:
            covering = next((d for d in declarations if d.covers(cell)), None)
            if covering is None:
                findings.append(Finding(Kind.SEED_UNDECLARED, module, rel / table, f"{cell.key}  {cell.column}",
                                        f"pull {_shown(cell.pull)!r} -> seed {_shown(cell.seed)!r}"))
            else:
                used.add(covering)
                findings.append(Finding(Kind.SEED_OURS, module, rel / table, f"{cell.key}  {cell.column}",
                                        f"{covering.why} | pull {_shown(cell.pull)!r} -> "
                                        f"seed {_shown(cell.seed)!r}"))
        cells.extend(differing)
    for d in declarations:
        if d not in used:
            findings.append(Finding(Kind.STALE_DECLARATION, module, rel / DECLARED, f"{d.table}  {d.key}  {d.column}",
                                    "declares a difference the seed does not hold"))
    return findings, cells


def modules_with_a_seed(root: Path) -> list[str]:
    return sorted(p.parent.name for p in (root / "modules").glob("*/seed") if p.is_dir())


def check_seed(root: Path, modules: list[str] | None = None) -> tuple[list[Finding], list[tuple[str, Cell]]]:
    """Every named module's frozen seed against its pull; every module with a seed when none is named."""
    names = modules if modules is not None else modules_with_a_seed(root)
    if not (root / "modules").is_dir():
        raise FileNotFoundError(f"{root / 'modules'} does not exist")
    findings: list[Finding] = []
    cells: list[tuple[str, Cell]] = []
    for module in names:
        got, differing = check_module(root, module)
        findings.extend(got)
        cells.extend((module, c) for c in differing)
    return findings, cells


def write_cells(path: Path, cells: list[tuple[str, Cell]], declarations: dict[str, list[Declaration]]) -> None:
    """The listing as a CSV, one line per differing cell, so the decision can be made cell by cell."""
    with path.open("w", encoding="utf-8", newline="") as fh:
        out = csv.writer(fh)
        out.writerow(("module", "table", "key", "column", "whose", "why", "pull", "seed"))
        for module, cell in cells:
            covering = next((d for d in declarations.get(module, []) if d.covers(cell)), None)
            out.writerow((module, cell.table, cell.key, cell.column, covering.whose if covering else "unknown",
                          covering.why if covering else "", cell.pull, cell.seed))
