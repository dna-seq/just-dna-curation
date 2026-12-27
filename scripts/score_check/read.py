"""The one read of the intelligence score check (docs/SCORES_VALIDATION.md, which fixes every rule used here).

    python scripts/score_check/read.py RUN COLOUR_RUN REPO PHENOTYPES people     who can be read, counted; no score
    python scripts/score_check/read.py RUN COLOUR_RUN REPO PHENOTYPES coverage   each score's share of places; no answer
    python scripts/score_check/read.py RUN COLOUR_RUN REPO PHENOTYPES read       the read: RUN/result.json and result.md

RUN holds scores/PGS*.txt.gz (chr_name, chr_position, effect_allele, other_allele, effect_weight on GRCh37) and
filled/chr<N>.npz from scripts/colour_model/fill.py. COLOUR_RUN is the colour model's run folder: its design.npz
gives the people and their families, its ancestry.csv their group, its ancestry/components.npz their ten components
and its groups.csv the group of files each person's file belongs to. PHENOTYPES is openSNP's final phenotype table.

`read` refuses to run twice: it writes RUN/read.started first, and stops where that file exists."""

import csv
import gzip
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

import numpy as np

SCORES = ("PGS001232", "PGS001919")
CONTROL = "PGS002991"
DUMP = date(2025, 4, 7)
DR2, DRAWS, SEED = 0.3, 10_000, 54  # tests may lower DRAWS
LEAST = {"schooling": 100, "iq": 50, "height": 100}

# --------------------------------------------------------------------------------------------------------------
# what people said (the table of docs/SCORES_VALIDATION.md, and nothing else)

CLASS = {
    1: {"high school", "highschool diploma", "got ged", "vocational school", "tech/trade school", "no"},
    2: {"some university", "some college- no degree", "a.s"},
    3: {"bachelors", "bachelor's degree", "ba", "ba cum laude", "some graduate school",
        "graduate, some courses beyond", "licenciate degree (bologna treaty)",
        "incomplete higher education (bachelor's degree)"},
    4: {"ma", "ms", "masters degree", "graduate diploma", "jd", "md"},
    5: {"phd", "dd"},
}


def schooling_class(answer: str) -> int | None:
    a = " ".join(answer.lower().split())
    for k, said in CLASS.items():
        if a in said:
            return k
    if "associate" in a:
        return 2
    if a.startswith("bachelor"):
        return 3
    return None


def typed_iq(answer: str) -> float | None:
    """Exactly one number between 70 and 200, with or without a test's name after it; a range is not one number."""
    a = answer.lower()
    if re.search(r"\d\s*(?:-|–|to)\s*\d", a) or re.search(r"rs\d", a):
        return None
    # "sd 15", "4 sd=15", "wais-iv", "v" name a test or its scale, never a second score
    stripped = re.sub(r"\(.*?\)|sd\s*=?\s*\d+|wais-\w+|stanford-binet\s*\w*", " ", a)
    numbers = re.findall(r"\d+(?:\.\d+)?", stripped)
    if len(numbers) != 1 or not 70 <= float(numbers[0]) <= 200:
        return None
    return float(numbers[0])


def height_cm(answer: str) -> float | None:
    a = answer.lower().replace(",", ".").strip()
    cm = None
    if m := re.fullmatch(r"(\d)\s*(?:'|ft|feet|foot)\s*(\d{1,2}(?:\.\d+)?)?\s*(?:\"|''|in|inch|inches)?", a):
        cm = int(m[1]) * 30.48 + float(m[2] or 0) * 2.54
    elif m := re.fullmatch(r"(\d{3}(?:\.\d+)?)\s*(?:cm|centimeters|centimetres)?", a):
        cm = float(m[1])
    elif m := re.fullmatch(r"([12]\.\d{1,2})\s*(?:m|meters|metres)?", a):
        cm = float(m[1]) * 100
    return cm if cm is not None and 140 <= cm <= 210 else None


def birth_year(text: str) -> int | None:
    m = re.search(r"(18|19|20)\d\d", text or "")
    return int(m[0]) if m else None


def people(run: Path, colour: Path, phenotypes: Path) -> dict:
    """Everyone who can be read, with what they said classed; the counts of who was left out and why."""
    with np.load(colour / "design.npz", allow_pickle=False) as z:
        users, family = z["users"].tolist(), z["family"].tolist()
    group = {r["user"]: r["group"] for r in csv.DictReader((colour / "ancestry.csv").open())}
    csv.field_size_limit(10**9)
    with phenotypes.open(encoding="utf-8", errors="replace", newline="") as fh:
        rows = list(csv.reader(fh, delimiter=";"))
    head = rows[0]
    at = {name: head.index(name) for name in ("user_id", "date_of_birth", "chrom_sex", "Academic degree",
                                                "Highest Education", "IQ", "Height")}
    said: dict[str, dict[str, str]] = {}
    for r in rows[1:]:  # a person has one line per genotype file; the answers are the person's, so any line serves
        u = r[at["user_id"]]
        cur = said.setdefault(u, {})
        for name, i in at.items():
            if len(r) > i and r[i].strip() not in ("", "-") and name not in cur:
                cur[name] = r[i].strip()
    counts: Counter[str] = Counter()
    out = []
    for u, fam in zip(users, family, strict=True):
        counts["in the colour model's design"] += 1
        if group.get(u) != "EUR":
            counts[f"not read: group {group.get(u) or 'unplaced'}"] += 1
            continue
        s = said.get(u, {})
        year = birth_year(s.get("date_of_birth", ""))
        sex = {"XY": 1.0, "XX": 0.0}.get(s.get("chrom_sex", "").upper())
        person = {"user": u, "family": int(fam), "year": year, "sex": sex}
        classes = []
        for name in ("Academic degree", "Highest Education"):
            if name in s:
                k = schooling_class(s[name])
                counts[f"schooling: {name}: " + ("classed" if k else "left out: not in the table")] += 1
                if k:
                    classes.append(k)
        if classes:
            if year is not None and DUMP.year - year < 25:
                counts["schooling: left out: under 25"] += 1
            else:
                person["schooling"] = float(max(classes))
        if "IQ" in s:
            v = typed_iq(s["IQ"])
            counts["iq: " + ("one number" if v is not None else "left out: not one number between 70 and 200")] += 1
            if v is not None:
                person["iq"] = v
        if "Height" in s:
            v = height_cm(s["Height"])
            counts["height: " + ("read" if v is not None else "left out: not one height between 140 and 210 cm")] += 1
            if v is not None:
                person["height"] = v
        out.append(person)
    return {"people": out, "counts": dict(sorted(counts.items()))}


# --------------------------------------------------------------------------------------------------------------
# the scores

def score_file(path: Path) -> dict[tuple[str, int], tuple[str, str, float]]:
    with gzip.open(path, "rt") as fh:
        return {(r["chr_name"], int(r["chr_position"])): (r["effect_allele"].upper(), r["other_allele"].upper(),
                                                         float(r["effect_weight"]))
                for r in csv.DictReader(fh, delimiter="\t")}


def file_lines(run: Path, pgs: str) -> int:
    """The lines of the score's file as the PGS Catalog gives it, the places it could not put on a chromosome too."""
    with gzip.open(run / "catalog" / f"{pgs}_hmPOS_GRCh37.txt.gz", "rt") as fh:
        return sum(1 for x in fh if not x.startswith("#")) - 1


def sums(run: Path, wanted: list[str]) -> tuple[list[str], dict[str, np.ndarray], dict[str, dict]]:
    """Each score summed for every filled person over one set of places, with what became of each place."""
    files = {p: score_file(run / "scores" / f"{p}.txt.gz") for p in wanted}
    total: dict[str, np.ndarray] = {}
    fate: dict[str, Counter] = {p: Counter() for p in wanted}
    users: list[str] | None = None
    for c in range(1, 23):
        with np.load(run / "filled" / f"chr{c}.npz", allow_pickle=False) as z:
            names, pos, ref, alt, dose, dr2 = z["users"].tolist(), z["pos"], z["ref"], z["alt"], z["dose"], z["dr2"]
        if users is None:
            users = names
            total = {p: np.zeros(len(names)) for p in wanted}
        elif users != names:
            sys.exit(f"chromosome {c}: the people are in another order")
        well = (dr2 >= DR2).all(0)
        where = {int(x): j for j, x in enumerate(pos.tolist())}
        for p in wanted:
            for (chrom, at), (effect, other, weight) in files[p].items():
                if chrom != str(c):
                    continue
                j = where.get(at)
                if j is None:
                    fate[p]["not in the filled data"] += 1
                elif {effect, other} != {str(ref[j]).upper(), str(alt[j]).upper()}:
                    fate[p]["its two alleles are not the data's"] += 1
                elif not well[j]:
                    fate[p]["filled too uncertainly in some group of files"] += 1
                else:
                    fate[p]["counted"] += 1
                    copies = dose[:, j] if effect == str(alt[j]).upper() else 2.0 - dose[:, j]
                    total[p] += weight * copies
    report = {}
    for p in wanted:
        lines = file_lines(run, p)
        fate[p]["on no chromosome from 1 to 22"] = lines - len(files[p])
        report[p] = {"lines": lines, "share": fate[p]["counted"] / lines, "places": dict(sorted(fate[p].items()))}
    return users or [], total, report


# --------------------------------------------------------------------------------------------------------------
# the read

def ranks(x: np.ndarray) -> np.ndarray:
    order = np.argsort(x, kind="stable")
    r = np.empty(len(x))
    r[order] = np.arange(len(x), dtype=float)
    for v in np.unique(x):  # ties take their mean rank
        same = x == v
        if same.sum() > 1:
            r[same] = r[same].mean()
    return r


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    ra, rb = ranks(a), ranks(b)
    if ra.std() == 0 or rb.std() == 0:
        return float("nan")
    return float(np.corrcoef(ra, rb)[0, 1])


def left_over(y: np.ndarray, columns: list[np.ndarray]) -> np.ndarray:
    """What an ordinary regression on the columns leaves of y. A missing value takes the mean and a marker of its own."""
    X = [np.ones(len(y))]
    for col in columns:
        missing = np.isnan(col)
        if missing.all():
            continue
        X.append(np.where(missing, np.nanmean(col), col))
        if missing.any():
            X.append(missing.astype(float))
    A = np.column_stack(X)
    return y - A @ np.linalg.lstsq(A, y, rcond=None)[0]


def family_interval(a: np.ndarray, b: np.ndarray, family: np.ndarray, rng) -> tuple[float, float, int]:
    fams = np.unique(family)
    rows = {f: np.flatnonzero(family == f) for f in fams.tolist()}
    got, again = [], 0
    while len(got) < DRAWS:
        pick = np.concatenate([rows[f] for f in rng.choice(fams, len(fams)).tolist()])
        r = spearman(a[pick], b[pick])
        if np.isnan(r):
            again += 1
            continue
        got.append(r)
    lo, hi = np.percentile(got, [2.5, 97.5])
    return float(lo), float(hi), again


def verdict(lo: float, hi: float) -> str:
    return "points the right way" if lo > 0 else "points the wrong way" if hi < 0 else "we could not tell"


def read(run: Path, colour: Path, repo: Path, phenotypes: Path) -> dict:
    who = people(run, colour, phenotypes)
    users, total, report = sums(run, [*SCORES, CONTROL])
    row = {u: i for i, u in enumerate(users)}
    with np.load(colour / "ancestry" / "components.npz", allow_pickle=False) as z:
        comp = dict(zip(z["users"].tolist(), z["T"], strict=True))
    floors = {r["pgs_id"]: float(r["match_rate_floor"])
              for r in csv.DictReader((repo / "modules/cognitive_intelligence/spec/pgs.csv").open(encoding="utf-8"))}
    floors[CONTROL] = min(floors[p] for p in SCORES)
    everyone = [p for p in who["people"] if p["user"] in row and p["user"] in comp]
    who["counts"]["European, with filled data and components"] = len(everyone)
    T = np.array([comp[p["user"]] for p in everyone])
    sex = np.array([np.nan if p["sex"] is None else p["sex"] for p in everyone])
    year = np.array([np.nan if p["year"] is None else float(p["year"]) for p in everyone])
    family = np.array([p["family"] for p in everyone])
    adjust = [*T.T, sex, year]
    adjusted = {p: left_over(total[p][[row[x["user"]] for x in everyone]], adjust) for p in (*SCORES, CONTROL)}
    rng = np.random.default_rng(SEED)

    def reading(pgs: str, target: str) -> dict:
        have = np.array([target in p for p in everyone])
        y = np.array([p.get(target, np.nan) for p in everyone])[have]
        out = {"score": pgs, "target": target, "people": int(have.sum()), "families": int(len(set(family[have])))}
        if report[pgs]["share"] < floors[pgs]:
            return out | {"verdict": "unknown", "why": f"{report[pgs]['share']:.3f} of its places counted, under "
                                                          f"its floor of {floors[pgs]}"}
        if have.sum() < LEAST[target]:
            return out | {"verdict": "too few to read", "why": f"under {LEAST[target]} people"}
        if target == "height":  # men are taller and a score cannot know that
            y = left_over(y, [sex[have]])
        s = adjusted[pgs][have]
        lo, hi, again = family_interval(s, y, family[have], rng)
        return out | {"correlation": spearman(s, y), "interval": [lo, hi], "draws_drawn_again": again,
                      "verdict": verdict(lo, hi)}

    control = reading(CONTROL, "height")
    readings = [reading(p, t) for t in ("schooling", "iq") for p in SCORES]
    seen = control["verdict"] == "points the right way"
    scores = {}
    for p in SCORES:
        first = next(r for r in readings if r["score"] == p and r["target"] == "schooling")
        scores[p] = first["verdict"] if seen or first["verdict"] in ("unknown", "too few to read") else \
            "unknown: the height check did not point the right way, so the method was not shown to see a score that works"
    return {"counts": who["counts"], "places": report, "control": control, "readings": readings, "verdicts": scores,
            "classes": dict(sorted(Counter(p["schooling"] for p in everyone if "schooling" in p).items()))}


def markdown(res: dict) -> str:
    out = ["# The intelligence scores on people who published their genome", ""]
    for p, v in res["verdicts"].items():
        out.append(f"- **{p}: {v}** (schooling decides the verdict).")
    c = res["control"]
    out += ["", f"**The height check** ({c['score']}, {c['people']} people): {c['verdict']}"
            + (f", correlation {c['correlation']:+.3f}, interval {c['interval'][0]:+.3f} to {c['interval'][1]:+.3f}."
               if "correlation" in c else f" ({c.get('why', '')})."), "",
            "| Score | Target | People | Families | Correlation (above zero is the right way) | Interval | Reading |",
            "|---|---|---|---|---|---|---|"]
    for r in res["readings"]:
        if "correlation" in r:
            out.append(f"| {r['score']} | {r['target']} | {r['people']} | {r['families']} | {r['correlation']:+.3f} | "
                       f"{r['interval'][0]:+.3f} to {r['interval'][1]:+.3f} | {r['verdict']} |")
        else:
            out.append(f"| {r['score']} | {r['target']} | {r['people']} | {r['families']} | | | {r['verdict']}: {r['why']} |")
    out += ["", "| Score | Lines of its file | Share counted | What became of the others |", "|---|---|---|---|"]
    for p, r in res["places"].items():
        others = "; ".join(f"{n} {k}" for k, n in r["places"].items() if k != "counted" and n)
        out.append(f"| {p} | {r['lines']} | {r['share']:.3f} | {others} |")
    out += ["", f"Schooling classes read: {res['classes']}.", "", "| Step | People or answers |", "|---|---|"]
    out += [f"| {k} | {n} |" for k, n in res["counts"].items()]
    return "\n".join(out) + "\n"


def main() -> None:
    run, colour, repo, phenotypes = (Path(x) for x in sys.argv[1:5])
    step = sys.argv[5]
    if step == "people":
        who = people(run, colour, phenotypes)
        have = Counter(t for p in who["people"] for t in ("schooling", "iq", "height") if t in p)
        print(json.dumps({"counts": who["counts"], "european with": dict(have)}, indent=1))
    elif step == "coverage":
        _, _, report = sums(run, [*SCORES, CONTROL])
        print(json.dumps(report, indent=1))
    elif step == "read":
        started = run / "read.started"
        if started.exists():
            sys.exit(f"{started} exists: the read was made, and it is made once")
        started.write_text(date.today().isoformat() + "\n")
        res = read(run, colour, repo, phenotypes)
        (run / "result.json").write_text(json.dumps(res, indent=1) + "\n")
        (run / "result.md").write_text(markdown(res))
        print(markdown(res))
    else:
        sys.exit(f"no such step: {step}")


if __name__ == "__main__":
    main()
