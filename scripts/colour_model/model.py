"""What steps 5 and 6 of RM38 share: the inputs of each candidate, the published model, and the fits.

Everything follows docs/COLOUR_VALIDATION.md; a number here that is not there is a fault."""

import csv
import gzip
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).parent
CLASSES = {"eye": ["blue", "intermediate", "brown"], "hair": ["blond", "brown", "red", "black"]}
SECTIONS = {"eye": ("Eye colour",), "hair": ("Hair colour", "Red hair")}
CS = np.logspace(-3, 1, 10)
TREES = [(d, n) for d in (2, 3) for n in (50, 100, 200, 400)]
FLIP = str.maketrans("ACGT", "TGCA")


VERSIONS = {"numpy": "2.5.5", "sklearn": "1.10.0", "scipy": "1.18.1"}  # docs/COLOUR_VALIDATION.md fixes them


def versions():
    """The three libraries as installed; a fit or a read on any other version stops."""
    import scipy
    import sklearn
    have = {"numpy": np.__version__, "sklearn": sklearn.__version__, "scipy": scipy.__version__}
    if have != VERSIONS:
        raise SystemExit(f"the protocol fixes {VERSIONS}; installed are {have}")
    return have


def digest(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def copies_of(allele, ref, alt, x):
    """The copies of `allele`, given copies of alt; None where the place does not have that letter on either strand."""
    for a in (allele, allele.translate(FLIP)):
        if a == alt:
            return x
        if a == ref:
            return 2 - x
    return None


class Design:
    def __init__(self, run):
        z = np.load(run / "design.npz")
        self.run = run
        self.users, self.family, self.held = z["users"], z["family"], z["held"]
        self.said = {"eye": z["eye"], "hair": z["hair"]}
        self.X, self.read = z["X"], z["read"]
        self.rs, self.chrom, self.pos, self.ref, self.alt = z["rs"], z["chrom"], z["pos"], z["ref"], z["alt"]
        self.known, self.good = z["known"], z["filled_well"]
        self.col = {}
        for j, ids in enumerate(self.rs.tolist()):
            for i in ids.split(";"):
                self.col.setdefault(i, j)
        self.at = {(int(c), int(p)): j for j, (c, p) in enumerate(zip(self.chrom, self.pos, strict=True))}

    def rows(self, trait, held):
        return np.flatnonzero((self.said[trait] != "") & (self.held == held))

    def y(self, trait, rows):
        return np.array([CLASSES[trait].index(c) for c in self.said[trait][rows]])


def published(trait):
    """class -> (intercept, {rsid: (effect allele, coefficient)}); the first class is the reference."""
    out = {}
    with (HERE / "published_model.csv").open() as fh:
        for r in csv.DictReader(fh):
            if r["model"] == f"hirisplex_{trait}":
                k = out.setdefault(r["phenotype"], [0.0, {}])
                if r["covariate"] == "constant":
                    k[0] = float(r["coefficient"])
                else:
                    k[1][r["rsid"]] = (r["effect_allele"], float(r["coefficient"]))
    return out


def published_columns(d, trait):
    """rsid -> column, for the published model's places the table holds (an insertion is not among them)."""
    return {rs: d.col[rs] for k in published(trait).values() for rs in k[1] if rs in d.col}


def published_probabilities(d, trait, rows, means):
    """The published model on these rows. A place a person lacks takes `means` (training means, per column);
    a place the table does not hold at all counts as no copies of its rare version, and is listed by the caller."""
    model, X = published(trait), d.X[rows]
    eta = np.zeros((len(rows), len(CLASSES[trait])))
    for cls, (b0, terms) in model.items():
        k = CLASSES[trait].index(cls)
        eta[:, k] = b0
        for rs, (allele, beta) in terms.items():
            if rs not in d.col:
                continue
            j = d.col[rs]
            x = np.where(np.isnan(X[:, j]), means[j], X[:, j])
            c = copies_of(allele, d.ref[j], d.alt[j], x)
            if c is None:
                raise ValueError(f"{rs}: {allele} is neither {d.ref[j]} nor {d.alt[j]}")
            # a place no training person holds has no mean: a person lacking it counts as no copies, as for a place the
            # table does not hold, and the caller lists it
            eta[:, k] += beta * np.nan_to_num(c, nan=0.0)
    p = np.exp(eta - eta.max(1, keepdims=True))
    p = p / p.sum(1, keepdims=True)
    if not np.isfinite(p).all():
        raise ValueError(f"the published {trait} model gives a probability that is not a number")
    return p


def section_leads(repo, sections):
    """rsid -> (effect allele, effect) for the leads of these sections of skin_looks; an odds ratio as its log."""
    out = {}
    with (repo / "modules/skin_looks/spec/variants.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["category"] in sections and r["rsid"] and r["effect_size"]:
                size = float(r["effect_size"])
                out[r["rsid"]] = (r["effect_allele"], np.log(size) if r["effect_measure"] == "OR" else size)
    return out


def scores(d, repo, trait, means):
    """The published scores of this trait for everyone: (names, people x scores). A missing place takes its mean."""
    X = np.where(np.isnan(d.X), means, d.X)
    names, cols = [], []
    if trait == "eye":
        s, used = np.zeros(len(X)), 0
        for rs, (allele, beta) in sorted(section_leads(repo, SECTIONS["eye"]).items()):
            if rs in d.col and d.good[d.col[rs]]:
                j = d.col[rs]
                c = copies_of(allele, d.ref[j], d.alt[j], X[:, j])
                # at a mirror-letter place the strand of the lead's letter cannot be told from the letters: left out
                if c is not None and d.ref[j] != d.alt[j].translate(FLIP):
                    s += beta * c
                    used += 1
        return [f"eye leads weighted ({used} places)"], s[:, None]
    paths = sorted((d.run / "scores").glob("PGS*.txt.gz"))
    if len(paths) != 6:
        raise SystemExit(f"{d.run / 'scores'} holds {len(paths)} of the six hair colour scores the protocol names")
    for path in paths:
        s, used, total = np.zeros(len(X)), 0, 0
        with gzip.open(path, "rt") as fh:
            for r in csv.DictReader((x for x in fh if not x.startswith("#")), delimiter="\t"):
                total += 1
                # a line with no chromosome number or no position (the catalogue leaves some empty) is counted and unused
                placed = r["chr_name"].isdigit() and r["chr_position"].isdigit()
                j = d.at.get((int(r["chr_name"]), int(r["chr_position"]))) if placed else None
                if j is None or not d.good[j]:
                    continue
                c = copies_of(r["effect_allele"], d.ref[j], d.alt[j], X[:, j])
                if c is not None and {r["effect_allele"], r["other_allele"]} != {r["effect_allele"], r["effect_allele"].translate(FLIP)}:
                    s += float(r["effect_weight"]) * c
                    used += 1
        names.append(f"{path.name.split('.')[0]} ({used} of {total} places)")
        cols.append(s)
    return names, np.array(cols).T


def inputs(d, repo, trait, candidate, train):
    """(names, people x inputs, with NaN where a place is missing) for a candidate, 1 to 5. `train` rows give the means
    the scores use and the frequency filter of candidate 4; nobody else's values enter either."""
    means = np.nanmean(d.X[train], 0)
    own = sorted(set(published_columns(d, trait).values()))
    own = [j for j in own if d.good[j]]
    if candidate == 1:
        cols = own
    elif candidate in (2, 3, 5):
        leads = section_leads(repo, ("Eye colour", "Hair colour", "Red hair"))
        cols = sorted(set(own) | {d.col[rs] for rs in leads if rs in d.col and d.good[d.col[rs]]})
    else:
        f = means / 2
        cols = np.flatnonzero(d.good & (np.minimum(f, 1 - f) >= 0.01)).tolist()
    names, X = [str(d.rs[j]) for j in cols], d.X[:, cols]
    if candidate in (3, 5):
        more, S = scores(d, repo, trait, means)
        names, X = names + more, np.hstack([X, S])
    return names, X


class MeanFill:
    """Missing values take the fitting rows' mean."""

    def fit(self, X, y=None):
        self.mean_ = np.nan_to_num(np.nanmean(X, 0))
        return self

    def transform(self, X):
        return np.where(np.isnan(X), self.mean_, X)

    def fit_transform(self, X, y=None):
        return self.fit(X).transform(X)


def make(candidate, setting):
    """`setting` is the penalty's inverse, as the protocol gives it; scikit-learn 1.10 takes the penalty itself, `alpha`."""
    if candidate == 5:
        depth, rounds = setting
        return make_pipeline(MeanFill(), HistGradientBoostingClassifier(
            max_depth=depth, max_iter=rounds, learning_rate=0.05, early_stopping=False, random_state=38))
    if candidate == 4:
        clf = LogisticRegression(alpha=1 / setting, l1_ratio=0.5, solver="saga", max_iter=300, tol=1e-3,
                                 random_state=38)
    else:
        clf = LogisticRegression(alpha=1 / setting, max_iter=2000)
    return make_pipeline(MeanFill(), StandardScaler(), clf)



def proba(model, X, n):
    """Probabilities over all n classes, whatever classes the fitting rows held."""
    p = np.full((len(X), n), 1e-9)
    p[:, model[-1].classes_] = model.predict_proba(X)
    return p / p.sum(1, keepdims=True)


def tuned(candidate, X, y, groups, n):
    """The setting with the lowest log loss over three folds of these rows, families whole, and the model refitted."""
    grid = TREES if candidate == 5 else CS
    loss = np.zeros(len(grid))
    for tr, te in GroupKFold(3).split(X, y, groups):
        for k, setting in enumerate(grid):
            p = proba(make(candidate, setting).fit(X[tr], y[tr]), X[te], n)
            loss[k] += -np.mean(np.log(p[np.arange(len(te)), y[te]]))
    best = grid[int(loss.argmin())]
    return best, make(candidate, best).fit(X, y)
