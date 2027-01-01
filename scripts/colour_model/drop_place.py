"""Does the eye model need rs1393350, which most short-read files cannot give? Training people only.

    python scripts/colour_model/drop_place.py RUN_FOLDER OUT.json
    python scripts/colour_model/drop_place.py RUN_FOLDER NEW_FOLDER write     the model of (a), for terms.py

The rule, written before the first run: the same 25 folds as `fit.py`. The current five places are compared with (a) the
four others and (b) the four and one stand-in, the place outside the badly read stretch that goes along best with
rs1393350 (r squared in the training people, no eye colour read). A model is as good where its log loss is above the
current one's by no more than one standard error, as the protocol counts it. No held-out person is read, so no figure
here may be called a held-out one."""

import json
import pickle
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import model as M  # noqa: E402

PLACE = "rs1393350"
SHIFT = 89277878 - 89011046  # rs1393350 on GRCh38 less GRCh37, the build of the table
STRETCH = (89239697 - SHIFT, 89420204 - SHIFT)  # where short reads place poorly, chromosome 11


def folds(y, groups):
    from sklearn.model_selection import StratifiedGroupKFold
    for repeat in range(5):
        yield from StratifiedGroupKFold(5, shuffle=True, random_state=38 + repeat).split(y, y, groups)


def stand_in(d, rows, j):
    near = np.flatnonzero((d.chrom == 11) & (np.abs(d.pos - d.pos[j]) < 1_000_000) & d.good
                          & ((d.pos < STRETCH[0]) | (d.pos > STRETCH[1])))
    a, best = d.X[rows, j], []
    for k in near:
        b = d.X[rows, k]
        both = ~np.isnan(a) & ~np.isnan(b)
        if both.sum() > 0.9 * len(rows) and b[both].std() > 0:
            best.append((float(np.corrcoef(a[both], b[both])[0, 1] ** 2), str(d.rs[k]), int(d.pos[k]), int(k)))
    return len(near), sorted(best, reverse=True)[:3]


def main():
    M.versions()
    d = M.Design(Path(sys.argv[1]))
    rows = d.rows("eye", held=False)
    y, groups, n = d.y("eye", rows), d.family[rows], 3
    five = [j for j in sorted(set(M.published_columns(d, "eye").values())) if d.good[j]]
    drop = d.col[PLACE]
    searched, near = stand_in(d, rows, drop)
    four = [j for j in five if j != drop]
    sets = {"five places (now)": five, "four, without rs1393350": four}
    if near:
        sets[f"four and {near[0][1]}"] = [*four, near[0][3]]
    out = {"people": len(rows), "read_themselves": {str(d.rs[j]): round(float(d.read[rows, j].mean()), 3) for j in five}
           if d.read.shape == d.X.shape else None, "stand_ins_searched": searched, "stand_ins": near, "models": {}}
    loss = {}
    for name, cols in sets.items():
        X = d.X[np.ix_(rows, cols)]
        got, p_all = [], np.zeros((len(rows), n))
        for tr, te in folds(y, groups):
            _, fitted = M.tuned(1, X[tr], y[tr], groups[tr], n)
            p = M.proba(fitted, X[te], n)
            got.append(float(-np.mean(np.log(p[np.arange(len(te)), y[te]]))))
            p_all[te] += p / 5
        loss[name] = np.array(got)
        said = p_all.argmax(1)
        out["models"][name] = {"log_loss": round(float(np.mean(got)), 4), "agrees": round(float((said == y).mean()), 4),
                               "agrees_by_colour": {c: round(float((said[y == k] == k).mean()), 3) for k, c in enumerate(M.CLASSES["eye"])}}
    base = loss["five places (now)"]
    for name, got in loss.items():
        diff = got - base
        se = float(diff.std(ddof=1) * np.sqrt(1 / 25 + 1 / 4))
        out["models"][name] |= {"above_now": round(float(diff.mean()), 4), "one_error": round(se, 4), "as_good": bool(diff.mean() <= se)}
    Path(sys.argv[2]).write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


def write():
    """NEW_FOLDER holds the same table and hair model, and the eye model fitted on the four places, as `fit.py choose` keeps them."""
    run, new = Path(sys.argv[1]), Path(sys.argv[2])
    d = M.Design(run)
    rows = d.rows("eye", held=False)
    cols = [j for j in sorted(set(M.published_columns(d, "eye").values())) if d.good[j] and j != d.col[PLACE]]
    setting, fitted = M.tuned(1, d.X[np.ix_(rows, cols)], d.y("eye", rows), d.family[rows], 3)
    (new / "fits").mkdir(parents=True)
    (new / "design.npz").symlink_to(run / "design.npz")
    (new / "fits" / "hair-chosen.pkl").symlink_to(run / "fits" / "hair-chosen.pkl")
    kept = {"names": [str(d.rs[j]) for j in cols], "setting": str(setting), "model": fitted}
    with (new / "fits" / "eye-chosen.pkl").open("wb") as fh:
        pickle.dump({"chosen": 1, "models": {1: kept}, "report_floor": None, "design": M.digest(run / "design.npz"),
                     "versions": M.versions()}, fh)
    print(f"eye: {len(cols)} places, {len(rows)} people, setting {setting}")


if __name__ == "__main__":
    write() if sys.argv[3:] == ["write"] else main()
