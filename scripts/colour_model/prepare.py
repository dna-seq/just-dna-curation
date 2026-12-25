"""Step 2 of RM38: everyone's calls on the reference panel's places, who is related to whom, and the files Beagle reads.

    python scripts/colour_model/prepare.py RUN_FOLDER

Reads RUN/people (step 1) and RUN/sites/chr<N>.tsv (pos, id, ref, alt, copies among all, copies among Europeans).
Writes RUN/calls.npz (people x places, copies of alt, -1 unread), RUN/kinship.npz (every pair above 0.03),
RUN/groups.csv (account, group) and RUN/vcf/g<K>.chr<N>.vcf.gz. No class of anyone is read here. Prints counts only."""

import csv
import gzip
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import numpy as np

EUR_COPIES = 2 * 503
RUN = Path(sys.argv[1])


def sites():
    """Single-letter places with an rs number of their own, sorted by rs number."""
    code = {c: i for i, c in enumerate("ACGT")}
    out = []
    for c in range(1, 23):
        with (RUN / "sites" / f"chr{c}.tsv").open() as fh:
            for line in fh:
                pos, rs, ref, alt, _, eur = line.rstrip("\n").split("\t")
                if ref in code and alt in code and rs.startswith("rs") and rs[2:].isdigit():
                    out.append((int(rs[2:]), c, int(pos), code[ref], code[alt], int(eur)))
    a = np.array(out, dtype=np.int64)
    a = a[np.argsort(a[:, 0], kind="stable")]
    once = np.ones(len(a), bool)
    same = a[1:, 0] == a[:-1, 0]
    once[1:] &= ~same
    once[:-1] &= ~same
    return a[once]


def on_panel(args):
    path, rs, ref, alt = args
    with np.load(path) as z:
        mine, gt = z["rs"], z["gt"].astype(np.int64)
    at = np.searchsorted(rs, mine)
    at[at == len(rs)] = 0
    hit = rs[at] == mine
    at, gt = at[hit], gt[hit]
    a, b, r, v = gt // 4, gt % 4, ref[at], alt[at]
    fits = ((a == r) | (a == v)) & ((b == r) | (b == v))
    ca, cb = 3 - a, 3 - b
    turned = ~fits & ((ca == r) | (ca == v)) & ((cb == r) | (cb == v))
    copies = np.where(fits, (a == v).astype(int) + (b == v), np.where(turned, (ca == v).astype(int) + (cb == v), -1))
    return at.astype(np.int32), copies.astype(np.int8), int(turned.sum()), int((~fits & ~turned).sum())


def kinship(g):
    """KING-robust for every pair, over the places both have."""
    n = len(g)
    het, hom0, hom2, seen = np.zeros((n, n)), np.zeros((n, n)), np.zeros((n, n)), np.zeros((n, n))
    for s in range(0, g.shape[1], 5000):
        x = g[:, s:s + 5000]
        h, a, b, k = ((x == 1).astype(np.float32), (x == 0).astype(np.float32), (x == 2).astype(np.float32),
                      (x >= 0).astype(np.float32))
        het += h @ h.T
        hom0 += a @ b.T
        hom2 += h @ k.T  # my heterozygous places among those the other has too
        seen += k @ k.T
    opposite = hom0 + hom0.T
    least = np.minimum(hom2, hom2.T)
    with np.errstate(divide="ignore", invalid="ignore"):
        phi = (het - 2 * opposite) / (2 * least) + 0.5 - 0.25 * (hom2 + hom2.T) / least
    return phi, seen


def chips(present, least=0.9):
    """People whose files hold the same places: each joins the first leader whose places it nearly all has."""
    order = np.argsort(-present.sum(1), kind="stable")
    group = np.full(len(present), -1)
    size = present.sum(1).astype(float)
    overlap = present.astype(np.float32) @ present.T.astype(np.float32)
    union = size[:, None] + size[None] - overlap
    jac = overlap / np.maximum(union, 1)
    left = set(range(len(present)))
    k = 0
    while left:  # the person most like the others leads next
        idx = np.array(sorted(left))
        close = (jac[np.ix_(idx, idx)] >= least).sum(1)
        lead = idx[close.argmax()]
        members = idx[jac[lead, idx] >= least]
        if len(members) < 10:
            break
        group[members] = k
        left -= set(members.tolist())
        k += 1
    leaders = [np.flatnonzero(present[group == i].mean(0) >= 0.9) for i in range(k)]
    for p in sorted(left, key=lambda i: order.tolist().index(i)):  # the rest: the group whose places they hold most of
        group[p] = int(np.argmax([present[p, m].mean() * np.sqrt(len(m)) for m in leaders]))
    return group


def write_vcf(args):
    path, chrom, pos, rs, ref, alt, names, g = args
    text = {-1: "./.", 0: "0/0", 1: "0/1", 2: "1/1"}
    lut = np.array([text[0], text[1], text[2], text[-1]])
    with gzip.open(path, "wt", compresslevel=1) as fh:
        fh.write("##fileformat=VCFv4.2\n##FORMAT=<ID=GT,Number=1,Type=String,Description=\"Genotype\">\n")
        fh.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\t" + "\t".join(names) + "\n")
        for j in range(len(pos)):
            fh.write(f"{chrom}\t{pos[j]}\trs{rs[j]}\t{'ACGT'[ref[j]]}\t{'ACGT'[alt[j]]}\t.\t.\t.\tGT\t"
                     + "\t".join(lut[g[:, j]]) + "\n")
    return len(pos)


def main():
    s = sites()
    print(f"{len(s)} single-letter places of the panel with an rs number of their own", flush=True)
    rs, chrom, pos, ref, alt, eur = s.T
    users = sorted((r["user"] for f in RUN.glob("people/people-*.csv") for r in csv.DictReader(f.open())), key=int)
    jobs = [(RUN / "people" / "calls" / f"{u}.npz", rs, ref, alt) for u in users]
    with ThreadPoolExecutor(16) as pool:
        read = list(pool.map(on_panel, jobs))
    count = np.zeros(len(s), np.int32)
    for at, c, *_ in read:
        count[at[c >= 0]] += 1
    keep = np.flatnonzero(count >= 0.05 * len(users))
    keep = keep[np.lexsort((pos[keep], chrom[keep]))]
    where = np.full(len(s), -1)
    where[keep] = np.arange(len(keep))
    G = np.full((len(users), len(keep)), -1, np.int8)
    for i, (at, c, *_) in enumerate(read):
        j = where[at]
        G[i, j[j >= 0]] = c[j >= 0]
    print(f"{len(users)} people; {len(keep)} places at least one in twenty of them have")
    print("letters turned to the other strand, per person 50/95/100 %:",
          np.percentile([r[2] for r in read], [50, 95, 100]).astype(int).tolist(),
          "; letters that fit neither strand:", np.percentile([r[3] for r in read], [50, 95, 100]).astype(int).tolist())
    few = (G >= 0).sum(1) < 100_000
    print(f"{int(few.sum())} people have under 100,000 of them and are left out")
    G, users = G[~few], [u for u, f in zip(users, few, strict=True) if not f]
    rs, chrom, pos, ref, alt, eur = (x[keep] for x in (rs, chrom, pos, ref, alt, eur))
    freq = eur / EUR_COPIES

    # kinship over common places most files share, one per 50,000 letters
    shared = (G >= 0).mean(0)
    ok = np.flatnonzero((shared > 0.6) & (freq > 0.1) & (freq < 0.9))
    thin, last = [], (0, 0)
    for j in ok:
        if chrom[j] != last[0] or pos[j] - last[1] >= 50_000:
            thin.append(j)
            last = (chrom[j], pos[j])
    phi, seen = kinship(G[:, thin])
    i, j = np.triu_indices(len(users), 1)
    print(f"kinship over {len(thin)} places, the fewest a pair shares {int(seen[i, j].min())}")
    v = phi[i, j]
    for name, lo, hi in (("one person or twins", 0.354, 9), ("first degree", 0.177, 0.354), ("second", 0.0884, 0.177),
                         ("third", 0.0442, 0.0884)):
        print(f"  {name}: {int(((v > lo) & (v <= hi)).sum())} pairs")
    m = v > 0.03
    np.savez(RUN / "kinship.npz", users=np.array(users), i=i[m], j=j[m], phi=v[m],
             fewest_shared=int(seen[i, j].min()))

    present = G[:, ::50] >= 0
    group = chips(present)
    with (RUN / "groups.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["user", "group"])
        w.writerows(zip(users, group.tolist(), strict=True))
    (RUN / "vcf").mkdir(exist_ok=True)
    out = []
    for k in range(group.max() + 1):
        rows = np.flatnonzero(group == k)
        g = G[rows]
        called = (g >= 0).mean(0)
        f = np.where(g >= 0, g, 0).sum(0) / np.maximum(2 * (g >= 0).sum(0), 1)
        # a place whose letters disagree with the panel (a mirrored pair, or a chip's fault) is left to be filled in
        wide = 0.15 + 3 * np.sqrt(0.25 / (2 * len(rows)))
        off = np.abs(f - freq) > wide
        use = (called >= 0.9) & ~off
        print(f"group {k}: {len(rows)} people, {int(use.sum())} places, {int(((called >= 0.9) & off).sum())} left out "
              "for a frequency unlike the Europeans'", flush=True)
        for c in range(1, 23):
            here = np.flatnonzero(use & (chrom == c))
            same = np.r_[False, pos[here][1:] == pos[here][:-1]]
            here = here[~same]
            out.append((RUN / "vcf" / f"g{k}.chr{c}.vcf.gz", c, pos[here], rs[here], ref[here], alt[here],
                        [f"u{users[r]}" for r in rows], g[:, here]))
    with ProcessPoolExecutor(8) as pool:
        list(pool.map(write_vcf, out))
    np.savez(RUN / "calls.npz", users=np.array(users), rs=rs, chrom=chrom, pos=pos, ref=ref, alt=alt, freq=freq, G=G)
    print("done")


if __name__ == "__main__":
    main()
