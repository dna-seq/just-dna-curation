"""Step 5 of RM38: the candidates compared on the training people only, one chosen for eyes and one for hair.

    python scripts/colour_model/fit.py RUN_FOLDER REPO TRAIT CANDIDATE     one candidate's 25 fold losses
    python scripts/colour_model/fit.py RUN_FOLDER REPO choose              the choice, and the fitted models

No held-out person is read: every row comes from `Design.rows(trait, held=False)`."""

import json
import os
import pickle
import sys
from pathlib import Path

import numpy as np
from joblib import Parallel, delayed
from sklearn.model_selection import StratifiedGroupKFold

sys.path.insert(0, str(Path(__file__).parent))
import model as M  # noqa: E402

RUN, REPO = Path(sys.argv[1]), Path(sys.argv[2])


def one_fold(candidate, X, y, groups, tr, te, n):
    setting, fitted = M.tuned(candidate, X[tr], y[tr], groups[tr], n)
    p = M.proba(fitted, X[te], n)
    return float(-np.mean(np.log(p[np.arange(len(te)), y[te]]))), str(setting)


def folds(y, groups):
    for repeat in range(5):
        yield from StratifiedGroupKFold(5, shuffle=True, random_state=38 + repeat).split(y, y, groups)


def run_candidate(trait, candidate):
    d = M.Design(RUN)
    rows = d.rows(trait, held=False)
    y, groups, n = d.y(trait, rows), d.family[rows], len(M.CLASSES[trait])
    jobs = []
    for tr, te in folds(y, groups):
        # inputs are built per fold: the means behind the scores and the frequency filter see the fitting rows only
        names, X = M.inputs(d, REPO, trait, candidate, rows[tr])
        jobs.append(delayed(one_fold)(candidate, X[rows], y, groups, tr, te, n))
    got = Parallel(n_jobs=len(os.sched_getaffinity(0)))(jobs)
    out = {"trait": trait, "candidate": candidate, "people": len(rows), "inputs": len(names),
           "loss": [g[0] for g in got], "settings": [g[1] for g in got]}
    (RUN / "fits").mkdir(exist_ok=True)
    (RUN / "fits" / f"{trait}-{candidate}.json").write_text(json.dumps(out))
    print(f"{trait} candidate {candidate}: {len(rows)} people, {len(names)} inputs, mean log loss {np.mean(out['loss']):.4f}")


def choose():
    d = M.Design(RUN)
    for trait in ("eye", "hair"):
        loss = {c: np.array(json.loads((RUN / "fits" / f"{trait}-{c}.json").read_text())["loss"]) for c in range(1, 6)}
        best = min(loss, key=lambda c: loss[c].mean())
        print(f"{trait}: the lowest log loss is candidate {best}'s")
        chosen = None
        for c in range(1, 6):
            diff = loss[c] - loss[best]
            se = diff.std(ddof=1) * np.sqrt(1 / 25 + 1 / 4)
            within = diff.mean() <= se
            print(f"  candidate {c}: log loss {loss[c].mean():.4f}, above the best by {diff.mean():.4f}, one error {se:.4f}"
                  f"{'  within' if within else ''}")
            if within and chosen is None:
                chosen = c
        rows = d.rows(trait, held=False)
        y, groups, n = d.y(trait, rows), d.family[rows], len(M.CLASSES[trait])
        kept = {}
        for c in sorted({1, chosen}):
            names, X = M.inputs(d, REPO, trait, c, rows)
            setting, fitted = M.tuned(c, X[rows], y, groups, n)
            kept[c] = {"names": names, "setting": str(setting), "model": fitted}
        with (RUN / "fits" / f"{trait}-chosen.pkl").open("wb") as fh:
            pickle.dump({"chosen": chosen, "models": kept}, fh)
        print(f"  chosen: candidate {chosen}, setting {kept[chosen]['setting']}, {len(kept[chosen]['names'])} inputs")


if __name__ == "__main__":
    if sys.argv[3] == "choose":
        choose()
    else:
        run_candidate(sys.argv[3], int(sys.argv[4]))
