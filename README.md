# just-dna-curation

One repository for curating many just-dna annotation modules from their evidence. Each module is a
folder under `modules/`; the articles read for any of them share one corpus; the same seats work every
module, one at a time or several in parallel.

It is the general form of [longevity-loci](https://github.com/dna-seq/longevity-loci), which curates
one module the same way. That repository keeps running as it is; this one is where every other module
goes.

## Layout

```
modules/QUEUE.md            which module is curated next, and who holds which
modules/<name>/spec/        the module's spec directory (module_spec.yaml and its CSV tables), the module seat's
modules/<name>/REQUIREMENTS.md   what this module is and what counts as evidence for it, the person's
modules/<name>/rows/        a curated row per variant or locus, the curator's
modules/<name>/PROGRESS.md  the curator's order of work for this module, and what is done
corpus/<key>.md             one note per article (pmid-<PMID>, doi-<DOI>), shared by every module that cites it
scout/SEARCHES.md, queue.md the literature searches, and new papers waiting for a row (tagged by module)
docs/seats/                 the seats' briefs and notes
```

## Adding a module

```bash
uv sync
# a new module from scratch
uv run curate new-module my_trait --title "My trait"
# a module already published to a registry, brought in as its editable spec
uv run curate pull test-jds-modules-2026/coronary --version 2.0.1
```

Then fill `modules/<name>/REQUIREMENTS.md` and add the module to `modules/QUEUE.md`. The full steps are
in [docs/ADDING_A_MODULE.md](docs/ADDING_A_MODULE.md).

## Modules

| Module | Seeded from | Status |
|---|---|---|
| coronary | polygon `test-jds-modules-2026/coronary` 2.0.1 | draft, not yet curated |
| lipidmetabolism | polygon `test-jds-modules-2026/lipidmetabolism` 2.0.1 | draft, not yet curated |
| vo2max | polygon `test-jds-modules-2026/vo2max` 2.0.1 | draft, not yet curated |
| thrombophilia | polygon `test-jds-modules-2026/thrombophilia` 2.0.1 | draft, not yet curated |

## Seats

Five seats work here (see [docs/seats/README.md](docs/seats/README.md)): **lead** (the code, the plan,
upstream tooling), **curator** (reads the evidence row by row), **scout** (new literature), **module**
(compiles and rehearses each module on the test registry) and **model-reviewer**
(reviews curation plans, disputed evidence, release scope and both example reports).

Article full texts are never committed: the repository is public and the articles are not ours. Notes
keep citations, verbatim quotes and verdicts.
