# Thrombophilia Risk: curation progress

The curator's order of work for this module, and why that order.

## Next

- From just-dna-lite's two readings (Codex, Claude) of the open genomes' reports, forwarded by the lead (644591010): MTHFR C677T rs1801133 (legacy at D, risk weights -1.3/-1.8) is presented as raising clot risk,
  against current ASH guidance (no association with VTE); both readers flagged it. First among the legacy rows.

## Done

- 2026-12-25, the points for 3.0.7 from the review of 3.0.6 (654986376): by `thrombophilia/review_3_0_6.py` (curator-scripts). The two-copy rows of rs6025 (11.45) and
  rs1799963 (6.74) now carry their own figure, which the export writes on their lines (the lead's a1f268b7e).
- 2026-12-26: rs11224340's gene is ARHGAP42, where the paper prints ARHGAP4, a gene on chromosome X (655269539). For the next version,
  with the section title "Blood clots in the veins in studies across several continents" proposed in place of "from biobanks worldwide".

## For the README: how common is it (written 2026-12-26, for the module seat)

Every figure is quoted in its paper's note in `corpus/`. The section titled "from biobanks worldwide" takes its new title at the next build.
Nothing may multiply a percentage by an odds ratio (docs/ROADMAP.md, the item on this table).

| Report section | How common | Population | Source |
|---|---|---|---|
| Blood clots in the veins (leg and lung clots) | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| Blood clots in the veins, from a second large study | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| Blood clots in the veins, from biobanks worldwide | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| Blood clots in the veins, smaller or less certain effects | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| Still sold in clotting test panels, no proven effect on clots | about 9 in 100 women and 8 in 100 men by age 100; by age 70 about 4 in 100 of each | the whole of Denmark, 1995 to 2016, a first clot in a leg or lung | PMID 34746973 |
| The well-known inherited clotting changes | about 4 in 100 carry factor V Leiden and 3 in 100 the prothrombin change; a clot by age 100: about 9 in 100 women and 8 in 100 men, carriers or not | carriers: France, people with no clot in their history; clots: Denmark | PMID 19730248, PMID 34746973 |
| Rare faults in the body's own clot brakes | 1 to 2 in 1,000 for protein C, and the same for antithrombin | blood donors, nearly all with a mild form; protein S not found | PMID 7740502, PMID 7947234 |

## For the README: what the evidence letters mean (written 2027-01-02, for the module seat)

One plain sentence for each letter a reader meets beside a result. The letter says how well a result is supported. Only S also says that the effect is large. It goes into the README as `## What the evidence letters mean`.

| Letter | What it means |
|---|---|
| S | A strong effect that matters by itself, odds at least one and a half times higher or a third lower, and well confirmed: factor V Leiden is one. |
| A | Found in a very large study and found again in a separate group of people, with the same version of the spot pointing the same way. |
| B | Found in one very large study, at the strict standard such studies use, and not yet confirmed in a separate group of people. |
| C | Reported, but below the strict standard that large studies use, so the link may be chance. |
| D | Contradicted: a larger study found the opposite, or looked for the link and did not find it. |
