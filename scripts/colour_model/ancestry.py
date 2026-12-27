"""Step 4b of RM38: each person's nearest 1000 Genomes group, on principal components. No class of anyone is read.

    python scripts/colour_model/ancestry.py RUN_FOLDER places      RUN/ancestry/places-chr<N>.txt, the places to read
    (ancestry.sbatch then reads the panel's own people at those places into RUN/ancestry/panel-chr<N>.tsv)
    python scripts/colour_model/ancestry.py RUN_FOLDER assign      RUN/ancestry.csv: user, group, places used
    python scripts/colour_model/ancestry.py RUN_FOLDER components  RUN/ancestry/components.npz: users, T (people x ten);
                                                                   the same placing as assign, and ancestry.csv untouched

Follows docs/COLOUR_VALIDATION.md: the five continental groups of the panel, the first ten components of the panel's
own people, a person placed on them by least squares over the places their file holds, and given the group whose
centre is nearest. Prints counts only."""

import csv
import sys
from collections import Counter
from pathlib import Path

import numpy as np

RUN = Path(sys.argv[1])
COMPONENTS, LEAST = 10, 5000


def places():
    with np.load(RUN / "calls.npz") as z:
        G, chrom, pos, freq = z["G"], z["chrom"], z["pos"], z["freq"]
    shared = (G >= 0).mean(0)
    ok = np.flatnonzero((shared > 0.6) & (freq > 0.05) & (freq < 0.95))
    (RUN / "ancestry").mkdir(exist_ok=True)
    total, last, out = 0, (0, 0), {c: [] for c in range(1, 23)}
    for j in ok:
        if chrom[j] != last[0] or pos[j] - last[1] >= 50_000:
            out[int(chrom[j])].append(int(pos[j]))
            last = (chrom[j], pos[j])
    for c, p in out.items():
        (RUN / "ancestry" / f"places-chr{c}.txt").write_text("".join(f"{x}\n" for x in p))
        total += len(p)
    print(f"{total} places most files share, one per 50,000 letters")


def assign(components=False):
    with np.load(RUN / "calls.npz") as z:
        users, G, chrom, pos, ref, alt = z["users"], z["G"], z["chrom"], z["pos"], z["ref"], z["alt"]
    at = {(int(c), int(p)): j for j, (c, p) in enumerate(zip(chrom, pos, strict=True))}
    with (RUN / "samples.panel").open() as fh:
        group_of = {r["sample"]: r["super_pop"] for r in csv.DictReader(fh, delimiter="\t")}
    cols, rows, names = [], [], None
    for c in range(1, 23):
        with (RUN / "ancestry" / f"panel-chr{c}.tsv").open() as fh:
            head = fh.readline().rstrip("\n").split("\t")
            if names is None:
                names = head[3:]
            elif names != head[3:]:
                sys.exit(f"chromosome {c}: the panel's people are in another order")
            for line in fh:
                p, r, a, *g = line.rstrip("\n").split("\t")
                j = at.get((c, int(p)))
                if j is None or "ACGT"[ref[j]] != r or "ACGT"[alt[j]] != a:
                    continue
                cols.append(j)
                rows.append(np.array(g, dtype=np.float32))
    P = np.array(rows).T  # panel people x places
    cols = np.array(cols)
    mean, sd = P.mean(0), P.std(0)
    keep = sd > 0
    P, cols, mean, sd = P[:, keep], cols[keep], mean[keep], sd[keep]
    Z = (P - mean) / sd
    w, U = np.linalg.eigh(Z @ Z.T)
    top = np.argsort(w)[::-1][:COMPONENTS]
    V = (Z.T @ U[:, top]) / np.sqrt(w[top])  # places x components, orthonormal
    T = Z @ V
    groups = sorted(set(group_of.values()))
    centre = np.array([T[[group_of[n] == g for n in names]].mean(0) for g in groups])
    back = np.array([groups[k] for k in ((T[:, None] - centre[None]) ** 2).sum(2).argmin(1)])
    right = np.mean(back == np.array([group_of[n] for n in names]))
    print(f"{len(cols)} places, {len(names)} people of the panel; {right:.3f} of them fall nearest their own group's centre")
    out, few, placed = [], 0, {}
    for i, u in enumerate(users.tolist()):
        g = G[i, cols]
        have = g >= 0
        if have.sum() < LEAST:
            out.append((u, "", int(have.sum())))
            few += 1
            continue
        t = np.linalg.lstsq(V[have], (g[have] - mean[have]) / sd[have], rcond=None)[0]
        out.append((u, groups[int(((centre - t) ** 2).sum(1).argmin())], int(have.sum())))
        placed[u] = t
    if components:
        names = sorted(placed, key=int)
        np.savez_compressed(RUN / "ancestry" / "components.npz", users=np.array(names),
                            T=np.array([placed[u] for u in names], dtype=np.float64))
        print(f"{len(names)} people's ten components written; {few} hold under {LEAST} of the places and have none")
        return
    with (RUN / "ancestry.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["user", "group", "places"])
        w.writerows(out)
    print(f"{len(out)} people placed: {dict(sorted(Counter(o[1] or 'unplaced' for o in out).items()))}; "
          f"{few} hold under {LEAST} of the places and are unplaced")


if __name__ == "__main__":
    {"places": places, "assign": assign, "components": lambda: assign(components=True)}[sys.argv[2]]()
