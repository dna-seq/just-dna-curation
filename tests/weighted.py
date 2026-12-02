"""Coronary's weighted state, put back for the tests of weight computation and hand weights.

Desk #121 (2026-12-02) took every weight out of the repository's modules; the code that computes and checks weights
stays for a module that asks for them, and its tests run on coronary as it stood before (fixtures/coronary_weighted.yaml).
"""
from __future__ import annotations

from pathlib import Path

import yaml

FIXTURE = Path(__file__).parent / "fixtures" / "coronary_weighted.yaml"


def weighted(tree: Path, module: str = "coronary") -> None:
    """The module's weight scales and its legacy rows' hand weights as they were before desk #121."""
    state = yaml.safe_load(FIXTURE.read_text())
    folder = tree / "modules" / module
    vocab_path = folder / "vocab.yaml"
    vocab = yaml.safe_load(vocab_path.read_text())
    vocab["weight_scales"] = state["weight_scales"]
    vocab_path.write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    for rsid, weights in state["legacy_weights"].items():
        path = folder / "rows" / f"{rsid}.yaml"
        if not path.exists():  # a row the tree's copy does not hold
            continue
        row = yaml.safe_load(path.read_text())
        for g in row.get("genotypes") or []:
            if g.get("genotype") in weights:
                g["weight"] = weights[g["genotype"]]
        path.write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True))
