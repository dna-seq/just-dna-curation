# Skin and looks, version 0.1.0

A curiosity module about how skin looks. **This first version holds skin lightness only**: the 15 lead variants of
the largest genome-wide study of it, Kim 2024 (PMID 38849341), 48,433 people of East Asian ancestry in South Korea,
with lightness (L*) measured from photographs of sun-exposed skin. Each row says whether a person's version of a spot
went, on average, with slightly lighter or darker skin in that study, and how strong the evidence is. **Every effect is
small, and these East Asian study results cannot predict a person's own skin tone.** Not a diagnosis.

Curated in just-dna-curation from `modules/skin_looks/`: what the module reports and what counts as evidence are in
its `REQUIREMENTS.md`, each variant's reading in `rows/`, the order of work in `PROGRESS.md`. A new module: no earlier
version, no seed. Eye colour (Simcoe 2021) waits for its supplement, which gives the direction of its colour scale
(https://github.com/longevity-genie/desk/issues/188); the other traits the requirements list come in later versions.

## What it holds

| Trait | Source study | Variants | Tier B |
|---|---|---:|---:|
| skin lightness (East Asian) | Kim 2024, PMID 38849341, Table 1 | 15 | 15 |

All 15 are tier **B**, a lead of the source study, genome-wide significant there (P < 5e-8). The study's own
replication group (4,992 people) is given in each text, but the paper does not say plainly that it is separate from
discovery, so none is A yet. Each text gives the effect allele, its per-copy value (a beta in standard deviations of
the study's inverse-normal transformed L*, positive meaning lighter), P, the allele's frequency in the study, and the
replication result; one replication is inconclusive and one is missing, and their texts say so.

## No weights

The module carries **no per-variant weights**: each row shows the direction of its association and its tier. Summing
small effects into a number would read as a prediction it is not.

## Reading the rows

- A strand-ambiguous pair (A/T, C/G) near a frequency of 0.5 carries `strand_unconfirmed` (3 variants): a genotype file
  may name the two versions the other way round, so their texts make no directional personal claim.
- The gene named is the paper's label for the spot, never a causal claim.
- Ancestry: East Asian participants only; transfer to other populations is not established.

## Quotes, and what checked them

Each study row quotes its line of the paper's Table 1 or Supplementary Data 4. `curate check quotes` located all 35
in the cached article (`../quote_sources.csv`). The enricher's literature pass (strict, full text) found none of them:
a table row it retrieves is laid out otherwise. That is the reach of the pass, not wrong quotes.

Licence: the source is CC BY (Nature Communications); the module declares CC-BY-4.0.

## Files

| Table | What it holds |
|---|---|
| `variants.csv` | 15 variants x 3 genotypes (45 lines) |
| `studies.csv` | the study rows, each with its table, verbatim quote and ancestry |
| `resolution.csv`, `literature.csv` | enricher-shaped and committed: coordinates and the citation checks travel with the module |

Built with just-dna-compiler and just-dna-enricher 0.11, strict.
