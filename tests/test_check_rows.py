"""`curate check rows` on the repository's real data: coronary's vocabulary, rows and the corpus notes they cite,
copied into a temporary tree and mutated per test, one rule broken at a time. Expected values are read from the
copied fixture at run time, never typed in."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from weighted import weighted
from just_dna_curation.check import (
    CITE, FAILING, Kind, check_rows, eur_only_evidence, expected_significance, load_vocab,
)
from just_dna_curation.cli import app

REPO = Path(__file__).resolve().parent.parent
MODULE = "coronary"
ROW = "rs5742904"


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    (tmp_path / "modules").mkdir()
    shutil.copytree(REPO / "modules" / MODULE / "rows", tmp_path / "modules" / MODULE / "rows")
    shutil.copy(REPO / "modules" / MODULE / "vocab.yaml", tmp_path / "modules" / MODULE / "vocab.yaml")
    shutil.copytree(REPO / "corpus", tmp_path / "corpus")
    return tmp_path


def row_path(tree: Path, rsid: str = ROW, module: str = MODULE) -> Path:
    return tree / "modules" / module / "rows" / f"{rsid}.yaml"


def read(path: Path) -> dict:
    return yaml.safe_load(path.read_text())


def write(path: Path, data: dict) -> None:
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))


def mutate(tree: Path, change, rsid: str = ROW) -> None:
    data = read(row_path(tree, rsid))
    change(data)
    write(row_path(tree, rsid), data)


def mutate_vocab(tree: Path, change) -> None:
    path = tree / "modules" / MODULE / "vocab.yaml"
    data = read(path)
    change(data)
    write(path, data)


def failing(findings, path: Path | None = None) -> set[tuple[Kind, str]]:
    return {(f.kind, f.where) for f in findings if f.kind in FAILING and (path is None or f.path == path)}


def cites_of(row: dict) -> set[str]:
    out: set[str] = set()

    def walk(v: object) -> None:
        if isinstance(v, dict):
            for k, x in v.items():
                if k == "cites":
                    out.update(x)
                else:
                    walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)

    walk(row)
    out.update(f"{s['note']}#{s['quote']}" for s in row.get("studies", []) if "quote" in s)
    return out


def vocab_of(tree: Path):
    vocab, bad = load_vocab(tree / "modules" / MODULE / "vocab.yaml", MODULE)
    assert vocab is not None and not bad
    return vocab


# ---- the real data passes, and what passes is exactly what the rows cite

def test_the_real_rows_pass_and_every_cite_resolves(tree: Path) -> None:
    findings = check_rows(tree, [MODULE])
    assert not failing(findings)
    rows = sorted((tree / "modules" / MODULE / "rows").glob("*.yaml"))
    assert {f.path for f in findings if f.kind is Kind.ROW} == set(rows)
    for path in rows:
        ok = {f.detail for f in findings if f.kind is Kind.OK and f.path == path}
        assert ok == cites_of(read(path))


def test_findings_are_sorted_by_module_file_kind(tree: Path) -> None:
    mutate(tree, lambda r: r.update(verdict="maybe", group="nope"))
    findings = check_rows(tree)
    keys = [(f.module, str(f.path), f.kind.value) for f in findings]
    assert keys == sorted(keys)


# ---- the file and its fields

def test_a_file_not_named_by_its_rsid_is_misnamed(tree: Path) -> None:
    row_path(tree).rename(row_path(tree, "rs1"))
    assert (Kind.MISNAMED, "") in failing(check_rows(tree, [MODULE]), row_path(tree, "rs1"))


def test_a_row_without_rsid_is_named_by_position(tree: Path) -> None:
    data = read(row_path(tree))
    del data["rsid"]
    row_path(tree).unlink()
    write(tree / "modules" / MODULE / "rows" / "2-21001429-C-T.yaml", data)
    write(tree / "modules" / MODULE / "rows" / "not-a-position.yaml", data)
    findings = check_rows(tree, [MODULE])
    assert not failing(findings, tree / "modules" / MODULE / "rows" / "2-21001429-C-T.yaml")
    assert (Kind.MISNAMED, "rsid") in failing(findings, tree / "modules" / MODULE / "rows" / "not-a-position.yaml")


def test_a_row_of_another_species_is_named_by_its_own_chromosome(tree: Path) -> None:
    """A cat's chromosomes run A1 to F2 and a dog's to 38: the six cat pilot rows were all refused as misnamed. The
    same name in a human module is still a mistake, and so is a name that is no position on any assembly."""
    m = tree / "modules" / MODULE
    data = read(row_path(tree))
    del data["rsid"]
    row_path(tree).unlink()
    names = ["E3-42858112-C-A.yaml", "38-1000-G-T.yaml", "not-a-position.yaml"]
    for n in names:
        write(m / "rows" / n, data)
    human = check_rows(tree, [MODULE])
    assert all((Kind.MISNAMED, "rsid") in failing(human, m / "rows" / n) for n in names)
    vocab = yaml.safe_load((m / "vocab.yaml").read_text())
    (m / "vocab.yaml").write_text(yaml.safe_dump({**vocab, "rows_genome_build": "Felis_catus_9.0"}, sort_keys=False,
                                                 allow_unicode=True))
    cat = check_rows(tree, [MODULE])
    assert all((Kind.MISNAMED, "rsid") not in failing(cat, m / "rows" / n) for n in names[:2])
    assert (Kind.MISNAMED, "rsid") in failing(cat, m / "rows" / names[2])


def test_unparsable_row_is_malformed(tree: Path) -> None:
    row_path(tree).write_text("rsid: [unclosed\n")
    assert (Kind.MALFORMED, "") in failing(check_rows(tree, [MODULE]), row_path(tree))


@pytest.mark.parametrize("field", ["gene", "group", "verdict", "tier", "effect", "genotypes"])
def test_a_required_field_is_missing(tree: Path, field: str) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    mutate(tree, lambda r: r.pop(field))
    assert (Kind.MISSING, field) in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_an_unknown_field_is_a_warning_not_a_failure(tree: Path) -> None:
    mutate(tree, lambda r: r.update(verdict_reasn="typo"))
    findings = check_rows(tree, [MODULE])
    assert not failing(findings, row_path(tree))
    assert (Kind.UNKNOWN_FIELD, "verdict_reasn") in {(f.kind, f.where) for f in findings}


# ---- verdict and tier

def test_verdict_outside_the_three(tree: Path) -> None:
    mutate(tree, lambda r: r.update(verdict="maybe"))
    assert (Kind.RULE, "verdict") in failing(check_rows(tree, [MODULE]), row_path(tree))


@pytest.mark.parametrize("verdict", ["re-tiered", "dropped"])
def test_verdict_reason_required_unless_kept(tree: Path, verdict: str) -> None:
    mutate(tree, lambda r: (r.pop("verdict_reason"), r.update(verdict=verdict)))
    assert (Kind.MISSING, "verdict_reason") in failing(check_rows(tree, [MODULE]), row_path(tree))
    mutate(tree, lambda r: r.update(verdict="kept"))
    assert (Kind.MISSING, "verdict_reason") not in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_previous_tier_on_a_re_tiered_row_only(tree: Path) -> None:
    vocab = vocab_of(tree)
    current = read(row_path(tree))["tier"]["value"]
    other = next(t for t in vocab.tiers if t != current)
    mutate(tree, lambda r: r.update(verdict="re-tiered"))
    assert (Kind.MISSING, "previous_tier") in failing(check_rows(tree, [MODULE]), row_path(tree))
    mutate(tree, lambda r: r.update(previous_tier=other))
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))
    mutate(tree, lambda r: r.update(previous_tier=current))
    assert (Kind.RULE, "previous_tier") in failing(check_rows(tree, [MODULE]), row_path(tree))
    mutate(tree, lambda r: r.update(verdict="kept", previous_tier=other))
    assert (Kind.RULE, "previous_tier") in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_a_dropped_row_needs_no_effect_or_genotypes(tree: Path) -> None:
    mutate(tree, lambda r: (r.pop("effect"), r.pop("genotypes"), r.update(verdict="dropped")))
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))


# ---- values from the module's vocabulary

@pytest.mark.parametrize(("where", "change"), [
    ("tier.value", lambda r: r["tier"].update(value="Z")),
    ("group", lambda r: r.update(group="no_such_group")),
    ("effect.direction", lambda r: r["effect"].update(direction="sideways")),
    ("effect.weight_scale", lambda r: r["effect"].update(weight_scale="no_such_scale")),
    ("flags[0]", lambda r: r.update(flags=[{"token": "no_such_flag"}])),
    ("flags[0]", lambda r: r.update(flags=[{"token": "no_such_valued: x"}])),
])
def test_a_value_the_vocabulary_lacks(tree: Path, where: str, change) -> None:
    mutate(tree, change)
    assert (Kind.VOCAB, where) in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_a_scale_serves_only_its_groups(tree: Path) -> None:
    vocab = vocab_of(tree)
    group = read(row_path(tree))["group"]
    other = next(n for n, s in sorted(vocab.scales.items()) if s.get("formula") and group not in (s.get("groups") or [group]))
    mutate(tree, lambda r: r["effect"].update(weight_scale=other))
    assert (Kind.VOCAB, "effect.weight_scale") in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_flag_tokens(tree: Path) -> None:
    vocab = vocab_of(tree)
    valued, plain = sorted(vocab.flags_valued)[0], sorted(vocab.flags_plain)[0]
    mutate(tree, lambda r: r.update(flags=[{"token": plain}, {"token": f"{valued}: rs1"}]))
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))
    mutate(tree, lambda r: r.update(flags=[{"token": f"{valued}:"}, {"token": valued}]))
    assert {(Kind.RULE, "flags[0]"), (Kind.RULE, "flags[1]")} <= failing(check_rows(tree, [MODULE]), row_path(tree))


@pytest.mark.parametrize("token", ["also_in: lipidmetabolism", "eur_only_evidence"])
def test_computed_flags_are_refused_as_authored(tree: Path, token: str) -> None:
    mutate_vocab(tree, lambda v: v["flags"].extend(["also_in:", "eur_only_evidence"]))
    mutate(tree, lambda r: r.update(flags=[{"token": token}]))
    assert (Kind.RULE, "flags[0]") in failing(check_rows(tree, [MODULE]), row_path(tree))


# ---- traits

def _several_traits(v: dict) -> None:
    v["traits"] = {"cad": v.pop("trait_efo_id"), "mi": "EFO_0000612"}


def test_trait_required_on_row_and_study_when_the_vocabulary_has_traits(tree: Path) -> None:
    mutate_vocab(tree, _several_traits)
    found = failing(check_rows(tree, [MODULE]), row_path(tree))
    assert (Kind.MISSING, "trait") in found and (Kind.MISSING, "studies[0].trait") in found
    mutate(tree, lambda r: (r.update(trait="cad"), [s.update(trait="cad") for s in r["studies"]]))
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))
    mutate(tree, lambda r: r.update(trait="hdl"))
    assert (Kind.VOCAB, "trait") in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_no_trait_when_the_vocabulary_scores_one(tree: Path) -> None:
    mutate(tree, lambda r: (r.update(trait="cad"), r["studies"][0].update(trait="cad")))
    found = failing(check_rows(tree, [MODULE]), row_path(tree))
    assert (Kind.RULE, "trait") in found and (Kind.RULE, "studies[0].trait") in found


def test_one_anchor_per_trait(tree: Path) -> None:
    n = len(read(row_path(tree))["studies"])  # the copy lands after the row's own studies
    mutate(tree, lambda r: r["studies"].append(dict(r["studies"][0])))
    assert (Kind.RULE, f"studies[{n}].role") in failing(check_rows(tree, [MODULE]), row_path(tree))
    mutate_vocab(tree, _several_traits)
    mutate(tree, lambda r: (r.update(trait="cad"), [x.update(trait="cad") for x in r["studies"]],
                            r["studies"][n].update(trait="mi")))  # the copied anchor scores the other trait
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))


# ---- the effect, the scale and the genotypes

def drop_effect(row: dict) -> None:
    """The row without its effect, and without the figure its headlines printed from it: a headline may not print a
    size the row does not hold."""
    row.pop("effect")
    for g in row["genotypes"]:
        g["phenotype"] = "Coronary disease"


def test_effect_not_required_on_a_legacy_row(tree: Path) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    vocab = vocab_of(tree)
    legacy_scale = next(n for n, s in sorted(vocab.scales.items()) if s.get("formula") is None)
    legacy_group = vocab.scales[legacy_scale]["groups"][0]
    mutate(tree, lambda r: (drop_effect(r), r.update(group=legacy_group)))
    found = failing(check_rows(tree, [MODULE]), row_path(tree))
    assert (Kind.MISSING, "effect") not in found
    assert (Kind.MISSING, "genotypes[0].weight") in found  # a legacy row's weights are on its genotypes
    mutate(tree, lambda r: [g.update(weight=0.5) for g in r["genotypes"]])
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))


def test_weight_only_on_a_legacy_row(tree: Path) -> None:
    mutate(tree, lambda r: r["genotypes"][0].update(weight=0.0))
    assert (Kind.RULE, "genotypes[0].weight") in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_no_weight_on_a_scale_that_weighs_nothing(tree: Path) -> None:
    """compute: none on every scale (desk #121): a genotype weight, legacy or not, is refused and says why."""
    mutate_vocab(tree, lambda v: [s.update(compute="none") for s in v["weight_scales"].values()])
    mutate(tree, lambda r: r["genotypes"][0].update(weight=0.5))
    found = check_rows(tree, [MODULE])
    assert (Kind.RULE, "genotypes[0].weight") in failing(found, row_path(tree))
    assert any("weighs nothing" in f.detail for f in found if f.path == row_path(tree) and f.where == "genotypes[0].weight")


def test_neutral_tier_needs_no_effect_and_every_genotype_neutral(tree: Path) -> None:
    tier = read(row_path(tree))["tier"]["value"]
    mutate_vocab(tree, lambda v: v.update(neutral_tiers=[tier]))
    mutate(tree, drop_effect)
    found = failing(check_rows(tree, [MODULE]), row_path(tree))
    assert (Kind.MISSING, "effect") not in found
    states = [g["state"] for g in read(row_path(tree))["genotypes"]]
    assert {(Kind.RULE, f"genotypes[{i}].state") for i, s in enumerate(states) if s != "neutral"} <= found
    assert any(s != "neutral" for s in states)
    mutate(tree, lambda r: [g.update(state="neutral") for g in r["genotypes"]])
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))


@pytest.mark.parametrize(("where", "change"), [
    ("effect.effect_model", lambda r: r["effect"].update(effect_model="dominant")),
    ("effect.effect_measure", lambda r: r["effect"].update(effect_measure="RR")),
    ("effect.effect_allele", lambda r: r["effect"].update(effect_allele="R3527Q")),
    ("effect.oriented_from", lambda r: r["effect"].update(oriented_from=r["effect"]["effect_allele"])),
    ("genotypes[0].state", lambda r: r["genotypes"][0].update(state="harmful")),
    ("genotypes[1].genotype", lambda r: r["genotypes"][1].update(genotype="/".join(reversed(r["genotypes"][1]["genotype"].split("/"))))),
    ("genotypes[0].phenotype", lambda r: r["genotypes"][0].update(phenotype="one two three four five six seven")),
])
def test_effect_and_genotype_rules(tree: Path, where: str, change) -> None:
    mutate(tree, change)
    assert (Kind.RULE, where) in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_effect_missing_on_a_scored_row(tree: Path) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    mutate(tree, lambda r: r.pop("effect"))
    assert (Kind.MISSING, "effect") in failing(check_rows(tree, [MODULE]), row_path(tree))


# ---- studies

@pytest.mark.parametrize(("kind", "where", "change"), [
    (Kind.RULE, "studies[0].quote", lambda s: s.update(quote_absent="not_found")),
    (Kind.RULE, "studies[0].quote", lambda s: s.pop("quote")),
    (Kind.RULE, "studies[0].quote_absent", lambda s: (s.pop("quote"), s.update(quote_absent="lost"))),
    (Kind.RULE, "studies[0].role", lambda s: s.update(role="lead")),
    (Kind.MISSING, "studies[0].population", lambda s: s.update(population="")),
    (Kind.RULE, "studies[0].ancestry", lambda s: s.update(ancestry=["EUR", "Danish"])),
    (Kind.RULE, "studies[0].note", lambda s: s.update(note="db-clinvar-2026-11-22")),
    (Kind.RULE, "studies[0].stat_significance", lambda s: s.update(stat_significance="nominal")),
    (Kind.RULE, "studies[0].p_value_num", lambda s: s.update(p_value_num=1.5)),
    (Kind.RULE, "studies[0].independent_of_anchor", lambda s: s.update(independent_of_anchor=True)),
])
def test_study_rules(tree: Path, kind: Kind, where: str, change) -> None:
    mutate(tree, lambda r: change(r["studies"][0]))
    assert (kind, where) in failing(check_rows(tree, [MODULE]), row_path(tree))


@pytest.mark.parametrize("absent", ["not_found", "unchecked", "other_claim", "licence_unclear"])
def test_quote_absent_values(tree: Path, absent: str) -> None:
    mutate(tree, lambda r: (r["studies"][0].pop("quote"), r["studies"][0].update(quote_absent=absent)))
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))


def test_significance_label_agrees_with_p_by_the_module_bounds(tree: Path) -> None:
    vocab = vocab_of(tree)
    study = read(row_path(tree))["studies"][0]
    assert study["stat_significance"] == expected_significance(study["p_value_num"], vocab)
    wrong = next(x for x in ("significant", "suggestive", "not_significant", "unknown") if x != study["stat_significance"])
    mutate(tree, lambda r: r["studies"][0].update(stat_significance=wrong))
    assert (Kind.RULE, "studies[0].stat_significance") in failing(check_rows(tree, [MODULE]), row_path(tree))


@pytest.mark.parametrize(("bound", "label"), [("significant", "suggestive"), ("suggestive", "not_significant")])
def test_a_p_value_at_a_bound_is_not_below_it(tree: Path, bound: str, label: str) -> None:
    p = getattr(vocab_of(tree), bound)
    mutate(tree, lambda r: r["studies"][0].update(p_value_num=p, p_value=f"{p:g}", stat_significance=label))
    assert not failing(check_rows(tree, [MODULE]), row_path(tree))
    mutate(tree, lambda r: r["studies"][0].update(p_value_num=p * 0.999, p_value=f"{p * 0.999:g}", stat_significance=label))
    assert (Kind.RULE, "studies[0].stat_significance") in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_a_label_with_no_p_value_is_unverified_not_passed_or_failed(tree: Path) -> None:
    mutate(tree, lambda r: r["studies"][0].pop("p_value_num"))
    findings = check_rows(tree, [MODULE])
    assert not failing(findings, row_path(tree))
    assert (Kind.UNVERIFIED, "studies[0].stat_significance") in {(f.kind, f.where) for f in findings}


# ---- cites against the corpus

def test_cites_to_a_missing_note_and_a_missing_quote(tree: Path) -> None:
    note = read(row_path(tree))["tier"]["cites"][0].split("#")[0]
    mutate(tree, lambda r: r["tier"].update(cites=["pmid-1#q1", f"{note}#q999"]))
    found = {(f.kind, f.detail) for f in check_rows(tree, [MODULE]) if f.path == row_path(tree)}
    assert {(Kind.NO_NOTE, "pmid-1#q1"), (Kind.NO_QUOTE, f"{note}#q999")} <= found


def test_a_malformed_cite(tree: Path) -> None:
    mutate(tree, lambda r: r["tier"].update(cites=["pmid-9603795 q2"]))
    assert (Kind.RULE, "tier.cites") in failing(check_rows(tree, [MODULE]), row_path(tree))


def test_a_cite_into_a_note_that_does_not_parse(tree: Path) -> None:
    key = CITE.match(read(row_path(tree))["tier"]["cites"][0])["note"]
    note = tree / "corpus" / f"{key}.md"
    note.write_text(note.read_text().replace("## Reading 2026-11-29", "## Reading yesterday"))
    assert (Kind.MALFORMED, "tier.cites") in failing(check_rows(tree, [MODULE]), row_path(tree))


# ---- computed: eur_only_evidence, also_in

def test_eur_only_evidence_follows_the_studies_ancestry(tree: Path) -> None:
    rows = sorted((tree / "modules" / MODULE / "rows").glob("*.yaml"))
    got = {f.path: f.detail for f in check_rows(tree, [MODULE]) if f.where == "eur_only_evidence"}
    want = {}
    for p in rows:
        supporting = [s for s in read(p)["studies"] if s["role"] in ("anchor", "replication")]
        if not supporting or any(not s.get("ancestry") for s in supporting):
            want[p] = "unknown"  # nothing supports the row, or a supporting study's ancestry is not written
        else:
            want[p] = "true" if all(s["ancestry"] == ["EUR"] for s in supporting) else "false"
    assert got == want
    first = next(i for i, x in enumerate(read(row_path(tree))["studies"]) if x["role"] in ("anchor", "replication"))
    mutate(tree, lambda r: r["studies"][first].pop("ancestry"))
    assert eur_only_evidence(read(row_path(tree))) == "unknown"
    mutate(tree, lambda r: [x.update(role="null", ancestry=["EUR"]) for x in r["studies"]])
    assert eur_only_evidence(read(row_path(tree))) == "unknown"  # no supporting study


def test_also_in_names_the_other_modules_holding_the_rsid(tree: Path) -> None:
    for other in ("zeta", "alpha"):
        (tree / "modules" / other / "rows").mkdir(parents=True)
        shutil.copy(row_path(tree), row_path(tree, module=other))
    got = {f.path.stem: f.detail for f in check_rows(tree, [MODULE]) if f.where == "also_in"}
    assert got[ROW] == "alpha, zeta"
    assert all(v == "none" for k, v in got.items() if k != ROW)


# ---- the vocabulary

def test_the_vocabulary_shapes_the_curator_writes_read_alike(tree: Path) -> None:
    before = check_rows(tree, [MODULE])
    mutate_vocab(tree, lambda v: v.update(tiers=[t["name"] for t in v["tiers"]]))
    assert [(f.kind, f.path, f.where, f.detail) for f in check_rows(tree, [MODULE])] == \
        [(f.kind, f.path, f.where, f.detail) for f in before]


def test_a_vocabulary_with_both_or_neither_trait_form(tree: Path) -> None:
    mutate_vocab(tree, lambda v: v.update(traits={"cad": "x"}))
    vocab_file = tree / "modules" / MODULE / "vocab.yaml"
    assert (Kind.RULE, "traits") in failing(check_rows(tree, [MODULE]), vocab_file)



@pytest.mark.parametrize("change", [
    lambda v: v["weight_scales"]["log_odds"].pop("compute"),
    lambda v: v["weight_scales"]["log_odds"].update(compute="ln_or"),
    lambda v: v["weight_scales"]["log_odds"].update(compute={"beta_over": 0}),
    lambda v: v["weight_scales"]["log_odds_capped"].update(cap=[3, -3]),
])
def test_a_scale_the_export_cannot_compute_fails_the_row_check(tree: Path, change) -> None:
    weighted(tree)  # weight computation is tested on coronary as it weighed before desk #121
    mutate_vocab(tree, change)
    vocab_file = tree / "modules" / MODULE / "vocab.yaml"
    assert any(f[0] is Kind.RULE and f[1].startswith("weight_scales.")
               for f in failing(check_rows(tree, [MODULE]), vocab_file))


# ---- inputs missing, exit codes through the command line

def test_rows_without_a_vocabulary_is_an_input_missing(tree: Path) -> None:
    (tree / "modules" / MODULE / "vocab.yaml").unlink()
    findings = check_rows(tree)
    assert {f.kind for f in findings} == {Kind.NO_VOCAB}
    result = CliRunner().invoke(app, ["check", "rows", "--root", str(tree)])
    assert result.exit_code == 2, result.output


def test_exit_codes(tree: Path) -> None:
    run = lambda *a: CliRunner().invoke(app, ["check", "rows", "--root", str(tree), *a])  # noqa: E731
    assert run(MODULE).exit_code == 0
    assert run("no_such_module").exit_code == 2
    (tree / "modules" / "empty" / "rows").mkdir(parents=True)
    shutil.copy(tree / "modules" / MODULE / "vocab.yaml", tree / "modules" / "empty" / "vocab.yaml")
    assert run("empty").exit_code == 4  # nothing to check is not a pass
    mutate(tree, lambda r: r.update(verdict="maybe"))
    result = run(MODULE)
    assert result.exit_code == 1 and f"rows/{ROW}.yaml" in result.output


def test_previous_tier_none_holds_only_where_the_seed_gave_no_tier(tree: Path) -> None:
    """A seed line with no tier: flag (all of Big Five's) that curation tiers is re-tiered from none."""
    import csv

    mutate(tree, lambda r: r.update(verdict="re-tiered", verdict_reason="first tier", previous_tier="none"))
    findings = check_rows(tree, [MODULE])
    assert not failing(findings, row_path(tree))  # no seed copied: unverified, a warning, not a pass or a fail
    assert any(f.kind is Kind.UNVERIFIED and f.where == "previous_tier" for f in findings if f.path == row_path(tree))
    shutil.copytree(REPO / "modules" / MODULE / "seed", tree / "modules" / MODULE / "seed")
    seed_path = tree / "modules" / MODULE / "seed" / "variants.csv"
    lines = list(csv.DictReader(seed_path.open(newline="")))
    assert any("tier:" in (x["flags"] or "") for x in lines if x["rsid"] == ROW)  # coronary's seed tiers this rsid
    assert (Kind.RULE, "previous_tier") in failing(check_rows(tree, [MODULE]), row_path(tree))
    for x in lines:
        if x["rsid"] == ROW:
            x["flags"] = "|".join(t for t in x["flags"].split("|") if not t.startswith("tier:"))
    with seed_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lines[0]))
        w.writeheader()
        w.writerows(lines)
    findings = check_rows(tree, [MODULE])
    assert not failing(findings, row_path(tree))
    assert not any(f.where == "previous_tier" for f in findings if f.path == row_path(tree))


def test_added_holds_only_for_an_rsid_the_seed_lacks(tree: Path) -> None:
    """A lead the seed never held is `added`: checked against the seed, unverified with no seed."""
    import csv

    mutate(tree, lambda r: (r.pop("verdict_reason", None), r.update(verdict="added")))
    findings = check_rows(tree, [MODULE])
    assert not failing(findings, row_path(tree))
    assert any(f.kind is Kind.UNVERIFIED and f.where == "verdict" for f in findings if f.path == row_path(tree))
    shutil.copytree(REPO / "modules" / MODULE / "seed", tree / "modules" / MODULE / "seed")
    assert (Kind.RULE, "verdict") in failing(check_rows(tree, [MODULE]), row_path(tree))  # coronary's seed holds it
    seed_path = tree / "modules" / MODULE / "seed" / "variants.csv"
    lines = [x for x in csv.DictReader(seed_path.open(newline="")) if x["rsid"] != ROW]
    with seed_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lines[0]))
        w.writeheader()
        w.writerows(lines)
    findings = check_rows(tree, [MODULE])
    assert not failing(findings, row_path(tree))
    assert not any(f.where == "verdict" for f in findings if f.path == row_path(tree))
    mutate(tree, lambda r: r.update(previous_tier="none"))
    assert (Kind.RULE, "previous_tier") in failing(check_rows(tree, [MODULE]), row_path(tree))


def _numbers_in_text(row: dict) -> tuple[float, str, float, float]:
    """The row's own values, read from the fixture: a study's p, the row's effect allele and beta, an OR."""
    p = next(s["p_value_num"] for s in row["studies"] if s.get("p_value_num") is not None)
    beta = next((e for e in [row["effect"], *row["studies"]] if e.get("effect_measure") == "beta"), None)
    odds = next((e for e in [row["effect"], *row["studies"]] if e.get("effect_measure") == "OR"), None)
    return p, (beta or {}).get("effect_allele"), (beta or {}).get("effect_size"), (odds or {}).get("effect_size")


@pytest.mark.parametrize("rsid", [ROW, "rs12641981"])
def test_a_number_a_genotype_text_prints_must_be_one_the_row_carries(tree: Path, rsid: str) -> None:
    """Anton, 2026-12-13: "do we know that numbers from paper or you make it up out of nowhere?" A p-value, a signed
    per-copy beta or an odds ratio printed in a genotype's text is held against the row's own fields."""
    row = read(row_path(tree, rsid))
    p, allele, beta, odds = _numbers_in_text(row)
    other = next(a for a in "ACGT" if a != allele) if allele else None
    right = [f"P = {p:.2g}"]
    wrong = [f"P = {p * 1000:.2g}"]
    if beta is not None:
        right += [f"{beta:+.3f} per {allele} copy", f"{-beta:+.3f} per {other} copy"]
        wrong += [f"{-beta:+.3f} per {allele} copy", f"{beta * 3:+.3f} per {allele} copy"]
    if odds is not None:
        right += [f"OR {odds:.2f}", f"OR {1 / odds:.2f}"]
        wrong += [f"OR {odds + 0.5:.2f}"]
    where = "genotypes[0].conclusion"

    def with_text(text: str):
        def change(d: dict) -> None:
            d["genotypes"][0]["conclusion"] = d["genotypes"][0]["conclusion"] + " " + text
        return change

    for text in right:
        mutate(tree, with_text(text), rsid)
        assert (Kind.RULE, where) not in failing(check_rows(tree, [MODULE]), row_path(tree, rsid)), text
        write(row_path(tree, rsid), row)
    for text in wrong:
        mutate(tree, with_text(text), rsid)
        assert (Kind.RULE, where) in failing(check_rows(tree, [MODULE]), row_path(tree, rsid)), text
        write(row_path(tree, rsid), row)


@pytest.mark.parametrize("rsid", [ROW, "rs12641981"])
def test_a_headline_counts_copies_of_the_rows_effect_allele_only(tree: Path, rsid: str) -> None:
    """The model-reviewer, 2026-12-13, of Big Five 3.2.0's reports: Result counted "two A" beside a bold G in Copies.
    A headline counts copies of the row's effect allele, the one the report bolds; a count of another allele fails."""
    from just_dna_curation.check import row_effect_allele
    row = read(row_path(tree, rsid))
    allele = row_effect_allele(row)
    assert allele is not None
    other = next(a for a in "ACGT" if a != allele)
    where = "genotypes[0].phenotype"
    for headline, fails in ((f"{allele} copies: 1", False), (f"{other} copies: 1", True), (f"{other} copy: 1", True)):
        mutate(tree, lambda d, h=headline: d["genotypes"][0].__setitem__("phenotype", h), rsid)
        assert ((Kind.RULE, where) in failing(check_rows(tree, [MODULE]), row_path(tree, rsid))) is fails, headline
        write(row_path(tree, rsid), row)


def test_a_text_saying_per_copy_needs_a_per_copy_model_on_the_row(tree: Path) -> None:
    """model-reviewer, 2026-12-14: Sleep and coronary printed "/copy" beside papers that state no additive model.
    A headline or conclusion saying per copy fails unless the row's effect (or its anchor) names a per-copy unit."""
    from just_dna_curation.check import PER_COPY_KIND

    def flagged() -> bool:
        return any(f.kind is PER_COPY_KIND and f.where == where and "per copy" in f.detail
                   for f in check_rows(tree, [MODULE]) if f.path == row_path(tree, ROW))

    row = read(row_path(tree, ROW))  # a carrier row: its unit says carriers against non-carriers, not per copy
    where = "genotypes[0].phenotype"

    def headline(text: str):
        def change(d: dict) -> None:
            d["genotypes"][0]["phenotype"] = text
        return change

    mutate(tree, headline("Coronary disease: carrier (7.00× odds)"))
    assert not flagged()
    for text in ("Coronary disease: 1 A (7.00× odds/copy)", "Coronary disease: 1 A (7.00 each)"):
        mutate(tree, headline(text))
        assert flagged(), text
    write(row_path(tree, ROW), row)

    def negated_unit(d: dict) -> None:
        d["effect"]["effect_unit"] = "odds ratio of the effect allele; per copy not stated (pmid-9603795#q2)"
        d["genotypes"][0]["phenotype"] = "Coronary disease: 1 A (7.00× odds/copy)"
    mutate(tree, negated_unit)
    assert flagged(), "a unit saying per copy is not stated states no per-copy model"
    mutate(tree, lambda d: d["effect"].__setitem__("effect_unit", "odds ratio per copy of the effect allele (assumed)"))
    assert flagged(), "an assumed model is not a stated one (just-dna-lite's guard, ca44850)"
    write(row_path(tree, ROW), row)

    def unknown_model(d: dict) -> None:
        d["effect"]["effect_model"] = "unknown"
        d["effect"]["effect_unit"] = "odds ratio per copy of the effect allele (pmid-9603795#q2)"
        d["genotypes"][0]["phenotype"] = "Coronary disease: 1 A (7.00× odds/copy)"
    mutate(tree, unknown_model)
    assert flagged(), "effect_model unknown: no text may say per copy, whatever the unit"
    assert (Kind.VOCAB, "effect.effect_model") not in failing(check_rows(tree, [MODULE]), row_path(tree, ROW))
    write(row_path(tree, ROW), row)

    def doubt_elsewhere(d: dict) -> None:  # Big Five's unit: the doubt is about the scale, not the model
        d["effect"]["effect_model"] = "per_allele"
        d["effect"]["effect_unit"] = "odds ratio per copy of the effect allele; the scale is not stated (pmid-9603795#q2)"
        d["genotypes"][0]["phenotype"] = "Coronary disease: 1 A (7.00× odds/copy)"
    mutate(tree, doubt_elsewhere)
    assert not flagged(), "a doubt in another clause leaves the per-copy model stated"
    write(row_path(tree, ROW), row)

    def per_copy_unit(d: dict) -> None:
        d["effect"]["effect_unit"] = "odds ratio per copy of the effect allele (pmid-9603795#q2)"
        d["genotypes"][0]["phenotype"] = "Coronary disease: 1 A (7.00× odds/copy)"
    mutate(tree, per_copy_unit)
    assert not flagged()
    write(row_path(tree, ROW), row)


def test_a_studys_p_value_and_its_number_must_agree_as_the_compiler_requires(tree: Path) -> None:
    """The strict compile refused skin_looks 0.2.2 on "2.8e-10" beside 2.844e-10 (module seat, 2026-12-14): the check
    holds p_value against p_value_num within 1 %, as just-dna-compiler does, so it fails here first."""
    row = read(row_path(tree, ROW))
    i = next(i for i, s in enumerate(row["studies"]) if s.get("p_value_num") is not None and s.get("p_value"))
    where = f"studies[{i}].p_value_num"
    p = float(row["studies"][i]["p_value_num"])

    def with_num(value: float):
        def change(d: dict) -> None:
            d["studies"][i]["p_value_num"] = value
        return change

    mutate(tree, with_num(p * 1.005))
    assert (Kind.RULE, where) not in failing(check_rows(tree, [MODULE]), row_path(tree, ROW))
    mutate(tree, with_num(p * 1.02))
    assert (Kind.RULE, where) in failing(check_rows(tree, [MODULE]), row_path(tree, ROW))
    write(row_path(tree, ROW), row)


def test_a_legacy_row_without_an_effect_takes_the_model_of_the_study_its_text_prints(tree: Path) -> None:
    """The curator, 2026-12-14: coronary's legacy rows have no effect block; the odds ratio a headline prints comes from
    one of the row's studies, so that study's effect_unit is what states the model, and no other study's."""
    from just_dna_curation.check import PER_COPY_KIND

    rsid = next(p.stem for p in sorted((tree / "modules" / MODULE / "rows").glob("*.yaml"))
                if "effect" not in read(p) and sum(1 for s in read(p).get("studies") or []
                                                   if s.get("effect_measure") == "OR" and s.get("effect_size")) >= 2)
    row = read(row_path(tree, rsid))
    ors = [(i, float(s["effect_size"])) for i, s in enumerate(row["studies"])
           if s.get("effect_measure") == "OR" and s.get("effect_size")]
    (i, size), (j, other) = ors[0], next(x for x in ors[1:] if f"{x[1]:.2f}" != f"{ors[0][1]:.2f}")
    where = "genotypes[1].phenotype"

    def flagged() -> bool:
        return any(f.kind is PER_COPY_KIND and f.where == where and "per copy" in f.detail
                   for f in check_rows(tree, [MODULE]) if f.path == row_path(tree, rsid))

    def setup(unit_on: int | None):
        def change(d: dict) -> None:
            for s in d["studies"]:
                s.pop("effect_unit", None)
            if unit_on is not None:
                d["studies"][unit_on]["effect_unit"] = "odds ratio per copy of the effect allele"
            d["genotypes"][1]["phenotype"] = f"Higher odds: 1 A ({size:.2f}× odds/copy)"
        return change

    mutate(tree, setup(None), rsid)
    assert flagged()
    mutate(tree, setup(j), rsid)  # another study's model does not stand for the printed OR
    assert flagged()
    mutate(tree, setup(i), rsid)
    assert not flagged()

    def conclusion_only(d: dict) -> None:  # the number in the headline, "each copy" in the conclusion
        d["genotypes"][1]["conclusion"] = "Each copy raised the odds a little in the study."
    mutate(tree, conclusion_only, rsid)
    assert not any(f.kind is PER_COPY_KIND and f.where == "genotypes[1].conclusion"
                   for f in check_rows(tree, [MODULE]) if f.path == row_path(tree, rsid))
    write(row_path(tree, rsid), row)


def test_a_study_naming_another_paper_or_an_unlabelled_conditional_analysis_is_flagged_for_review(tree: Path) -> None:
    """model-reviewer, 2026-12-14: production coronary cited other papers in its study design text (46 rows), and
    Aragam's COJO lines give an OR and a P without saying which analysis each is from. Both are review flags."""
    row = read(row_path(tree))
    i = next(i for i, s in enumerate(row["studies"]) if str(s.get("note", "")).startswith("pmid-"))
    own = row["studies"][i]["note"][5:]
    where = f"studies[{i}].statistical_test"

    def flags() -> list[str]:
        return [f.detail for f in check_rows(tree, [MODULE])
                if f.path == row_path(tree) and f.where == where and f.kind is Kind.UNVERIFIED]

    def test_text(text: str):
        def change(d: dict) -> None:
            d["studies"][i]["statistical_test"] = text
        return change

    mutate(tree, test_text(f"Table 2 (PMID {own})"))
    assert flags() == []
    mutate(tree, test_text("Table 2 [PMID 29263402]"))
    assert any("names PMID 29263402" in d for d in flags())
    mutate(tree, test_text("GCTA-COJO conditionally independent signal"))
    assert any("conditional analysis" in d for d in flags())
    mutate(tree, test_text("GCTA-COJO: joint OR and P from the conditional model; marginal values in Table 2"))
    assert not any("conditional analysis" in d for d in flags())
    write(row_path(tree), row)


def test_a_seed_study_line_labelled_by_a_vocabulary_text_fix_is_not_flagged(tree: Path) -> None:
    """The coronary seed's Aragam lines name GCTA-COJO without saying which analysis their OR and P are from; a
    statistical_test fix in vocab.yaml that names the analysis clears the flag, as the export writes the line."""
    def cojo() -> set[str]:
        return {f.where for f in check_rows(tree, [MODULE])
                if f.kind is Kind.UNVERIFIED and "conditional analysis" in f.detail and f.path.name == "studies.csv"}

    shutil.copytree(REPO / "modules" / MODULE / "seed", tree / "modules" / MODULE / "seed")
    mutate_vocab(tree, lambda v: v.update(seed_text_fixes=[f for f in v.get("seed_text_fixes") or []
                                                           if f["field"] != "statistical_test"]))
    flagged = cojo()
    assert flagged
    one = sorted(flagged)[0].split()[-1]
    fix = {"field": "statistical_test", "from": "GCTA-COJO", "to": "GCTA-COJO (marginal estimate)", "reason": "test"}
    mutate_vocab(tree, lambda v: v["seed_text_fixes"].append({**fix, "rsids": [one]}))
    assert cojo() == {w for w in flagged if w.split()[-1] != one}
    mutate_vocab(tree, lambda v: v["seed_text_fixes"].__setitem__(-1, fix))
    assert cojo() == set()


def test_a_heritability_entry_is_read_when_whole_and_refused_otherwise(tmp_path: Path) -> None:
    """vocab.yaml `heritability` (Anton, 2026-12-16: the user must know how heritable each trait is): a trait, a kind,
    a share from 0 to 1 or a range, and the quotes stating it; anything else is a rule failure."""
    from just_dna_curation.check import load_vocab
    vocab = yaml.safe_load((REPO / "modules" / "coronary" / "vocab.yaml").read_text())
    good = {"trait": "coronary artery disease", "kind": "twin", "value": "0.40–0.60", "cites": ["pmid-25985137#q1"]}
    bad = [{**good, "kind": "guess"}, {**good, "value": "high"}, {**good, "value": "1.4"}, {**good, "cites": []},
           {k: v for k, v in good.items() if k != "trait"}, {**good, "extra": 1}]
    vocab["heritability"] = [good, *bad]
    path = tmp_path / "vocab.yaml"
    path.write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    loaded, findings = load_vocab(path, "coronary")
    assert loaded is not None and loaded.heritability == [good]
    assert sorted({f.where.split(".")[0] for f in findings if f.kind is Kind.RULE and f.where.startswith("heritability[")}) == \
        [f"heritability[{i}]" for i in range(1, len(bad) + 1)]


def test_a_heritability_value_must_be_printed_in_a_quote_it_cites(tree: Path) -> None:
    """The scout, 650677176: quotes cut at a decimal point ("h2 = 0.") passed check quotes, being verbatim. The value
    of each entry is found among the numbers of its quotes, as a share or a percentage; changed, it fails."""
    sleep = "sleep_rhythm_quirks"
    shutil.copytree(REPO / "modules" / sleep / "rows", tree / "modules" / sleep / "rows")
    path = tree / "modules" / sleep / "vocab.yaml"
    shutil.copy(REPO / "modules" / sleep / "vocab.yaml", path)
    where = lambda: sorted(f.where for f in check_rows(tree, [sleep]) if f.where.startswith("heritability["))
    assert where() == []
    vocab = yaml.safe_load(path.read_text())
    entry = vocab["heritability"][0]
    entry["value"] = f"{float(entry['value']) + 0.01:.2f}"
    path.write_text(yaml.safe_dump(vocab, sort_keys=False, allow_unicode=True))
    assert where() == ["heritability[0].value"]


def test_a_middle_dot_in_a_quote_reads_as_a_decimal_point(tree: Path) -> None:
    """The curator, 654058534: the Lancet journals print a decimal point as a middle dot, so Patel 2022's own
    "0·8%" was read as 0 and 8 and a right heritability value failed. A dot between two digits is a point."""
    sleep = "sleep_rhythm_quirks"
    shutil.copytree(REPO / "modules" / sleep / "rows", tree / "modules" / sleep / "rows")
    path = tree / "modules" / sleep / "vocab.yaml"
    shutil.copy(REPO / "modules" / sleep / "vocab.yaml", path)
    where = lambda: sorted(f.where for f in check_rows(tree, [sleep]) if f.where.startswith("heritability["))
    assert where() == []
    vocab = yaml.safe_load(path.read_text())
    k, entry = next((k, h) for k, h in enumerate(vocab["heritability"])
                    if "." in f"{float(str(h['value']).split('–')[0]) * 100:g}")
    printed = f"{float(str(entry['value']).split('–')[0]) * 100:g}"
    note = tree / "corpus" / f"{str(entry['cites'][0]).partition('#')[0]}.md"
    text = note.read_text(encoding="utf-8")
    assert printed in text, f"the fixture no longer prints {printed}"
    note.write_text(text.replace(printed, printed.replace(".", "·")), encoding="utf-8")
    assert where() == [], f"the middle dot in entry {k} was not read as a decimal point"


def test_every_report_section_names_its_heritability_or_says_why_not(tmp_path: Path) -> None:
    """Anton, 2026-12-20: "You give odd ratios, but odd ratios on which heretability?". Each group (a report section) is
    named by a heritability entry's `groups`, or `heritability_unknown` says why not; a name that is no group, or a
    group given both, fails too."""
    from just_dna_curation.check import load_vocab
    vocab = yaml.safe_load((REPO / "modules" / "lipidmetabolism" / "vocab.yaml").read_text())
    groups = sorted(vocab["groups"])
    path = tmp_path / "vocab.yaml"

    def missing(v: dict) -> list[str]:
        path.write_text(yaml.safe_dump(v, sort_keys=False, allow_unicode=True))
        _, findings = load_vocab(path, "lipidmetabolism")
        return sorted(f.where for f in findings if f.kind is Kind.RULE and "heritab" in f.where)

    entry = {**vocab["heritability"][0]}
    entry.pop("groups", None)
    vocab["heritability"] = [entry]
    vocab.pop("heritability_unknown", None)
    assert missing(vocab) == [f"heritability.{g}" for g in groups]
    first, rest = groups[0], groups[1:]
    vocab["heritability"] = [{**entry, "groups": [first]}]
    vocab["heritability_unknown"] = {g: "no twin or SNP estimate found" for g in rest}
    assert missing(vocab) == []
    vocab["heritability_unknown"][first] = "contradicts the entry"
    assert missing(vocab) == [f"heritability_unknown.{first}"]
    del vocab["heritability_unknown"][first]
    vocab["heritability"][0]["groups"] = [first, "no_such_group"]
    assert missing(vocab) == ["heritability[0].groups"]
    vocab["heritability"][0]["groups"] = [first]
    vocab["heritability_unknown"][rest[0]] = " "
    assert "heritability_unknown" in missing(vocab)


def test_a_headline_naming_or_or_hr_fails(tree: Path) -> None:
    """Anton, 2026-12-20: "OR 4.22 as reported ... do you fucking really think that users understand what OR acronym is".
    A headline writes the multiple ("4.22× odds"); "OR" or "HR" as a word fails, "odds" and "risk" pass."""
    row = read(row_path(tree, ROW))
    where = "genotypes[0].phenotype"

    def acronym() -> bool:
        return any(f.kind is Kind.RULE and f.where == where and "names OR or HR" in f.detail
                   for f in check_rows(tree, [MODULE]) if f.path == row_path(tree, ROW))

    for text, fails in (("Coronary disease: carrier (OR 7.00)", True), ("Coronary disease: carrier (HR 7.00)", True),
                        ("Coronary disease: carrier (7.00× odds)", False), ("Higher risk: carrier", False)):
        mutate(tree, lambda d, t=text: d["genotypes"][0].__setitem__("phenotype", t))
        assert acronym() is fails, text
    write(row_path(tree, ROW), row)


def test_a_headline_on_a_carried_effect_allele_prints_the_measured_value(tree: Path) -> None:
    """Anton, 2026-12-13, of coronary 2.3.8: "in short description we want some real signal". A genotype that carries
    the effect allele, on a row with a measured effect, fails when its headline prints no value. Settled on desk
    https://github.com/longevity-genie/desk/issues/227 (RM16): odds and everyday units only, never a standard
    deviation asked back, and a genotype the study could not estimate says so instead."""
    from just_dna_curation.check import HEADLINE_VALUE_KIND
    row = read(row_path(tree, ROW))  # coronary rs5742904: odds 7.0 for carriers of T
    allele = row["effect"]["effect_allele"]
    carrier = next(i for i, g in enumerate(row["genotypes"]) if g["genotype"].split("/").count(allele) == 1)
    absent = next(i for i, g in enumerate(row["genotypes"]) if allele not in g["genotype"].split("/"))

    def flagged(i: int) -> bool:
        where = f"genotypes[{i}].phenotype"
        return any(f.kind is HEADLINE_VALUE_KIND and f.where == where and "prints no value" in f.detail
                   for f in check_rows(tree, [MODULE]) if f.path == row_path(tree, ROW))

    def headline(i: int, text: str):
        def change(d: dict) -> None:
            d["genotypes"][i]["phenotype"] = text
        return change

    assert not flagged(carrier), "the row as curated prints its odds"
    mutate(tree, headline(carrier, "Slightly higher coronary risk"))
    assert flagged(carrier), "the headline Anton rejected: a carried effect allele and no number"
    mutate(tree, headline(carrier, "Higher odds: carrier, 7.00×"))
    assert not flagged(carrier)
    mutate(tree, headline(carrier, "Higher odds: effect unknown"))
    assert not flagged(carrier), "a genotype with no estimate says so; no number is asked for"
    write(row_path(tree, ROW), row)

    mutate(tree, headline(absent, "Coronary disease: no change"))
    assert not flagged(absent), "a genotype carrying no copy of the effect allele is asked for no value"
    write(row_path(tree, ROW), row)

    def as_beta(unit: str):
        def change(d: dict) -> None:
            d["effect"].update(effect_measure="beta", effect_size=0.21, effect_unit=f"{unit} per copy (pmid-9603795#q2)")
            d["genotypes"][carrier]["phenotype"] = "Higher cholesterol: carrier"
        return change

    def with_unit(unit: str):
        def change(d: dict) -> None:
            d["headline"] = {"coronary_artery_disease": {"name": "Cholesterol", "unit": unit,
                                                         "higher": "Higher cholesterol", "lower": "Lower cholesterol"}}
        return change

    mutate(tree, as_beta("mg/dL"))
    mutate_vocab(tree, with_unit("mg/dL"))
    assert flagged(carrier), "a unit a reader can picture: the headline prints the effect"
    mutate_vocab(tree, with_unit("SD"))
    assert not flagged(carrier), "a coefficient in standard deviations gives the direction in words (desk 227)"
    mutate_vocab(tree, with_unit(""))
    assert not flagged(carrier), "no unit at all is no unit a reader can picture"


def test_a_row_whose_flag_says_the_value_cannot_be_split_per_genotype_is_asked_for_none(tree: Path) -> None:
    """The rule above reads a field, not the prose. eyes_ears and gut_liver_teeth headline every genotype without a
    value because the strand is unconfirmed, and skin_looks' MC1R rows because one copy does not do a copy's share;
    both say so in `flags`, so no value is asked of them (sweep of every module, 2026-12-22, RM16)."""
    from just_dna_curation.check import HEADLINE_VALUE_KIND, NO_VALUE_PER_GENOTYPE
    row = read(row_path(tree, ROW))
    allele = row["effect"]["effect_allele"]
    carrier = next(i for i, g in enumerate(row["genotypes"]) if g["genotype"].split("/").count(allele) == 1)
    where = f"genotypes[{carrier}].phenotype"

    def flagged() -> bool:
        return any(f.kind is HEADLINE_VALUE_KIND and f.where == where and "prints no value" in f.detail
                   for f in check_rows(tree, [MODULE]) if f.path == row_path(tree, ROW))

    def with_flag(token: str | None):
        def change(d: dict) -> None:
            d["genotypes"][carrier]["phenotype"] = "Coronary disease: carrier"
            d["flags"] = [{"token": token}] if token else []
        return change

    mutate(tree, with_flag(None))
    assert flagged(), "no flag: the value is asked for"
    for token in sorted(NO_VALUE_PER_GENOTYPE):
        mutate(tree, with_flag(token))
        assert not flagged(), token
    mutate(tree, with_flag("weak_evidence"))
    assert flagged(), "weak evidence is still a measured effect, and the headline prints it"
    write(row_path(tree, ROW), row)


def _mirror(a: str, b: str, same: tuple[str, str], one: tuple[str, str], flag: str = "strand_unconfirmed") -> list[tuple[str, str]]:
    """(genotype, field) refused in a row of these two letters, `same` and `one` each (state, headline)."""
    from just_dna_curation.check import mirror_letter_problems
    pairs = [(f"{a}/{a}", *same), (f"{a}/{b}", *one), (f"{b}/{b}", *same)]
    row = {"flags": [{"token": flag}], "genotypes": [{"genotype": g} for g, _, _ in pairs]}
    return [(g, field) for g, state, head in pairs for field, _ in mirror_letter_problems(head, state, row, g)]


UNKNOWN_VERSION, ONE_COPY = ("neutral", "Blood fat: cannot be matched"), ("risk", "More blood fat: 1 C")


def test_two_of_the_same_letter_at_a_mirror_spot_name_no_version() -> None:
    assert _mirror("C", "G", UNKNOWN_VERSION, ONE_COPY) == []
    assert _mirror("A", "T", ("neutral", "Glaucoma: strand unresolved"), ONE_COPY) == []
    # the shapes the review found: bodybuilding's count and direction, bones' state under "cannot be matched"
    assert _mirror("C", "G", ("neutral", "Lean mass: 0 G copies"), ONE_COPY) == [("C/C", "phenotype"), ("G/G", "phenotype")]
    assert _mirror("C", "G", ("neutral", "Higher lean mass: 2 G"), ONE_COPY) == [("C/C", "phenotype"), ("G/G", "phenotype")]
    assert _mirror("A", "T", ("protective", "Migraine: cannot be matched"), ONE_COPY) == [("A/A", "state"), ("T/T", "state")]


def test_a_pair_that_reads_differently_on_each_strand_or_has_no_flag_is_left_alone() -> None:
    claims = ("risk", "Higher lean mass: 2 G")
    assert _mirror("A", "G", claims, ONE_COPY) == []
    assert _mirror("C", "G", claims, ONE_COPY, flag="weak_evidence") == []


def test_check_rows_refuses_a_version_named_at_a_mirror_spot(tree: Path) -> None:
    def change(d: dict) -> None:
        d["flags"] = [{"token": "strand_unconfirmed"}]
        for g, gt in zip(d["genotypes"], ("C/C", "C/G", "G/G")):
            g.update(genotype=gt, state="risk", phenotype="Higher coronary risk: 2 G")
    mutate(tree, change)
    found = {(f.where, f.kind) for f in check_rows(tree, [MODULE]) if "mirror-letter" in f.detail}
    assert found == {(f"genotypes[{i}].{field}", Kind.RULE) for i in (0, 2) for field in ("state", "phenotype")}


def test_a_headline_and_the_result_under_it_agree() -> None:
    from just_dna_curation.check import headline_result_problems
    sized = {"effect": {"effect_size": 0.943}}
    assert "marked risk" in headline_result_problems("Lower odds: 1 C, 0.943×/copy", "risk", sized)[0]         # rs964184
    assert "marked protective" in headline_result_problems("Higher odds: 1 C, 1.09×/copy", "protective", sized)[0]  # rs1746048
    assert "marked protective" in headline_result_problems("Higher glaucoma odds: 1 C", "protective", sized)[0]
    for headline, state in (("Lower odds: 1 C, 0.943×/copy", "protective"), ("Higher odds: 1 G, 1.06×/copy", "risk"),
                            ("Higher odds: 1 C, 1.09×/copy", "neutral"), ("More blood fat: 1 C", "risk")):
        assert headline_result_problems(headline, state, sized) == [], (headline, state)


def test_a_figure_in_a_headline_needs_a_size_in_the_row() -> None:
    from just_dna_curation.check import headline_result_problems
    for empty in ({}, {"effect": None}, {"effect": {"effect_size": ""}}, {"effect": {"effect_size": None}}):
        assert "effect_size is empty" in headline_result_problems("Higher odds: 1 T, 1.08×/copy", "risk", empty)[0]
        assert headline_result_problems("Coronary disease: 1 T", "risk", empty) == []


def test_check_rows_refuses_a_headline_against_its_result(tree: Path) -> None:
    def change(d: dict) -> None:
        d["genotypes"][0].update(state="protective", phenotype="Higher odds: 1.08× odds/copy")
    mutate(tree, change)
    assert any(f.where == "genotypes[0].phenotype" and f.kind is Kind.RULE and "marked protective" in f.detail
               for f in check_rows(tree, [MODULE]))


def test_each_copy_may_rest_on_a_database_record_the_tier_cites(tmp_path: Path) -> None:
    """The curator, 2026-12-25: brain_ageing's 13 epilepsy rows keep no effect entry, because the scan prints no size and
    a database record cannot be a study line; their figure is FinnGen's, per copy. The text may say "each copy" where
    the record the tier cites gives its figure per allele, and nowhere else."""
    from just_dna_curation.check import PER_COPY_KIND

    module, rsid = "brain_ageing", "rs11191156"
    (tmp_path / "modules").mkdir()
    shutil.copytree(REPO / "modules" / module / "rows", tmp_path / "modules" / module / "rows")
    shutil.copy(REPO / "modules" / module / "vocab.yaml", tmp_path / "modules" / module / "vocab.yaml")
    shutil.copytree(REPO / "corpus", tmp_path / "corpus")
    path = row_path(tmp_path, rsid, module)
    row = read(path)
    # the row's own text says "each copy" since 2026-12-25; the test starts from the wording without it
    plain = row["genotypes"][0]["conclusion"].replace("each copy of the A version went with", "the A version went with")
    assert "each copy" not in plain
    row["genotypes"][0]["conclusion"] = plain
    write(path, row)
    assert "effect" not in row and any(c.startswith("db-finngen-r12#") for c in row["tier"]["cites"])
    record = next(c for c in row["tier"]["cites"] if c.startswith("db-"))

    def flagged() -> bool:
        return any(f.kind is PER_COPY_KIND and f.where == "genotypes[0].conclusion"
                   for f in check_rows(tmp_path, [module]) if f.path == path)

    def write_text(cites: list[str]) -> None:
        changed = read(path)
        changed["genotypes"][0]["conclusion"] = row["genotypes"][0]["conclusion"].replace(
            "the A version went with", "each copy of the A version went with")
        changed["tier"]["cites"] = cites
        write(path, changed)

    assert "each copy" not in row["genotypes"][0]["conclusion"] and not flagged()
    write_text(row["tier"]["cites"])
    assert "each copy" in read(path)["genotypes"][0]["conclusion"]
    assert not flagged(), "the cited FinnGen record gives its beta per allele"
    write_text([c for c in row["tier"]["cites"] if not c.startswith("db-")])
    assert flagged(), "no database record cited: nothing states a per-copy figure"
    write_text(row["tier"]["cites"])
    note = tmp_path / "corpus" / "db-finngen-r12.md"
    qid = record.split("#")[1]
    lines = note.read_text(encoding="utf-8").splitlines()
    at = next(i for i, line in enumerate(lines) if line.startswith(f"> [{qid}]"))
    assert "per alt allele" in lines[at]
    lines[at] = lines[at].replace("per alt allele", "")
    note.write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert flagged(), "a record that does not say per allele states no per-copy figure"
