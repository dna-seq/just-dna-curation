"""Step 3 of RM38: places a file does not hold, filled in from the reference panel, one chromosome at a time.

    python scripts/colour_model/fill.py RUN_FOLDER REPO CHROMOSOME JAVA

Runs Beagle over each group of files that hold the same places (step 2) and keeps the places a model may use: every one
within 250,000 letters of a known place, and every place of the published hair scores. No class of anyone is read.
Writes RUN/filled/chr<N>.npz: users, pos, rs, ref, alt, known, dose (people x places, copies of alt) and dr2 (groups x places)."""

import csv
import gzip
import os
import subprocess
import sys
import zipfile
from pathlib import Path

import numpy as np

AROUND = 250_000
SECTIONS = ("Eye colour", "Hair colour", "Red hair")


def known_places(repo):
    """rs numbers of the published model's variants and of the three sections' leads."""
    out = set()
    with (repo / "modules/skin_looks/spec/variants.csv").open(encoding="utf-8") as fh:
        out |= {r["rsid"] for r in csv.DictReader(fh) if r["category"] in SECTIONS and r["rsid"]}
    with (Path(__file__).parent / "published_model.csv").open() as fh:
        out |= {r["rsid"] for r in csv.DictReader(fh) if r["rsid"]}
    return out


def score_places(run, chrom):
    out = set()
    for path in sorted((run / "scores").glob("PGS*.txt.gz")):
        with gzip.open(path, "rt") as fh:
            rows = csv.DictReader((x for x in fh if not x.startswith("#")), delimiter="\t")
            out |= {int(r["chr_position"]) for r in rows if r["chr_name"] == chrom and r["chr_position"]}
    return out


def main():
    run, repo, c, java = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
    threads = len(os.sched_getaffinity(0))
    known = known_places(repo)
    centres = []
    with (run / "sites" / f"chr{c}.tsv").open() as fh:
        for line in fh:
            pos, rs, *_ = line.split("\t", 2)
            if not known.isdisjoint(rs.split(";")):
                centres.append(int(pos))
    centres, scored = np.array(sorted(centres)), score_places(run, c)

    def wanted(pos):
        if pos in scored:
            return True
        if not len(centres):
            return False
        k = np.searchsorted(centres, pos)
        return min(abs(int(centres[i]) - pos) for i in (max(k - 1, 0), min(k, len(centres) - 1))) <= AROUND

    work = run / "filled" / f"work{c}"
    work.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(run / "map.zip") as z:
        gmap = z.extract(f"plink.chr{c}.GRCh37.map", work)
    users, blocks, dr2s, head = [], [], [], None
    for vcf in sorted((run / "vcf").glob(f"g*.chr{c}.vcf.gz"), key=lambda p: int(p.name[1:].split(".")[0])):
        out = work / vcf.name.split(".")[0]
        done = subprocess.run([java, "-Xmx20g", "-jar", run / "beagle.jar", f"gt={vcf}",
                               f"ref={run}/panel/chr{c}.bref3", f"map={gmap}", f"out={out}", f"nthreads={threads}",
                               "seed=38"], capture_output=True, text=True)
        if done.returncode:
            sys.exit(f"chr{c} {vcf.name}: Beagle exited {done.returncode}: {done.stderr[-800:]}{done.stdout[-800:]}")
        places, dose, dr2 = [], [], []
        with gzip.open(f"{out}.vcf.gz", "rt") as fh:
            for line in fh:
                if line.startswith("#"):
                    if line.startswith("#CHROM"):
                        names = [n[1:] for n in line.rstrip("\n").split("\t")[9:]]
                    continue
                _, pos, rs, ref, alt, _, _, info, form, rest = line.split("\t", 9)
                if "," in alt or not wanted(int(pos)):
                    continue
                keys = form.split(":")
                cells = rest.rstrip("\n").split("\t")
                if "DS" in keys:
                    k = keys.index("DS")
                    dose.append(np.array([x.split(":")[k] for x in cells], dtype=np.float32))
                else:
                    dose.append(np.array([(x[0] == "1") + (x[2] == "1") for x in cells], dtype=np.float32))
                got = dict(kv.split("=") for kv in info.split(";") if "=" in kv)
                dr2.append(float(got.get("DR2", 1.0)))
                places.append((int(pos), rs, ref, alt))
        if head is None:
            head = places
        elif head != places:
            sys.exit(f"chr{c} {vcf.name}: the groups came back with different places")
        users += names
        blocks.append(np.array(dose, dtype=np.float32).reshape(len(places), len(names)).T)
        dr2s.append(dr2)
        os.remove(f"{out}.vcf.gz")
        print(f"chr{c} {vcf.name}: {len(names)} people, {len(places)} places kept", flush=True)
    pos, rs, ref, alt = (np.array(x) for x in zip(*head, strict=True)) if head else (np.array([]),) * 4
    np.savez_compressed(run / "filled" / f"chr{c}.npz", users=np.array(users), pos=pos, rs=rs, ref=ref, alt=alt,
                        known=np.array([not known.isdisjoint(r.split(";")) for r in rs.tolist()], dtype=bool),
                        dose=np.vstack(blocks), dr2=np.array(dr2s, dtype=np.float32))
    print(f"chr{c} done")


if __name__ == "__main__":
    main()
