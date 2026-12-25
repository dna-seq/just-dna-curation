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
    # beside the loss, how sure the model was of its call for each person outside the fold, and whether it was right:
    # the floor a report would use is read from these, and from nobody held out
    return (float(-np.mean(np.log(p[np.arange(len(te)), y[te]]))), str(setting), p.max(1).round(4).tolist(),
            (p.argmax(1) == y[te]).astype(int).tolist())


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
           "loss": [g[0] for g in got], "settings": [g[1] for g in got],
           "sure": [x for g in got for x in g[2]], "right": [x for g in got for x in g[3]]}
    (RUN / "fits").mkdir(exist_ok=True)
    (RUN / "fits" / f"{trait}-{candidate}.json").write_text(json.dumps(out))
    print(f"{trait} candidate {candidate}: {len(rows)} people, {len(names)} inputs, mean log loss {np.mean(out['loss']):.4f}")


def choose():
    d = M.Design(RUN)
    for trait in ("eye", "hair"):
        fits = {c: json.loads((RUN / "fits" / f"{trait}-{c}.json").read_text()) for c in range(1, 6)}
        loss = {c: np.array(fits[c]["loss"]) for c in fits}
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
        sure, right = np.array(fits[chosen]["sure"]), np.array(fits[chosen]["right"])
        grid = [round(0.34 + 0.01 * k, 2) for k in range(66)]  # 0.34 to 0.99
        floor = next((t for t in grid if right[sure >= t].size >= 30 and right[sure >= t].mean() >= 0.8), None)
        print(f"  the lowest floor at which 0.8 of the calls are right outside the folds: {floor if floor is None else round(floor, 2)}"
              + ("" if floor is None else f", calling {np.mean(sure >= floor):.3f} of the people"))
        with (RUN / "fits" / f"{trait}-chosen.pkl").open("wb") as fh:
            pickle.dump({"chosen": chosen, "models": kept, "report_floor": floor, "design": M.digest(RUN / "design.npz"),
                         "versions": M.versions()}, fh)
        print(f"  chosen: candidate {chosen}, setting {kept[chosen]['setting']}, {len(kept[chosen]['names'])} inputs")


if __name__ == "__main__":
    M.versions()
    if sys.argv[3] == "choose":
        choose()
    else:
        run_candidate(sys.argv[3], int(sys.argv[4]))
