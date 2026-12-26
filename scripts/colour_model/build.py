"""Step 4 of RM38: one person per person, families, the split, and the table of inputs.

    python scripts/colour_model/build.py RUN_FOLDER REPO

Follows docs/COLOUR_VALIDATION.md. Reads steps 1 to 3. Writes RUN/design.npz: users, eye, hair, family, held (bool),
X (people x places; a place neither read nor well filled in is NaN), read (bool, the person's own file holds it), and
the places' rs, chrom, pos, ref, alt, known; and RUN/heldout.txt, the held-out accounts, written once and refused if it
exists. Prints counts only, and of the classes only the training people's and the totals already in COLOUR_LABELS.md."""

import csv
import hashlib
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

SAME, FAMILY, SEED, DR2, BIG = 0.354, 0.0884, "rm38-2026-12-25:", 0.8, 50
RARE = ["red", "black", "blond", "brown", ""]  # a family's stratum is its first class in this order
RUN, REPO = Path(sys.argv[1]), Path(sys.argv[2])


def main():
    people = {r["user"]: r for f in sorted(RUN.glob("people/people-*.csv")) for r in csv.DictReader(f.open())}
    with np.load(RUN / "calls.npz") as z:
        users, G, prs, pchrom = z["users"].tolist(), z["G"], z["rs"], z["chrom"]
    with np.load(RUN / "kinship.npz") as z:
        ki, kj, phi = z["i"], z["j"], z["phi"]
    places = (G >= 0).sum(1)
    eye = {u: people[u]["eye"] for u in users}
    hair = {u: people[u]["hair"] for u in users}

    # one person per person
    twin = defaultdict(set)
    for a, b in zip(ki[phi > SAME].tolist(), kj[phi > SAME].tolist(), strict=True):
        twin[a].add(b)
        twin[b].add(a)
    gone, seen, clash = set(), set(), Counter()
    for a in sorted(twin):
        if a in seen:
            continue
        group, todo = set(), [a]
        while todo:
            x = todo.pop()
            if x not in group:
                group.add(x)
                todo += twin[x]
        seen |= group
        keep = max(sorted(group), key=lambda x: places[x])
        gone |= group - {keep}
        for name, said in (("eye", eye), ("hair", hair)):
            classes = {said[users[x]] for x in group} - {""}
            if len(classes) > 1:
                said[users[keep]] = ""
                clash[name] += 1
            elif classes:
                said[users[keep]] = classes.pop()
    print(f"{len(gone)} accounts are a second copy of someone; classes that disagreed between copies: {dict(clash) or 'none'}")
    alive = [i for i in range(len(users)) if i not in gone and (eye[users[i]] or hair[users[i]])]

    # families
    parent = list(range(len(users)))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in zip(ki[phi > FAMILY].tolist(), kj[phi > FAMILY].tolist(), strict=True):
        if a not in gone and b not in gone:
            parent[root(a)] = root(b)
    families = defaultdict(list)
    for i in alive:
        families[root(i)].append(i)
    print(f"{len(alive)} people in {len(families)} families; {sum(len(f) > 1 for f in families.values())} families of two or more")

    # the split
    strata = defaultdict(list)
    for members in families.values():
        first = min(int(users[i]) for i in members)
        key = hashlib.sha256(f"{SEED}{first}".encode()).hexdigest()
        stratum = min(RARE.index(hair[users[i]]) for i in members)
        strata[stratum].append((key, members))
    held = set()
    for stratum, fams in sorted(strata.items()):
        total, taken = sum(len(m) for _, m in fams), 0
        for _, members in sorted(fams, key=lambda t: t[0]):
            if taken >= total / 3:
                break
            held |= set(members)
            taken += len(members)
        print(f"  stratum {RARE[stratum] or 'no hair class'}: {total} people, {taken} held out")
    out = RUN / "heldout.txt"
    if out.exists():
        sys.exit(f"{out} exists: the split is made once")
    out.write_text("".join(f"{users[i]}\n" for i in sorted(held)))

    # the inputs
    cols, X, own = [], [], []
    row = {f"u{u}": k for k, u in enumerate(users)}
    with (RUN / "groups.csv").open() as fh:
        group = {r["user"]: int(r["group"]) for r in csv.DictReader(fh)}
    size = Counter(group.values())
    at = {int(r): k for k, r in enumerate(prs.tolist())}
    for c in range(1, 23):
        with np.load(RUN / "filled" / f"chr{c}.npz") as z:
            where = {str(n).removeprefix("u"): k for k, n in enumerate(z["users"].tolist())}  # step 3 writes bare numbers
            lost = [u for u in users if u not in where]
            if lost:
                sys.exit(f"chromosome {c}: {len(lost)} people of step 2 are not among the filled-in people")
            order = np.array([where[u] for u in users])
            dose, dr2 = z["dose"][order], z["dr2"]
            # each array read once: an .npz member is unpacked whole at every access
            z = {name: z[name] for name in ("rs", "pos", "ref", "alt", "known")}
            big = [g for g in range(len(dr2)) if size[g] >= BIG]
            good = (dr2[big] >= DR2).all(0)
            for j in range(dose.shape[1]):
                ids = [x for x in str(z["rs"][j]).split(";") if x.startswith("rs") and x[2:].isdigit()]
                k = next((at[int(x[2:])] for x in ids if int(x[2:]) in at), None)
                mine = G[:, k] >= 0 if k is not None and pchrom[k] == c else np.zeros(len(users), bool)
                x = np.where(mine, G[:, k] if k is not None else 0, dose[:, j] if good[j] else np.nan).astype(np.float32)
                if not good[j] and not z["known"][j]:
                    continue  # a neighbour nobody can use; a known place stays, for the count of what was missing
                cols.append((str(z["rs"][j]), c, int(z["pos"][j]), str(z["ref"][j]), str(z["alt"][j]), bool(z["known"][j]), bool(good[j])))
                X.append(x)
                own.append(mine)
    X, own = np.array(X).T[alive], np.array(own).T[alive]
    rs, chrom, pos, ref, alt, known, good = (np.array(x) for x in zip(*cols, strict=True))
    names = [users[i] for i in alive]
    is_held = np.array([i in held for i in alive])
    fam = np.array([root(i) for i in alive])
    np.savez_compressed(RUN / "design.npz", users=np.array(names), eye=np.array([eye[u] for u in names]),
                        hair=np.array([hair[u] for u in names]), family=fam, held=is_held, X=X, read=own, rs=rs,
                        chrom=chrom, pos=pos, ref=ref, alt=alt, known=known, filled_well=good)
    print(f"{X.shape[1]} places: {int(known.sum())} known, of which {int((known & ~good).sum())} are not filled in well")
    tr = ~is_held
    for name, said in (("eye", eye), ("hair", hair)):
        c = np.array([said[u] for u in names])
        print(f"  {name}: training {dict(Counter(c[tr & (c != '')].tolist()))}; held out {int((~tr & (c != '')).sum())} people")
    print("done")


if __name__ == "__main__":
    main()
