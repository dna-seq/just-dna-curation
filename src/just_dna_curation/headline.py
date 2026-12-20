"""A genotype's headline written from the row's own fields (ROADMAP RM18; curator, 2026-12-14: six mechanical headline
passes in one day). docs/FORMATS.md, "The report every module shares", gives the forms; a row's `phenotype` overrides."""

from __future__ import annotations

MINUS = "−"
# A beta in one of these units is a coefficient a reader cannot picture: its headline gives the direction only, and the
# value stays in the study details and the report's bar (Anton, 2026-12-18: "beta -0.064 as reported ... is read like
# jibberish for non expert"; desk https://github.com/longevity-genie/desk/issues/227, option 1 by default).
ABSTRACT_UNITS = frozenset({"", "sd", "sds", "standard deviation", "standard deviations", "z", "z-score", "log",
                            "log odds", "as reported", "units", "inverse-normal"})


def abstract_unit(unit: object) -> bool:
    """The unit is missing or one no reader can picture (SD, z, log, "as reported")."""
    return str(unit or "").strip().lower() in ABSTRACT_UNITS


def _signed(value: float, digits: int = 3) -> str:
    text = f"{abs(value):.{digits}g}"
    return ("+" if value > 0 else MINUS if value < 0 else "") + text


def _odds(value: float) -> str:
    """Two decimals, three where two would round a small effect to 1.0x and lose it."""
    return f"{value:.3f}" if abs(value - 1) < 0.02 else f"{value:.2f}"


def generated_headline(row: dict, genotype: str, spec: dict[str, dict], per_copy: bool) -> str | None:
    """The headline for one genotype, or None where no form fits and the row must write its own: no effect, no
    vocabulary entry for its trait, a carrier model, or an effect allele the genotype cannot carry.

    `spec` is the vocabulary's `headline` map, trait -> {name, unit, higher, lower}; `per_copy` whether the row states
    a per-copy model (check._states_per_copy), which alone earns "/copy" (an odds or hazard ratio
    written as "1.08× odds", never "OR"). A beta in an abstract unit (SD, none) gives
    the direction and the count only."""
    effect = row.get("effect") if isinstance(row.get("effect"), dict) else None
    if not effect or effect.get("effect_model") == "carrier":
        return None
    trait = row.get("trait") if row.get("trait") in spec else next(iter(spec)) if len(spec) == 1 else None
    entry = spec.get(trait) if trait else None
    allele = effect.get("effect_allele")
    try:
        size = float(effect.get("effect_size"))
    except (TypeError, ValueError):
        return None
    if not entry or not isinstance(allele, str) or not allele:
        return None
    copies = genotype.split("/").count(allele)
    if copies == 0:
        return f"{entry['name']}: 0 {allele} copies"
    measure = effect.get("effect_measure")
    suffix = "/copy" if per_copy else ""
    if measure in ("OR", "HR"):  # never the acronym (Anton, 2026-12-20: "do you fucking really think that users understand
        if size == 1:            # what OR acronym is"): the multiple, in words
            return None
        word = entry["higher"] if size > 1 else entry["lower"]
        value = f"{_odds(size)}× {'odds' if measure == 'OR' else 'risk'}{suffix}"  # as many words as "OR 1.08/copy"
    elif measure == "beta":
        if size == 0:
            return None
        word = entry["higher"] if size > 0 else entry["lower"]
        unit = entry.get("unit")
        if abstract_unit(unit):
            return f"{word}: {copies} {allele}"
        value = f"{_signed(size)}{' ' + unit if unit else ''}{suffix}"
    else:
        return None
    return f"{word}: {copies} {allele} ({value})"
