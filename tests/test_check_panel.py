"""`check_panel` (RM29): a star-allele panel checked against its own files, with no build. The fixture is the real
CYP2C19 panel, copied into a temporary module and mutated per test; every expected value is read from the copy."""

from __future__ import annotations

import csv
import shutil
from pathlib import Path

import pytest
import yaml

from just_dna_curation.check import Kind, check_panel

REPO = Path(__file__).resolve().parent.parent
PANEL = REPO / "modules" / "drug_response" / "panels" / "cyp2c19"
MODULE = "panel_module"


@pytest.fixture()
def folder(tmp_path: Path) -> Path:
    m = tmp_path / "modules" / MODULE
    (m / "seed").mkdir(parents=True)
    (m / "spec").mkdir()
    for t in ("diplotypes.csv", "haplotypes.csv"):
        shutil.copy(PANEL / t, m / "seed" / t)
    shutil.copy(PANEL / "resolution.csv", m / "spec" / "resolution.csv")
    return m


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def write(path: Path, header: list[str], lines: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=header)
        w.writeheader()
        w.writerows(lines)


def found(folder: Path, kind: Kind) -> dict[str, str]:
    return {f.where: f.detail for f in check_panel(folder, MODULE) if f.kind is kind}


def test_the_real_panel_defines_every_allele_its_pairs_name(folder: Path) -> None:
    assert found(folder, Kind.RULE) == {}
    placeable = found(folder, Kind.COMPUTED)["CYP2C19 placeable"]
    defined = {r["haplotype_name"] for r in rows(folder / "seed" / "haplotypes.csv")}
    assert placeable.startswith(f"{len(defined)} of {len(defined)} alleles")  # every site resolves in this panel


def test_an_allele_no_haplotype_line_defines_is_named_with_its_line_count(folder: Path) -> None:
    hap = folder / "seed" / "haplotypes.csv"
    lines = rows(hap)
    gone = lines[-1]["haplotype_name"]
    kept = [r for r in lines if r["haplotype_name"] != gone]
    write(hap, list(lines[0]), kept)
    naming = sum((r["haplotype_a"] == gone) + (r["haplotype_b"] == gone)
                 for r in rows(folder / "seed" / "diplotypes.csv"))
    detail = found(folder, Kind.RULE)[f"CYP2C19 {gone}"]
    assert f"named by {naming} line(s)" in detail and "never be matched" in detail


def test_a_site_with_no_reference_base_costs_the_alleles_that_do_not_name_it(folder: Path) -> None:
    res = folder / "spec" / "resolution.csv"
    lines = rows(res)
    blanked = lines[0]["rsid"]
    for r in lines:
        if r["rsid"] == blanked:
            r["ref"] = ""
    write(res, list(lines[0]), lines)
    warned = found(folder, Kind.UNVERIFIED)["CYP2C19 reference bases"]
    assert warned.startswith("1 of") and blanked in warned

    hap = rows(folder / "seed" / "haplotypes.csv")
    names = {r["haplotype_name"] for r in hap}
    still = {n for n in names if blanked in {r["rsid"] for r in hap if r["haplotype_name"] == n}}
    assert found(folder, Kind.COMPUTED)["CYP2C19 placeable"].startswith(f"{len(still)} of {len(names)} alleles")
    assert len(still) < len(names)  # the fixture's point: one unresolved site costs every allele that omits it


def test_an_allele_defined_and_never_paired_is_reported_as_information(folder: Path) -> None:
    dip = folder / "seed" / "diplotypes.csv"
    lines = rows(dip)
    dropped = lines[0]["haplotype_b"]
    kept = [r for r in lines if dropped not in (r["haplotype_a"], r["haplotype_b"])]
    assert kept and len(kept) < len(lines)
    write(dip, list(lines[0]), kept)
    assert dropped in found(folder, Kind.COMPUTED)["defined and never paired"]


def test_a_module_with_no_panel_tables_is_not_checked(tmp_path: Path) -> None:
    (tmp_path / "seed").mkdir(parents=True)
    assert check_panel(tmp_path, MODULE) == []


def test_the_spec_tables_are_read_when_the_seed_has_none(folder: Path) -> None:
    for t in ("diplotypes.csv", "haplotypes.csv"):
        shutil.move(folder / "seed" / t, folder / "spec" / t)
    assert "CYP2C19 placeable" in found(folder, Kind.COMPUTED)


# ---- panel_additions/: a definition the pulled panel never carried

def add_definition(folder: Path, name: str, sources: bool = True) -> dict[str, str]:
    """One haplotype line for `name`, copied from an existing allele's line so every column is real."""
    hap = rows(folder / "seed" / "haplotypes.csv")
    line = {**hap[0], "haplotype_name": name}
    (folder / "panel_additions").mkdir(exist_ok=True)
    write(folder / "panel_additions" / "haplotypes.csv", list(hap[0]), [line])
    if sources:
        (folder / "panel_additions" / "SOURCES.md").write_text(
            f"# Added definitions\n\n- `{name}`: CPIC's own definition for the panel's gene.\n", encoding="utf-8")
    return line


def test_an_added_definition_answers_the_undefined_allele_failure(folder: Path) -> None:
    hap = folder / "seed" / "haplotypes.csv"
    lines = rows(hap)
    gone = lines[-1]["haplotype_name"]
    write(hap, list(lines[0]), [r for r in lines if r["haplotype_name"] != gone])
    assert f"CYP2C19 {gone}" in found(folder, Kind.RULE)  # undefined before
    add_definition(folder, gone)
    assert found(folder, Kind.RULE) == {}  # and defined after, from panel_additions alone


def test_an_addition_no_sources_file_names_fails(folder: Path) -> None:
    add_definition(folder, "*99", sources=False)
    assert "CYP2C19 *99" in found(folder, Kind.MISSING)
    (folder / "panel_additions" / "SOURCES.md").write_text("# Added definitions\n\nnothing yet\n", encoding="utf-8")
    assert "an authored definition says where it comes from" in found(folder, Kind.RULE)["CYP2C19 *99"]


def test_the_placeable_line_prints_without_verbose(folder: Path, tmp_path: Path) -> None:
    """RM29's number is why check rows reads a panel; a line that needs -v is a line that gets missed (653496266)."""
    from typer.testing import CliRunner
    from just_dna_curation.cli import app
    shutil.copy(REPO / "modules" / "drug_response" / "vocab.yaml", folder / "vocab.yaml")
    shutil.copytree(REPO / "corpus", tmp_path / "corpus")
    plain = CliRunner().invoke(app, ["check", "rows", MODULE, "--root", str(tmp_path)])
    wordy = CliRunner().invoke(app, ["check", "rows", MODULE, "--root", str(tmp_path), "-v"])
    assert "CYP2C19 placeable" in plain.output, plain.output
    assert plain.output.count("placeable") == wordy.output.count("placeable")  # said once either way


# ---- panel_additions/UNDEFINABLE.csv: an allele no site list can ever define (D32)
#
# statin_response's SLCO1B1 *48 and *49 are a full and a partial gene deletion. A copy-number event has no base
# to list, so no haplotype line can define them and no later curator will find one. That is a different fact from
# "we have not got the definition yet", and the two read identically in a table (module seat, 654277109).

UNDEFINABLE_HEADER = ["gene", "allele", "reason", "detail", "source", "checked"]


def declare(folder: Path, allele: str, reason: str = "structural_variant", gene: str = "CYP2C19",
            **over: str) -> dict[str, str]:
    """One UNDEFINABLE.csv line for `allele`, every column filled unless a test empties one."""
    line = {"gene": gene, "allele": allele, "reason": reason,
            "detail": "PharmVar states this allele is a full gene deletion and points at the gene's "
                      "structural variation page.",
            "source": "https://www.pharmvar.org/gene/SLCO1B1", "checked": "2026-12-23"}
    line.update(over)
    (folder / "panel_additions").mkdir(exist_ok=True)
    write(folder / "panel_additions" / "UNDEFINABLE.csv", UNDEFINABLE_HEADER, [line])
    return line


def undefine(folder: Path) -> str:
    """Delete the last allele's definition, as a panel that never carried one would leave it."""
    hap = folder / "seed" / "haplotypes.csv"
    lines = rows(hap)
    gone = lines[-1]["haplotype_name"]
    write(hap, list(lines[0]), [r for r in lines if r["haplotype_name"] != gone])
    return gone


def test_an_allele_declared_undefinable_for_a_permanent_reason_stops_being_a_failure(folder: Path) -> None:
    gone = undefine(folder)
    assert f"CYP2C19 {gone}" in found(folder, Kind.RULE)  # refused before the declaration
    declare(folder, gone)
    assert found(folder, Kind.RULE) == {}


def test_a_gap_we_could_not_reach_is_still_refused_because_unknown_is_not_a_pass(folder: Path) -> None:
    """The one reason that records what was tried and does not clear the check (CLAUDE.md section 2)."""
    gone = undefine(folder)
    declare(folder, gone, reason="source_unreachable")
    detail = found(folder, Kind.RULE)[f"CYP2C19 {gone}"]
    assert "never be matched" in detail


def test_a_declared_gap_is_reported_with_its_reason_rather_than_passing_silently(folder: Path) -> None:
    gone = undefine(folder)
    declare(folder, gone)
    assert "structural_variant" in found(folder, Kind.COMPUTED)[f"CYP2C19 {gone} undefinable"]


def test_an_allele_declared_undefinable_that_the_panel_defines_is_refused(folder: Path) -> None:
    """A declaration and a definition of the same allele say opposite things, so one of them is wrong."""
    still_defined = rows(folder / "seed" / "haplotypes.csv")[-1]["haplotype_name"]
    assert found(folder, Kind.RULE) == {}
    declare(folder, still_defined)
    assert "one of the two is wrong" in found(folder, Kind.RULE)[f"CYP2C19 {still_defined}"]


def test_a_reason_the_vocabulary_does_not_hold_is_refused(folder: Path) -> None:
    gone = undefine(folder)
    declare(folder, gone, reason="we_gave_up")
    assert "we_gave_up" in found(folder, Kind.VOCAB)[f"CYP2C19 {gone}"]


@pytest.mark.parametrize("column", ["detail", "source"])
def test_a_declaration_without_its_evidence_is_refused(folder: Path, column: str) -> None:
    """A declaration is a claim about a source, so it names the source and what it says."""
    gone = undefine(folder)
    declare(folder, gone, **{column: ""})
    assert column in found(folder, Kind.MISSING)[f"CYP2C19 {gone}"]  # names the column, not SOURCES.md
    assert f"CYP2C19 {gone}" in found(folder, Kind.RULE)  # and the allele is still undefined


def test_the_declaration_file_is_never_read_as_an_added_definition(folder: Path) -> None:
    """panel_additions/*.csv is globbed for authored definitions, and this file lives there with an `allele`
    column, which the adder would read as a haplotype name and count as defined."""
    gone = undefine(folder)
    declare(folder, gone, reason="source_unreachable")  # a reason that must NOT clear the failure
    assert f"CYP2C19 {gone}" in found(folder, Kind.RULE)  # not silently satisfied by being a line in that folder
    assert f"CYP2C19 {gone}" not in found(folder, Kind.MISSING)  # nor demanded of SOURCES.md


# ---- model_terms.csv: a published multi-SNP model, and the intercept that makes it a probability (RM34)
#
# The format carries IrisPlex-shaped models since 0.12: meta.csv declares the model and its link, model_terms.csv
# holds one coefficient per variant per outcome class, and the intercept rides as `covariate: constant`. Without
# the intercept a multinomial_logit model yields relative contributions and no probability, so a consumer that
# evaluates it has to invent the constant. The skin model is in exactly that state: its development paper prints
# 36 betas and no intercept anywhere.

META_HEADER = ["members", "link", "phenotype", "versus"]
TERM_HEADER = ["model", "phenotype", "rsid", "effect_allele", "covariate", "coefficient"]


def model_files(folder: Path, terms: list[dict[str, str]], meta: list[dict[str, str]] | None = None) -> None:
    spec = folder / "spec"
    spec.mkdir(exist_ok=True)
    write(spec / "model_terms.csv", TERM_HEADER, terms)
    if meta is None:
        meta = [{"members": "model_terms[model=irisplex]", "link": "multinomial_logit", "phenotype": "blue", "versus": "brown"}]
    write(spec / "meta.csv", META_HEADER, meta)


def term(phenotype: str, rsid: str = "rs12913832", covariate: str = "", coefficient: str = "1.2",
         model: str = "irisplex") -> dict[str, str]:
    return {"model": model, "phenotype": phenotype, "rsid": rsid,
            "effect_allele": "G" if not covariate else "", "covariate": covariate, "coefficient": coefficient}


def test_a_model_whose_outcome_class_has_no_intercept_is_refused(folder: Path) -> None:
    """Without it the model gives relative contributions, and a consumer must invent the constant."""
    model_files(folder, [term("blue"), term("blue", "rs1800407")])
    assert "intercept" in found(folder, Kind.MISSING)["irisplex blue"]


def test_a_model_with_an_intercept_for_every_class_passes(folder: Path) -> None:
    model_files(folder, [term("blue"), term("blue", "", "constant", "3.94")])
    assert found(folder, Kind.MISSING) == {} and found(folder, Kind.RULE) == {}


def test_one_class_with_an_intercept_does_not_cover_another_without_one(folder: Path) -> None:
    model_files(folder,
                [term("blue"), term("blue", "", "constant", "3.94"), term("intermediate")],
                meta=[{"members": "model_terms[model=irisplex]", "link": "multinomial_logit", "phenotype": "blue", "versus": "brown"},
                      {"members": "model_terms[model=irisplex]", "link": "multinomial_logit", "phenotype": "intermediate",
                       "versus": "brown"}])
    assert "irisplex intermediate" in found(folder, Kind.MISSING)
    assert "irisplex blue" not in found(folder, Kind.MISSING)


def test_a_term_naming_a_model_no_meta_row_declares_is_refused(folder: Path) -> None:
    model_files(folder, [term("blue", model="hirisplex"), term("blue", "", "constant", model="hirisplex")])
    assert "hirisplex" in found(folder, Kind.RULE)["hirisplex blue"]


def test_a_model_is_declared_by_the_members_cell_as_the_format_writes_it(folder: Path) -> None:
    """meta.csv has no `model` column: a scored row binds its model with `model_terms[model=X]` in `members`."""
    terms = [term("blue"), term("blue", "", "constant", "3.94")]
    model_files(folder, terms, meta=[{"members": "model_terms[model=other]", "link": "multinomial_logit",
                                      "phenotype": "blue", "versus": "brown"}])
    assert "irisplex blue" in found(folder, Kind.RULE)
    model_files(folder, terms, meta=[{"members": "model_terms[ model = irisplex ]", "link": "multinomial_logit",
                                      "phenotype": "blue", "versus": "brown"}])
    assert found(folder, Kind.RULE) == {}


def test_an_identity_model_needs_no_intercept(folder: Path) -> None:
    """Only a link that maps linear predictors to probabilities needs the constant."""
    model_files(folder, [term("", "rs12913832")],
                meta=[{"members": "model_terms[model=irisplex]", "link": "identity", "phenotype": "", "versus": ""}])
    assert found(folder, Kind.MISSING) == {}


def test_a_module_with_no_model_tables_is_not_checked(folder: Path) -> None:
    assert found(folder, Kind.MISSING) == {} and found(folder, Kind.RULE) == {}


# ---- release_drugs: a gene no released drug uses holds up nothing

def _second_gene_undefined(folder: Path, release: list[str] | None) -> str:
    """The panel with a pair of a second gene that no haplotype line defines, and the module's release list."""
    dip = folder / "seed" / "diplotypes.csv"
    lines = rows(dip)
    gene = "NUDT15"
    write(dip, list(lines[0]), [*lines, {**lines[0], "gene": gene, "haplotype_a": "*1", "haplotype_b": "*2", "drug": ""}])
    if release is not None:
        (folder / "vocab.yaml").write_text(yaml.safe_dump({"release_drugs": release}))
    return f"{gene} *2"


def test_an_undefined_allele_of_a_gene_the_release_leaves_out_is_a_warning(folder: Path) -> None:
    """drug_response, 2026-12-25: NUDT15 *2 stopped the export that would have given CYP2C19 *2 its missing lines."""
    where = _second_gene_undefined(folder, ["clopidogrel"])
    (folder / "rows").mkdir()
    (folder / "rows" / "r.yaml").write_text(yaml.safe_dump(
        {"verdict": "kept", "drug": "clopidogrel", "diplotype": {"gene": "CYP2C19", "haplotype_a": "*1", "haplotype_b": "*2"}}))
    assert where not in found(folder, Kind.RULE)
    assert "release leaves it out" in found(folder, Kind.UNVERIFIED)[where]


def test_an_undefined_allele_of_a_released_gene_still_fails(folder: Path) -> None:
    where = _second_gene_undefined(folder, ["clopidogrel", "azathioprine"])
    (folder / "rows").mkdir()
    (folder / "rows" / "r.yaml").write_text(yaml.safe_dump(
        {"verdict": "kept", "drug": "azathioprine", "diplotype": {"gene": "NUDT15", "haplotype_a": "*1", "haplotype_b": "*2"}}))
    assert where in found(folder, Kind.RULE)


def test_without_a_release_list_every_gene_is_released(folder: Path) -> None:
    assert _second_gene_undefined(folder, None) in found(folder, Kind.RULE)
