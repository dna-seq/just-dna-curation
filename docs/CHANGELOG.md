# Changelog

Newest first.

## 2026-11-29

- The seats kit adopted: `.blueprints.toml` declares lead (on the person's server), curator, scout and module (on the
  cluster), each with a chat account and a desk watcher; one curator, a second one a seat of its own (D5 to D8).
- Repository created: one folder per module under `modules/`, a shared `corpus/`, four seats (lead, curator,
  scout, module) adapted from longevity-loci with everything module-specific moved into each module's folder.
- `curate new-module` and `curate pull` add a module from scratch or from a registry (`reverse_module` over the
  published artifact, README and logo included).
- Seeded with coronary, lipidmetabolism, vo2max and thrombophilia, pulled from polygon `test-jds-modules-2026` 2.0.1.
