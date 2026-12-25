"""Step 1 of RM38: every labelled person's genotype files, read once into one array file per person.

    PYTHONPATH=src python scripts/colour_model/read_people.py OPENSNP_FOLDER OUT_FOLDER [PART PARTS]

With PART and PARTS (0 4, 1 4, ...) it reads that share of the people, so that parts run side by side.
Writes OUT/people-<PART>.csv (account, eye class, hair class, files read) and OUT/calls/<account>.npz: `rs`, the rs numbers read,
sorted, and `gt`, the two letters of each as one number (4 * first + second, A C G T = 0 1 2 3, the lower letter first).
Prints counts only, never a person."""

import csv
import os
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from just_dna_curation.colour_labels import classify, classify_hair
from just_dna_curation.phenotypes import _lines, dump_files, merged, pair, parse

CODE = {a + b: 4 * i + j for i, a in enumerate("ACGT") for j, b in enumerate("ACGT")}


PAIR = {a + b: "".join(sorted(a + b)) for a in "ACGT" for b in "ACGT"}


class Every:
    def __contains__(self, _):
        return True


def read_all(path):
    """rsid -> two letters over the whole file; None where it cannot be read. A place given two ways is left out."""
    seen, twice = {}, set()
    try:
        for line in _lines(path):
            p = line.split("\t") if line.startswith("rs") else ()
            if len(p) in (4, 5):  # 23andMe and AncestryDNA lines, read straight; `parse` gives the same, slowly
                rs, g = p[0], PAIR.get((p[3] + p[4] if len(p) == 5 else p[3]).strip())
            elif hit := parse(line, Every()):
                rs, g = hit[0], pair(hit[1])
            else:
                continue
            if g and rs.startswith("rs") and seen.setdefault(rs, g) != g:
                twice.add(rs)
    except Exception as e:  # noqa: BLE001 a damaged upload: counted by kind, never silently skipped
        return type(e).__name__
    for rs in twice:
        del seen[rs]
    return seen


def one(job):
    user, paths, out = job
    read = [read_all(p) for p in paths]
    good = [r for r in read if isinstance(r, dict)]
    calls = good[0] if len(good) == 1 else merged(good)
    failed = [r for r in read if isinstance(r, str)]
    calls = {int(rs[2:]): CODE[g] for rs, g in calls.items() if rs[2:].isdigit()}
    rs = np.array(sorted(calls), dtype=np.int64)
    np.savez(out / f"{user}.npz", rs=rs, gt=np.array([calls[r] for r in rs.tolist()], dtype=np.uint8))
    return user, len(rs), failed


def main():
    folder, out = Path(sys.argv[1]), Path(sys.argv[2])
    part, parts = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 3 else (0, 1)
    answers, files = dump_files(folder)
    said = {"Eye color": defaultdict(set), "Hair Color": defaultdict(set)}
    with answers.open(encoding="utf-8", errors="replace", newline="") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            for col, rule in (("Eye color", classify), ("Hair Color", classify_hair)):
                if c := rule(r[col] or ""):
                    said[col][r["user_id"]].add(c)
    eye, hair = ({u: next(iter(c)) for u, c in said[k].items() if len(c) == 1} for k in ("Eye color", "Hair Color"))
    jobs, exome_only = [], 0
    (out / "calls").mkdir(parents=True, exist_ok=True)
    for u in sorted({*eye, *hair} & set(files), key=int)[part::parts]:
        paths = [p for p in files[u] if "exome-vcf" not in p.name]
        if paths:
            jobs.append((u, paths, out / "calls"))
        else:
            exome_only += 1
    with ProcessPoolExecutor(len(os.sched_getaffinity(0))) as pool:
        done = list(pool.map(one, jobs, chunksize=2))
    with (out / f"people-{part}.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["user", "eye", "hair", "places"])
        w.writerows([u, eye.get(u, ""), hair.get(u, ""), n] for u, n, _ in done)
    print(f"{len(jobs)} people with a class and a usable kind of file; {exome_only} with an exome file only")
    print("files that could not be read:", dict(Counter(f for _, _, fs in done for f in fs)) or "none")
    n = np.array([n for _, n, _ in done])
    print("places read per person, 0/5/25/50/75/100 %:", np.percentile(n, [0, 5, 25, 50, 75, 100]).astype(int).tolist())
    print("people under 100,000 places:", int((n < 100_000).sum()))


if __name__ == "__main__":
    main()
