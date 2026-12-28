# How common each condition is, and at what age: one line per figure

338 conditions, 9,402 figures, 51 sources (2026-12-28). Every figure names its population, its source and the exact table row or page it was read
from. A new country or study adds lines, never columns.

`condition_facts.parquet` is everything joined, one line per condition and figure, for a program to read. The CSV files are the same data in parts,
for people and for reading changes:

| File | One line is |
|---|---|
| `conditions.csv` | a condition, with an ontology id where one was found and how it was found |
| `condition_traits.csv` | a trait of one of our modules that this condition stands for (44 conditions have one) |
| `sources.csv` | a paper or a release of a database, with its licence |
| `populations.csv` | who was counted, where, when and how |
| `series.csv` | one diagnosis as one source defines it, and a caveat where its figures are known to be too low |
| `condition_series.csv` | which diagnosis is used for which condition, and how well it fits (`same`, `close`, `broader`, `narrower`, `unclear`) |
| `observations.csv` | one figure: measure, sex, ages, value, range, unit, status, where it stands, and for a paper's abstract the sentence |

## Measures, never to be mixed

| Measure | Meaning |
|---|---|
| `period_prevalence` | share of people with the condition on record in the period; within an age band where `age_min` is given |
| `cumulative_incidence` | share diagnosed by the age in `age_max`, deaths taken into account: the risk by age |
| `age_at_first_record_median` | the middle age at first record; `low` and `high` are the middle half of people, not an uncertainty |
| `prevalence`, `ever_had`, `ever_recorded`, `lifetime_risk`, `risk_to_age` | figures from single papers; the risk runs from `age_min` |
| `age_at_diagnosis_median`, `age_at_diagnosis_mean` | from single papers |

## Read before using

- **A figure for a population is not a person's risk**, and no curve here says how the effect of a DNA change varies with age.
- `status` is `suppressed_small_count` where England hid a figure resting on fewer than 100 people. Its value is empty: unknown, never zero.
- An age missing from a Finnish curve was not printed there: unknown, never zero. The site prints yearly steps; every fifth year is kept.
- England counts family doctors and hospitals, Finland mostly hospitals. 24 Finnish diagnoses carry the caveat "too low".
- `match` was judged from the names of the two definitions. No list of diagnosis codes was compared.
- An ontology id marked "exact label" or "exact synonym" was matched by name only. The ids of our modules' traits are the modules' own.
- Papers were read as abstracts. The licence of the Finnish site is "none stated"; England's paper is CC BY 4.0.
- The older `scout/leads/condition-age-sex.tsv` and `condition-risk-by-age.tsv` stay until nothing reads them. All 1,128 age points of the latter
  are here unchanged.
- **Count figures by `observation_id`.** Four diagnoses serve two conditions each, so the Parquet has 60 more lines than there are figures; its key is
  `condition_id` with `observation_id`.
- Only a `same` match may stand as a condition's headline figure. Any other match is shown under the source's own diagnosis, with `match_note`. England's
  thyroid disease is never to be labelled Graves' disease or underactive thyroid, and the `unclear` ADHD match is not to be shown (the model-reviewer, 2026-12-28).
