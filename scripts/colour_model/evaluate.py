"""Step 6 of RM38: the one read of the held-out people, for eyes and hair, and every figure the protocol names.

    python scripts/colour_model/evaluate.py RUN_FOLDER REPO COMMIT
    python scripts/colour_model/evaluate.py RUN_FOLDER REPO invented      a made-up table only; every output says so

Follows docs/COLOUR_VALIDATION.md, its amended section where the two disagree. COMMIT is the last commit that changed
scripts/colour_model or the leads table of skin_looks; the protocol names it before the run. The script refuses to start
twice in one run folder (it writes RUN/evaluation.started before any outcome is read, and a run that stopped after that
is not repeated without a dated line in the protocol), at another commit, with those files changed, on other library
versions, or on a table other than the one the models were fitted on. It reads steps 4, 4b and 5 and writes
RUN/evaluation.json (every figure), RUN/evaluation.md (to read) and RUN/coverage-<trait>.csv, and prints only at the end."""

import csv
import datetime
import json
import pickle
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

sys.path.insert(0, str(Path(__file__).parent))
import model as M  # noqa: E402

RUN, REPO, COMMIT = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
DRAWS, FLOOR, THIRD, SEED = 10_000, 0.7, 0.0442, 38
MODELS = ("chosen", "refitted", "published")
OWN_HAIR = ("rs1805007", "rs1805008", "rs12913832")


def auc(score, positive):
    """One class against the rest; None where either side is empty."""
    n1 = int(positive.sum())
    n0 = len(positive) - n1
    if not n1 or not n0:
        return None
    return float((rankdata(score)[positive].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def class_aucs(p, y):
    return [auc(p[:, k], y == k) for k in range(p.shape[1])]


def calibration(p, hit):
    """Outcomes regressed on the stated log-odds: (intercept, slope), NaN where the fit does not settle."""
    q = np.clip(p, 1e-6, 1 - 1e-6)
    X = np.column_stack([np.ones(len(q)), np.log(q / (1 - q))])
    b = np.zeros(2)
    for _ in range(50):
        mu = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30)))
        try:
            step = np.linalg.solve((X * (mu * (1 - mu))[:, None]).T @ X + 1e-9 * np.eye(2), X.T @ (hit - mu))
        except np.linalg.LinAlgError:
            return np.nan, np.nan
        b = b + step
        if not np.isfinite(b).all() or np.abs(b).max() > 1e3:
            return np.nan, np.nan
        if np.abs(step).max() < 1e-8:
            return float(b[0]), float(b[1])
    return np.nan, np.nan


def draws(y, family, classes, least):
    """Index sets of whole families drawn with replacement; a draw with under `least` people in a class is drawn again.
    (sets, number drawn again), or (None, why) where these people cannot carry it."""
    if np.bincount(y, minlength=classes).min() < least:
        return None, f"a class has under {least} people"
    rng = np.random.default_rng(SEED)
    members = [np.flatnonzero(family == f) for f in np.unique(family)]
    out, again = [], 0
    while len(out) < DRAWS:
        idx = np.concatenate([members[i] for i in rng.integers(len(members), size=len(members))])
        if least and np.bincount(y[idx], minlength=classes).min() < least:
            again += 1
            if again > 20 * DRAWS:
                return None, "almost every draw has a class of under five people"
            continue
        out.append(idx)
    return out, again


def interval(values):
    v = np.array(values, dtype=float)
    if np.isnan(v).all():
        return [None, None]
    return [float(x) for x in np.nanpercentile(v, [2.5, 97.5])]


def verdict(lo, hi):
    if lo is None:
        return "unknown"
    return "better" if lo > 0 else "worse" if hi < 0 else "could not tell"


def compare(P, y, family, classes, whole=False):
    """Every model on these people, each scored on the same draws. With `whole`, calibration and accuracy too."""
    n = len(classes)
    sets, again = draws(y, family, n, 5)
    out = {"people": int(len(y)), "per_class": dict(zip(classes, np.bincount(y, minlength=n).tolist(), strict=True))}
    if sets is None:
        out["unknown"] = again
        return out
    out["draws"], out["drawn_again"] = DRAWS, again
    weight = np.bincount(y, minlength=n) / len(y)
    point = {m: np.array(class_aucs(P[m], y)) for m in MODELS}
    boot = {m: np.array([class_aucs(P[m][s], y[s]) for s in sets]) for m in MODELS}
    out["models"] = {}
    for m in MODELS:
        e = {"auc": {c: {"value": float(point[m][k]), "interval": interval(boot[m][:, k])} for k, c in enumerate(classes)},
             "mean_auc": {"value": float(point[m].mean()), "interval": interval(boot[m].mean(1))},
             "mean_auc_weighted_by_class_size": float(point[m] @ weight)}
        if whole:
            call = P[m].argmax(1)
            share = float(np.mean(y == COMMONEST[0]))
            acc = np.array([np.mean(P[m][s].argmax(1) == y[s]) - np.mean(y[s] == COMMONEST[0]) for s in sets])
            e["accuracy"] = float(np.mean(call == y))
            e["share_of_the_training_peoples_commonest_class"] = share
            e["accuracy_above_that_share"] = {"value": e["accuracy"] - share, "interval": interval(acc)}
            e["confusion_rows_said_columns_called"] = np.array(
                [[int(((y == a) & (call == b)).sum()) for b in range(n)] for a in range(n)]).tolist()
            e["calibration"] = {}
            for k, c in enumerate(classes):
                a, b = calibration(P[m][:, k], (y == k).astype(float))
                slopes = [calibration(P[m][s, k], (y[s] == k).astype(float))[1] for s in sets]
                order = np.argsort(P[m][:, k], kind="stable")
                bins = [{"people": int(len(g)), "stated": float(P[m][g, k].mean()), "seen": float(np.mean(y[g] == k))}
                        for g in np.array_split(order, 5)]
                e["calibration"][c] = {"intercept": a, "slope": b, "slope_interval": interval(slopes),
                                       "draws_that_did_not_settle": int(np.isnan(slopes).sum()), "five_equal_bins": bins}
            sure = P[m].max(1)
            called = sure >= FLOOR
            e["floor_0.7"] = {"called_share": float(called.mean()),
                              "accuracy_among_called": float(np.mean(call[called] == y[called])) if called.any() else None}
        out["models"][m] = e
    out["differences_in_mean_auc"] = {}
    for a, b in (("chosen", "published"), ("chosen", "refitted")):
        d = boot[a].mean(1) - boot[b].mean(1)
        lo, hi = interval(d)
        out["differences_in_mean_auc"][f"{a} minus {b}"] = {
            "value": float(point[a].mean() - point[b].mean()), "interval": [lo, hi], "verdict": verdict(lo, hi),
            "weighted_by_class_size": float((point[a] - point[b]) @ weight)}
    return out


def coverage(P, y, trait):
    """Accuracy among the called against the share called, for ours and the published model; and ours at their share."""
    rows, at = [], {}
    for m in ("chosen", "published"):
        sure, right = P[m].max(1), P[m].argmax(1) == y
        order = np.argsort(-sure, kind="stable")
        for share in np.arange(0.05, 1.0001, 0.05):
            k = max(1, round(share * len(y)))
            rows.append((m, round(float(share), 2), k, float(sure[order[k - 1]]), float(right[order[:k]].mean())))
        at[m] = (sure, right, order)
    with (RUN / f"coverage-{trait}.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["model", "share_called", "people_called", "floor", "accuracy_among_called"])
        w.writerows(rows)
    theirs = int((at["published"][0] >= FLOOR).sum())
    if not theirs:
        return {"unknown": "the published model calls nobody at 0.7"}
    sure, right, order = at["chosen"]
    psure, pright, _ = at["published"]
    return {"people_called": theirs, "share_called": theirs / len(y), "our_floor_there": float(sure[order[theirs - 1]]),
            "our_accuracy_among_called": float(right[order[:theirs]].mean()),
            "published_accuracy_among_called": float(pright[psure >= FLOOR].mean())}


def places_report(d, trait, held, means):
    out, absent = {}, []
    for rs in sorted({rs for k in M.published(trait).values() for rs in k[1]}):
        if rs not in d.col:
            absent.append(rs)
            continue
        j = d.col[rs]
        read = d.read[held, j]
        filled = ~read & bool(d.good[j])
        out[rs] = {"read": int(read.sum()), "filled_in": int(filled.sum()), "given_the_mean": int((~read & ~filled).sum())}
        if np.isnan(means[j]):  # no training person holds it, so there is no mean to give
            out[rs]["counted_as_no_copies"] = out[rs].pop("given_the_mean")
    return out, absent


def ready(d, trait, design):
    """Everything a trait's read needs that reads no outcome of a held-out person: the fitted models, their inputs rebuilt
    and compared, the published model's places. Any fault stops the script here, before the read is marked as started."""
    train, held = d.rows(trait, False), d.rows(trait, True)
    with (RUN / "fits" / f"{trait}-chosen.pkl").open("rb") as fh:
        kept = pickle.load(fh)
    if kept.get("design") != design:
        sys.exit(f"{trait}: the models were fitted on another design.npz than the one in {RUN}")
    if kept.get("versions") != M.VERSIONS:
        sys.exit(f"{trait}: the models were fitted on {kept.get('versions')}, not {M.VERSIONS}")
    for rs in M.published_columns(d, trait):
        if sum(rs in ids.split(";") for ids in d.rs.tolist()) != 1:
            sys.exit(f"{trait}: the table holds {rs} more than once")
    n = len(M.CLASSES[trait])
    with np.errstate(all="ignore"):
        means = np.nanmean(d.X[train], 0)
    P = {"published": M.published_probabilities(d, trait, held, means)}
    for name, c in (("chosen", kept["chosen"]), ("refitted", 1)):
        names, X = M.inputs(d, REPO, trait, c, train)
        if names != kept["models"][c]["names"]:
            sys.exit(f"{trait}: candidate {c}'s inputs are not those it was fitted on")
        P[name] = M.proba(kept["models"][c]["model"], X[held], n)
        if not np.isfinite(P[name]).all():
            sys.exit(f"{trait}: candidate {c} gives a probability that is not a number")
    return kept, P, means


def one_trait(d, trait, kin, ancestry, kept, P, means):
    global COMMONEST
    classes = M.CLASSES[trait]
    n = len(classes)
    train, held = d.rows(trait, False), d.rows(trait, True)
    ytr, y, family = d.y(trait, train), d.y(trait, held), d.family[held]
    COMMONEST = (int(np.bincount(ytr, minlength=n).argmax()),)
    out = {"chosen_candidate": kept["chosen"], "setting": kept["models"][kept["chosen"]]["setting"],
           "inputs": len(kept["models"][kept["chosen"]]["names"]),
           "training_people": dict(zip(classes, np.bincount(ytr, minlength=n).tolist(), strict=True)),
           "commonest_class_in_training": classes[COMMONEST[0]],
           "floor_a_report_would_use": kept.get("report_floor")}
    out["everyone"] = compare(P, y, family, classes, whole=True)
    out["equal_coverage"] = coverage(P, y, trait)
    out["published_places"], out["published_places_not_in_the_table"] = places_report(d, trait, held, means)

    # the people whose own files hold the published model's places
    cols = M.published_columns(d, trait)
    if trait == "eye":
        own = d.read[held][:, sorted(cols.values())].all(1) if len(cols) == 6 else None
        label = "all six eye places read in the person's own files"
    else:
        own = (d.read[held][:, [cols[r] for r in OWN_HAIR]].all(1) & (d.read[held][:, sorted(cols.values())].sum(1) >= 18)
               if all(r in cols for r in OWN_HAIR) else None)
        label = "rs1805007, rs1805008, rs12913832 and at least 18 of the 22 places read in the person's own files"
    out["own_places"] = ({"which": label, "unknown": "a place it needs is not in the table"} if own is None else
                         {"which": label, **compare({m: P[m][own] for m in MODELS}, y[own], family[own], classes)})

    # leakage: the claim again without held-out people above third-degree kinship to anyone in training
    if kin is None:
        out["leakage"] = {"unknown": "no kinship file"}
    else:
        near = np.isin(d.users[held], kin)
        out["leakage"] = {"held_out_people_related_to_a_training_person": int(near.sum()),
                          **compare({m: P[m][~near] for m in MODELS}, y[~near], family[~near], classes)}

    # ancestry
    if ancestry is None:
        out["ancestry"] = {"unknown": "no ancestry file"}
    else:
        groups = np.array([ancestry.get(u, "") for u in d.users[held].tolist()])
        out["ancestry"] = {}
        for g, count in sorted(Counter(groups.tolist()).items()):
            e = {"people": count}
            rows = groups == g
            if not g:
                e["untested"] = "no group: their files hold too few of the places"
            elif count < 30:
                e["untested"] = "under 30 held-out people"
            else:
                for m in ("chosen", "published"):
                    call, sure = P[m][rows].argmax(1), P[m][rows].max(1)
                    e[m] = {"accuracy": float(np.mean(call == y[rows])), "called_share_at_0.7": float(np.mean(sure >= FLOOR)),
                            "auc": {c: (auc(P[m][rows, k], y[rows] == k)
                                        if min((y[rows] == k).sum(), (y[rows] != k).sum()) >= 20 else "untested")
                                    for k, c in enumerate(classes)}}
            out["ancestry"][g or "unplaced"] = e

    # pass or fail, for the chosen model
    ours, fails, notes, unknown = out["everyone"]["models"]["chosen"] if "models" in out["everyone"] else None, [], [], []
    if ours is None:
        out["result"] = {"unknown": out["everyone"]["unknown"]}
        return out
    if ours["accuracy_above_that_share"]["value"] <= 0:
        fails.append(f"accuracy is not above the share of {classes[COMMONEST[0]]}")
    elif ours["accuracy_above_that_share"]["interval"][0] <= 0:
        notes.append(f"not shown to beat calling everyone {classes[COMMONEST[0]]}")
    for c in classes:
        if ours["auc"][c]["interval"][0] <= 0.5:
            fails.append(f"{c}: the interval of its AUC reaches 0.5")
        cal = ours["calibration"][c]
        lo, hi = cal["slope_interval"]
        if np.isnan(cal["slope"]) or lo is None:
            unknown.append(f"{c}: the calibration slope could not be fitted")
        elif (cal["slope"] < 0.5 or cal["slope"] > 2) and not lo <= 1 <= hi:
            fails.append(f"{c}: stated probabilities mislead, slope {cal['slope']:.2f}")
    claim = out["everyone"]["differences_in_mean_auc"]["chosen minus published"]["verdict"]
    if "differences_in_mean_auc" in out["leakage"]:
        without = out["leakage"]["differences_in_mean_auc"]["chosen minus published"]["verdict"]
        if {claim, without} == {"better", "worse"}:
            fails.append(f"leakage: the verdict is '{claim}' with related people and '{without}' without them")
        elif without != claim:
            notes.append(f"without the related people the verdict is '{without}', on fewer people; with them it is '{claim}'")
    else:
        unknown.append("leakage could not be checked: " + out["leakage"].get("unknown", ""))
    beyond = out["everyone"]["differences_in_mean_auc"]["chosen minus refitted"]["verdict"]
    if kept["chosen"] == 1:
        words = {"better": "better on labels classed our way, by refitting; no place was added",
                 "worse": "worse than the published model", "could not tell": "we could not tell which is better",
                 "unknown": "unknown"}[claim]
    elif claim == "better" and beyond != "better":
        words = "better on labels classed our way, by refitting; the added places were not shown to help"
    else:
        words = {"better": "better than the published model, and the added places helped beyond refitting",
                 "worse": "worse than the published model", "could not tell": "we could not tell which is better",
                 "unknown": "unknown"}[claim]
    if isinstance(out["ancestry"], dict) and "unknown" not in out["ancestry"]:
        tested = [g for g, e in out["ancestry"].items() if "untested" not in e]
        untested = [f"{g} ({e['people']} people)" for g, e in out["ancestry"].items() if "untested" in e and g != "unplaced"]
        absent = sorted({"AFR", "AMR", "EAS", "EUR", "SAS"} - set(out["ancestry"]))
        words += (f"; measured among {', '.join(tested) or 'no group large enough'}, and untested among "
                  f"{', '.join(untested + [g + ' (0 people)' for g in absent]) or 'none'}")
    else:
        unknown.append("ancestry groups are unknown: no ancestry file")
    verdict_ = "fails" if fails else "unknown" if unknown else "passes"
    out["result"] = {"shipped": verdict_, "fails": fails, "unknown": unknown, "notes": notes, "claim": claim, "in_words": words}
    return out


def markdown(res, invented):
    L = []
    mark = "**NOT REAL DATA: INVENTED.** " if invented else ""
    L.append(f"# {mark}The colour model on the held-out people\n")
    L.append(f"{mark}Written by `scripts/colour_model/evaluate.py` at commit {res['commit']}. Every interval is the 95 % "
             f"percentile interval of {DRAWS:,} draws of whole families.\n")
    for trait in ("eye", "hair"):
        r = res[trait]
        L.append(f"## {mark}{'Eyes' if trait == 'eye' else 'Hair'}\n")
        L.append(f"Chosen: candidate {r['chosen_candidate']}, {r['inputs']} inputs, setting {r['setting']}. "
                 f"Held-out people: {r['everyone']['people']} ({r['everyone']['per_class']}).\n")
        if "result" in r and "in_words" in r["result"]:
            L.append(f"**{r['result']['shipped'].capitalize()}; against the published model: "
                     f"{r['result']['in_words']}.**\n")
            for f in r["result"]["fails"]:
                L.append(f"- fails: {f}")
            for f in r["result"]["unknown"]:
                L.append(f"- unknown: {f}")
            for f in r["result"]["notes"]:
                L.append(f"- note: {f}")
            L.append("")
        for name in ("everyone", "own_places", "leakage"):
            e = r[name]
            head = {"everyone": "Everyone held out", "own_places": f"Only people with {e.get('which', '')}",
                    "leakage": f"Without the {e.get('held_out_people_related_to_a_training_person', '?')} people related to "
                               "a training person"}[name]
            L.append(f"### {head}\n")
            if "models" not in e:
                L.append(f"Unknown: {e.get('unknown')}. People: {e.get('people', '?')}.\n")
                continue
            L.append(f"{e['people']} people, {e['per_class']}; {e['drawn_again']} draws were drawn again.\n")
            L.append("| Model | Mean AUC (higher is better) | Interval | Weighted by class size |")
            L.append("|---|---|---|---|")
            for m in MODELS:
                a = e["models"][m]
                L.append(f"| {m} | {a['mean_auc']['value']:.3f} | {a['mean_auc']['interval'][0]:.3f} to "
                         f"{a['mean_auc']['interval'][1]:.3f} | {a['mean_auc_weighted_by_class_size']:.3f} |")
            L.append("")
            L.append("| Difference in mean AUC | Value | Interval | Reading |")
            L.append("|---|---|---|---|")
            for k, v in e["differences_in_mean_auc"].items():
                L.append(f"| {k} | {v['value']:+.3f} | {v['interval'][0]:+.3f} to {v['interval'][1]:+.3f} | {v['verdict']} |")
            L.append("")
            if name != "everyone":
                continue
            L.append("| Model | Class | AUC | Interval | Calibration slope (1 is right) | Its interval |")
            L.append("|---|---|---|---|---|---|")
            for m in MODELS:
                for c, a in e["models"][m]["auc"].items():
                    cal = e["models"][m]["calibration"][c]
                    lo, hi = cal["slope_interval"]
                    L.append(f"| {m} | {c} | {a['value']:.3f} | {a['interval'][0]:.3f} to {a['interval'][1]:.3f} | "
                             f"{cal['slope']:.2f} | {'unknown' if lo is None else f'{lo:.2f} to {hi:.2f}'} |")
            L.append("")
            L.append("| Model | Accuracy, no floor | Share of the commonest training class | Called at 0.7 | Right among the called |")
            L.append("|---|---|---|---|---|")
            for m in MODELS:
                a = e["models"][m]
                fl = a["floor_0.7"]
                acc = "nobody called" if fl["accuracy_among_called"] is None else f"{fl['accuracy_among_called']:.3f}"
                L.append(f"| {m} | {a['accuracy']:.3f} | {a['share_of_the_training_peoples_commonest_class']:.3f} | "
                         f"{fl['called_share']:.3f} | {acc} |")
            L.append("\nThe published model's classes were drawn differently, so its accuracy is given and is not the claim.\n")
            classes = list(e["per_class"])
            for m in MODELS:
                a = e["models"][m]
                lo, hi = a["accuracy_above_that_share"]["interval"]
                L.append(f"**{m}**: accuracy above the commonest class's share {a['accuracy_above_that_share']['value']:+.3f} "
                         f"({lo:+.3f} to {hi:+.3f}). Rows are what people said, columns what the model called:\n")
                L.append("| Said | " + " | ".join(f"called {c}" for c in classes) + " |")
                L.append("|---|" + "---|" * len(classes))
                for c, row in zip(classes, a["confusion_rows_said_columns_called"], strict=True):
                    L.append(f"| {c} | " + " | ".join(str(x) for x in row) + " |")
                L.append("")
                L.append("| Class | Intercept | Stated and seen, in five equal bins from least to most sure |")
                L.append("|---|---|---|")
                for c in classes:
                    cal = a["calibration"][c]
                    bins = "; ".join(f"{b['stated']:.2f} stated, {b['seen']:.2f} seen" for b in cal["five_equal_bins"])
                    L.append(f"| {c} | {cal['intercept']:.2f} | {bins} |")
                L.append("")
        L.append(f"Equal coverage: {json.dumps(r['equal_coverage'])}\n")
        L.append(f"The floor a report would use for ours: {r['floor_a_report_would_use']}.\n")
        L.append(f"Ancestry: {json.dumps(r['ancestry'])}\n")
        L.append(f"Published places among the held-out people: {json.dumps(r['published_places'])}; not in the table at "
                 f"all, counted as no copies: {r['published_places_not_in_the_table'] or 'none'}.\n")
    return "\n".join(L) + "\n"


def main():
    invented = COMMIT == "invented"
    for name in ("evaluation.started", "evaluation.json"):
        if (RUN / name).exists():
            sys.exit(f"{RUN / name} exists: the held-out people are read once")
    M.versions()
    if invented:
        if not (RUN / "INVENTED").exists():
            sys.exit("`invented` is for a made-up table: the run folder holds no file named INVENTED")
        commit = "none (invented table)"
    else:
        if (RUN / "INVENTED").exists():
            sys.exit("this run folder is a made-up table: run it as `invented`")
        if REPO.resolve() != Path(__file__).resolve().parents[2]:
            sys.exit(f"REPO must be the checkout this script is in, {Path(__file__).resolve().parents[2]}")
        git, paths = ["git", "-C", str(REPO)], ["scripts/colour_model", "modules/skin_looks/spec/variants.csv"]
        commit = subprocess.run([*git, "log", "-1", "--format=%H", "--", *paths], capture_output=True, text=True,
                                check=True).stdout.strip()
        if len(COMMIT) < 7 or not commit.startswith(COMMIT):
            sys.exit(f"the scripts and the leads table were last changed at {commit}, not at {COMMIT}")
        if subprocess.run([*git, "status", "--porcelain", "--", *paths], capture_output=True, text=True, check=True).stdout.strip():
            sys.exit("scripts/colour_model or the leads table differs from its commit")
        if f"`{COMMIT}`" not in (REPO / "docs/COLOUR_VALIDATION.md").read_text(encoding="utf-8"):
            sys.exit(f"docs/COLOUR_VALIDATION.md does not name `{COMMIT}`")
    d = M.Design(RUN)
    kin = None
    if (RUN / "kinship.npz").exists():
        with np.load(RUN / "kinship.npz") as z:
            if "users" not in z:
                sys.exit("kinship.npz does not say whose rows its pairs are")
            who, i, j, phi = z["users"], z["i"], z["j"], z["phi"]
        training = set(d.users[~d.held].tolist())
        a, b = who[i[phi > THIRD]].astype(str), who[j[phi > THIRD]].astype(str)
        kin = np.array(sorted({x for x, y in zip(a, b, strict=True) if y in training}
                              | {y for x, y in zip(a, b, strict=True) if x in training}), dtype=d.users.dtype)
    ancestry = None
    if (RUN / "ancestry.csv").exists():
        with (RUN / "ancestry.csv").open() as fh:
            ancestry = {r["user"]: r["group"] for r in csv.DictReader(fh)}
    res = {"commit": commit, "invented": invented, "draws": DRAWS, "versions": M.VERSIONS}
    if invented:
        res["warning"] = "NOT REAL DATA: INVENTED"
    design = M.digest(RUN / "design.npz")
    got = {trait: ready(d, trait, design) for trait in ("eye", "hair")}  # no outcome of a held-out person is read yet
    (RUN / "evaluation.started").write_text(f"{commit} {datetime.datetime.now(datetime.UTC).isoformat()}\n")
    for trait in ("eye", "hair"):
        res[trait] = one_trait(d, trait, kin, ancestry, *got[trait])
    (RUN / "evaluation.json").write_text(json.dumps(res, indent=1))
    (RUN / "evaluation.md").write_text(markdown(res, invented), encoding="utf-8")
    for trait in ("eye", "hair"):
        r = res[trait].get("result", {})
        print(f"{'INVENTED ' if invented else ''}{trait}: candidate {res[trait]['chosen_candidate']}; "
              f"{r.get('shipped', 'unknown')}; {r.get('in_words', r.get('unknown'))}")


if __name__ == "__main__":
    main()
