"""`curate check indels`: which way an insertion or deletion goes (RM52), on the four rows that reached production."""

import json
from pathlib import Path

import pytest

from just_dna_curation import check as c
from just_dna_curation.alleles import _carried, indel_findings
from just_dna_curation.check import Kind
from test_assembly import SEQ3, _write_build

POS = 138                                # SEQ3 reads two different letters here, and no run a change could slide along
REF = SEQ3[POS - 1:POS + 1]
RUN = {"alleles": ["TTTT", "TTT", "TTTTT"], "eur": {"TTTT": 0.55, "TTTTT": 0.44, "TTT": 0.001}}


def _module(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, stem: str, alleles: tuple[str, str],
            resolution: list[tuple[str, str]] = ()) -> Path:
    asm = tmp_path / "assemblies"
    _write_build(asm / "h", "GRCh38.p14", {"3": ("NC_000003.12", SEQ3)})
    monkeypatch.setenv("CURATION_ASSEMBLIES", str(asm))
    folder = tmp_path / "modules" / "m"
    (folder / "rows").mkdir(parents=True)
    (folder / "spec").mkdir()
    (folder / "spec" / "module_spec.yaml").write_text("genome_build: GRCh38\n")
    a, b = alleles
    (folder / "rows" / f"{stem}.yaml").write_text(f"genotypes:\n- genotype: {a}/{a}\n- genotype: {a}/{b}\n- genotype: {b}/{b}\n")
    if resolution:
        (folder / "spec" / "resolution.csv").write_text("rsid,chrom,start,ref,alts\n" + "".join(
            f"{stem},3,{POS},{r},{x}\n" for r, x in resolution))
    return tmp_path


def _cache(tmp_path: Path, rec: dict | None) -> Path:
    cache = tmp_path / "cache"
    (cache / "ensembl-curate").mkdir(parents=True)
    if rec is not None:
        (cache / "ensembl-curate" / "rs7.json").write_text(json.dumps(rec))
    return cache


def _no_network(url: str) -> bytes:
    raise OSError(url)


def _found(root: Path, cache: Path | None, get=_no_network) -> list[tuple[Kind, str]]:
    return [(f.kind, f.detail) for f in indel_findings(root, ["m"], cache, get) if f.kind is not Kind.ROW]


GAINED = {"alleles": ["-", REF[1]], "eur": {"-": 0.56, REF[1]: 0.44}}     # people gain the letter
LOST = {"alleles": [REF[1], "-"], "eur": {REF[1]: 0.56, "-": 0.44}}       # people lose it


@pytest.mark.parametrize(("rec", "kind"), [(LOST, None), (GAINED, Kind.RULE),
                                           ({"alleles": [REF[1], "-"], "eur": {}}, Kind.UNVERIFIED),
                                           (None, Kind.NO_RECORD)])
def test_a_deletion_is_held_against_what_people_carry(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, rec, kind) -> None:
    root = _module(tmp_path, monkeypatch, "rs7", (REF, REF[0]), [(REF, REF[0])])
    found = _found(root, _cache(tmp_path, rec))
    assert [k for k, _ in found] == ([] if kind is None else [kind])
    if kind is Kind.RULE:
        assert "reversed" in found[0][1] and "44.0%" in found[0][1]


def test_a_row_keyed_by_position_finds_its_record_at_that_place(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _module(tmp_path, monkeypatch, f"3-{POS}-{REF}-{REF[0]}", (REF, REF[0]))
    near = json.dumps([{"id": "rs7", "alleles": GAINED["alleles"], "start": POS + 1},
                       {"id": "rs8", "alleles": ["A", "G"], "start": POS}]).encode()   # one letter for another: not asked
    asked: list[str] = []

    def get(url: str) -> bytes:
        asked.append(url)
        if "overlap" in url:
            return near
        raise OSError(url)

    assert [k for k, _ in _found(root, _cache(tmp_path, GAINED), get)] == [Kind.RULE]
    assert len(asked) == 1
    assert [k for k, _ in _found(root, tmp_path / "empty")] == [Kind.NO_RECORD]


def test_a_place_listed_both_ways_fails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _module(tmp_path, monkeypatch, "rs7", (REF, REF[0]), [(REF, REF[0]), (REF[0], REF)])
    assert any(k is Kind.RULE and "both ways" in d for k, d in _found(root, _cache(tmp_path, LOST)))


def test_a_named_row_without_a_place_is_unknown_and_one_letter_changes_are_not_indels(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _module(tmp_path, monkeypatch, "rs7", (REF, REF[0]))
    found = indel_findings(root, ["m"], _cache(tmp_path, LOST), _no_network)
    assert Kind.NO_REFERENCE in {f.kind for f in found} and c.exit_code(found) == 4
    plain = _module(tmp_path / "snp", monkeypatch, "rs7", ("A", "G"))
    assert indel_findings(plain, ["m"], None, None) == []


def test_without_a_cache_the_direction_is_unknown(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _module(tmp_path, monkeypatch, "rs7", (REF, REF[0]), [(REF, REF[0])])
    assert [k for k, _ in _found(root, None)] == [Kind.NO_RECORD]


def test_in_a_run_of_one_letter_only_the_length_tells_the_way() -> None:
    assert _carried("A", "AT", [RUN]) == (0.44, 0.001)
    assert _carried("AT", "A", [RUN]) == (0.001, 0.44)
    assert _carried("A", "AC", [RUN]) == (0.0, 0.0)      # another letter is another change


def _gnomad(shares: dict[str, float | None]):
    """gnomAD's answers in its own shape: a share, an absence (a name not listed here), or an error (None)."""
    def post(url: str, body: bytes) -> bytes:
        if "gnomad" not in url:
            raise OSError(url)
        name = json.loads(body)["query"].split('variantId:"')[1].split('"')[0]
        if name not in shares:
            return json.dumps({"errors": [{"message": "Variant not found"}], "data": {"variant": None}}).encode()
        if shares[name] is None:
            return json.dumps({"errors": [{"message": "Rate limit exceeded"}], "data": None}).encode()
        return json.dumps({"data": {"variant": {"exome": None, "genome": {"populations": [
            {"id": "afr", "ac": 0, "an": 1000}, {"id": "nfe", "ac": round(shares[name] * 1000), "an": 1000}]}}}}).encode()
    return post


@pytest.mark.parametrize(("lost", "gained", "kind"), [
    (0.122, 0.0, None), ("absent", 0.122, Kind.RULE), ("absent", "absent", Kind.UNVERIFIED),
    (None, 0.122, Kind.UNVERIFIED), (0.001, 0.0, Kind.UNVERIFIED)])
def test_gnomad_is_asked_where_the_1000_genomes_holds_neither(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, lost,
                                                             gained, kind) -> None:
    root = _module(tmp_path, monkeypatch, "rs7", (REF, REF[0]), [(REF, REF[0])])
    cache = _cache(tmp_path, {"alleles": [REF[1], "-"], "eur": {}})
    names = {f"3-{POS}-{REF}-{REF[0]}": lost, f"3-{POS}-{REF[0]}-{REF}": gained}
    post = _gnomad({k: v for k, v in names.items() if v != "absent"})
    found = [(f.kind, f.detail) for f in indel_findings(root, ["m"], cache, _no_network, post) if f.kind is not Kind.ROW]
    assert [k for k, _ in found] == ([] if kind is None else [kind])
    if kind is Kind.RULE:
        assert "gnomAD" in found[0][1] and "12.2%" in found[0][1]
    if lost is None:   # an error is unread: said, and asked again next time
        assert "could not be read" in found[0][1]
        assert not (cache / "gnomad-curate" / f"3-{POS}-{REF}-{REF[0]}.json").exists()
    else:              # what was read is kept, so the next run needs no network
        def refuse(url: str, body: bytes) -> bytes:
            raise OSError(url)
        again = [(f.kind, f.detail) for f in indel_findings(root, ["m"], cache, _no_network, refuse) if f.kind is not Kind.ROW]
        assert again == found
