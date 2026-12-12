# Seats: standing roles a session can take in this repo

A **seat** is a fixed role a Claude Code session takes for its whole run, on the seats kit
(`agent-seat-blueprints`). Every seat also loads `CLAUDE.md`.

| Seat | Priming | What it does |
|---|---|---|
| **lead** | [LEAD.md](LEAD.md), on the kit's `lead` role | The code (`curate`, formats, checks, export), the plan, the upstream tools (plugin pin, compiler, registry). |
| **curator** | [CURATOR.md](CURATOR.md) | Takes a module from `modules/QUEUE.md` and re-reads its rows against their articles. One module at a time; a second curator is a seat of its own, `curator-2`. |
| **scout** | [SCOUT.md](SCOUT.md), quiet | Searches new literature module by module and queues papers for the curators. |
| **module** | [MODULE.md](MODULE.md) | Turns curated rows into each module's spec, compiles, and rehearses on the test registry. |
| **model-reviewer** | [MODEL_REVIEWER.md](MODEL_REVIEWER.md) | Reviews plans and paper selection, weighs conflicting evidence, audits progress on request and reviews both genome reports. |

```mermaid
flowchart TD
    person(("the person")) -- "REQUIREMENTS.md, QUEUE.md" --> queue["modules/QUEUE.md"]
    queue --> curator["<b>curator</b> ×N<br/>one module each"]
    scout["<b>scout</b><br/>sweeps per module"] -- "scout/queue.md" --> curator
    curator -- "modules/&lt;name&gt;/rows/, corpus/" --> module["<b>module</b><br/>spec, compile, rehearse"]
    module -- "tool faults" --> lead["<b>lead</b><br/>code, plan, upstream"]
    module -- "candidate" --> reviewer["model-reviewer"]
    curator -- "plans and disputed findings" --> reviewer
    reviewer -- "recommendations and corrections" --> curator
    reviewer <-->|"annotations and reports"| lite["just-dna-lite/lead"]
    lead -. "code and checks" .-> curator
```

No liaison seat: following the upstream tools is the lead's until it is enough work for a seat of its own. No
runner seat: bulk fetches run on whatever machine the curators run on until a cluster batch job is needed.
No tooling seat: a fault in the kit is filed on the kit's issues (`report-to-kit`).

The table the kit reads is `.blueprints.toml`. Every seat has an account in the organisation's chat, so each one is
reached from anywhere, whichever machine it runs on.

Adapted from longevity-loci's seats on 2026-11-29, with everything module-specific moved into each module's folder,
so a new module never needs a new seat.
