"""The chosen eye and hair models written as model terms, the table just-dna-format reads (RM34, step 1 of RM38's rest).

    python scripts/colour_model/terms.py RUN_FOLDER OUT.csv

Reads the models `fit.py choose` kept, which were fitted on the training people only, and the names and letters of
the table's places. No person is read: the held-out people stay read once, and the frequencies written are the
training means the fitted model itself carries.

A kept model is a mean fill, a standardisation and a softmax regression with a line per class. The table wants one
line per place per class against a reference class, per copy of a named letter, so each line here is the fitted
line of its class minus the first class's, taken back out of the standardisation. Before anything is written the
rewritten lines are run against the fitted model on drawn genotypes, missing ones among them, and a difference
stops the run: a table that does not give the model's own probabilities is not written."""

import csv
import pickle
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import model as M  # noqa: E402

RUN, OUT = Path(sys.argv[1]), Path(sys.argv[2])
COLUMNS = ["model", "phenotype", "rsid", "chrom", "start", "ref", "alts", "gene", "effect_allele", "covariate",
           "coefficient", "effect_allele_frequency"]


def genes():
    with (M.HERE / "published_model.csv").open() as fh:
        return {r["rsid"]: r["gene"] for r in csv.DictReader(fh) if r["rsid"]}


def terms(trait, z):
    with (RUN / "fits" / f"{trait}-chosen.pkl").open("rb") as fh:
        kept = pickle.load(fh)
    if kept["design"] != M.digest(RUN / "design.npz"):
        raise SystemExit(f"{trait}: the kept model was fitted on another table than the one in {RUN}")
    if kept["chosen"] != 1:
        raise SystemExit(f"{trait}: candidate {kept['chosen']} was chosen; only candidate 1 is a line per place")
    fitted, names = kept["models"][1]["model"], kept["models"][1]["names"]
    fill, scale, clf = fitted[0], fitted[1], fitted[2]
    classes = M.CLASSES[trait]
    if list(clf.classes_) != list(range(len(classes))):
        raise SystemExit(f"{trait}: the fitted model holds classes {clf.classes_}, not all of {classes}")
    col = {str(n): j for j, n in enumerate(z["rs"].tolist())}
    slope = clf.coef_ / scale.scale_                      # class x place, per copy of the table's second letter
    const = clf.intercept_ - (slope * scale.mean_).sum(1)
    slope, const = slope - slope[0], const - const[0]     # against the first class
    wanted = {}                                           # the published model's letter at each place, where it names one
    for k in M.published(trait).values():
        wanted.update({rs: a for rs, (a, _) in k[1].items()})
    lines, places = [], []
    for i, name in enumerate(names):
        j = col[name]
        ref, alt = str(z["ref"][j]), str(z["alt"][j])
        rs = next((r for r in name.split(";") if r in wanted), None)
        if rs is None:
            raise SystemExit(f"{trait}: {name} is an input and not a place of the published model")
        counted = next((b for a in (wanted[rs], wanted[rs].translate(M.FLIP)) for b in (alt, ref) if a == b), None)
        if counted is None:
            raise SystemExit(f"{trait}: {rs}: the published letter {wanted[rs]} is neither {ref} nor {alt}")
        places.append((rs, int(z["chrom"][j]), int(z["pos"][j]), ref, alt, counted, fill.mean_[i] / 2))
    for k in range(1, len(classes)):
        b0 = const[k]
        own = []
        for i, (rs, chrom, pos, ref, alt, counted, f_alt) in enumerate(places):
            b, f = slope[k, i], f_alt
            if counted == ref:                            # copies of ref are two minus copies of alt
                b0, b, f = b0 + 2 * slope[k, i], -slope[k, i], 1 - f_alt
            # the table's positions are the older build's, as openSNP's files are: a place is named by its rs number alone
            own.append([f"refitted_{trait}", classes[k], rs, "", "", "", "", genes().get(rs, ""), counted, "",
                        repr(round(float(b), 7)), repr(round(float(f), 4))])
        lines.append([f"refitted_{trait}", classes[k], "", "", "", "", "", "", "", "constant", repr(round(float(b0), 7)), ""])
        lines += own
    check(trait, fitted, places, lines, len(classes))
    return lines, len(places), sorted(set(wanted) - {p[0] for p in places})


def check(trait, fitted, places, lines, n):
    """The written lines against the fitted model, on drawn genotypes with one place in ten missing."""
    rng = np.random.default_rng(38)
    X = rng.integers(0, 3, (2000, len(places))).astype(float)
    X[rng.random(X.shape) < 0.1] = np.nan
    want = fitted.predict_proba(X)
    filled = np.where(np.isnan(X), fitted[0].mean_, X)
    eta = np.zeros((len(X), n))
    at = {p[0]: i for i, p in enumerate(places)}
    alt_of = {p[0]: p[4] for p in places}
    for line in lines:
        r = dict(zip(COLUMNS, line, strict=True))
        k = M.CLASSES[trait].index(r["phenotype"])
        if r["covariate"] == "constant":
            eta[:, k] += float(r["coefficient"])
        else:
            x = filled[:, at[r["rsid"]]]
            eta[:, k] += float(r["coefficient"]) * (x if r["effect_allele"] == alt_of[r["rsid"]] else 2 - x)
    p = np.exp(eta - eta.max(1, keepdims=True))
    p /= p.sum(1, keepdims=True)
    worst = float(np.abs(p - want).max())
    if not worst < 1e-5:
        raise SystemExit(f"{trait}: the written lines differ from the fitted model by {worst}")
    print(f"{trait}: the written lines give the fitted model's probabilities on 2,000 drawn genotypes (largest difference {worst:.1e})")


if __name__ == "__main__":
    M.versions()
    z = np.load(RUN / "design.npz")
    out = []
    for trait in ("eye", "hair"):
        lines, n, left = terms(trait, z)
        out += lines
        print(f"{trait}: {n} places, {len(lines)} lines; places of the published model not among the inputs: {left or 'none'}")
    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(COLUMNS)
        w.writerows(out)
