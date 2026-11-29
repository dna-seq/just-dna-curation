# Adding a module

Every module lives in its own folder, `modules/<name>/`, and nothing outside that folder is specific to
it. Adding one never needs a new seat, a new repository or a change to a seat's brief.

## 1. Create the folder

From scratch:

```bash
uv run curate new-module <name> --title "<Title>" [--description "<one line>"]
```

From a module already published to a registry (its compiled artifact turned back into an editable spec
by the compiler's `reverse_module`):

```bash
uv run curate pull <namespace>/<name> [--version X.Y.Z] [--registry URL]
```

`--registry` defaults to the test instance, `https://module-polygon.just-dna.life`. Both commands refuse
a name that already has a folder.

Either way the folder gets:

| Path | Written by | Holds |
|---|---|---|
| `spec/` | the command, then the module seat | `module_spec.yaml` and its tables |
| `seed/` | `curate pull` (or `curate seed` on a module made from scratch, once its tables exist) | the spec tables before any row, never edited |
| `REQUIREMENTS.md` | a template; **the person fills it** | scope, the seed list, what counts as evidence, the decisions left to the module's author |
| `PROGRESS.md` | a template; the curator keeps it | the order of work and what is done |
| `rows/` | the curator | one curated row per variant or locus |

## 2. Fill REQUIREMENTS.md

The curator reads it whole before the first row. It is the one place a module's own rules live: what
the module claims to report, which studies anchor it, which evidence tiers apply, and which questions
are the person's to settle. A curator never invents a rule a module's requirements leave open; it asks.

## 3. Put it in the queue

Add a line to `modules/QUEUE.md`, in the priority you want. A free curator takes the highest one no one
holds.
