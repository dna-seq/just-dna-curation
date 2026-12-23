# Seed provenance: where a frozen table came from, and whose words each cell holds

A module's `seed/` is its tables as the registry shipped them, frozen before any curated row. The whole worth of
that freeze is that a reader can take what it says as the panel's own words, and that `curate export` writes from
the same input every time.

Twice now it has held ours instead. CYP2C9's `requires_callable` said `True` on 184 lines because a seat wrote it
there and a later pull froze over it, and the gene's alleles went unplaced for three days. SLCO1B1's diplotype
`conclusion` holds 3,705 cells of prose we wrote for a reader, in a file whose whole point is that it is CPIC's.
Neither was a lie anybody told; both are what happens when a file says nothing about where its contents came from.

Two small files fix that, and `curate check seed` reads them.

## `seed/PULL.json` — where the module was pulled from

Written by `curate pull` (RM33). One object, every key a string:

| key | what it holds |
|---|---|
| `registry` | the base URL the artifact was downloaded from |
| `namespace` | the namespace it was published under |
| `name` | the module's name **in the registry**, which our folder's name need not match |
| `version` | the version pulled |
| `commit` | the commit the pull landed in, where `modules/<m>/spec/` holds the pulled tables; **written empty by `curate pull`**, which cannot know the commit it will land in, and then read from the commit that added this file |
| `note` | optional: how the record was established, where the pull itself did not write it |

The check reads the pull's tables with `git show <commit>:modules/<m>/spec/<table>`, falling back to that commit's
`seed/` copy. **A module pulled before this record existed has none, and the check says so.** Nothing searches git
for a commit that looks like a pull: a guessed provenance is worse than a stated absence, because it reads as
checked.

**An empty `commit` is resolved, not guessed.** A pull cannot know the commit it will land in, so `curate pull`
writes the key empty and says so in `note`. The check then reads the commit that *added* `seed/PULL.json`, which
is that pull's commit and a fact git holds, so nobody has to remember it or write it by hand. Until the pull is
committed there is no such commit, and the check says that rather than filling anything in.

A record written by hand afterwards is honest only if it carries, in `note`, how it was established and that
`curate pull` did not write it. `modules/statin_response/seed/PULL.json` is the worked example.

## `seed/DECLARED.csv` — which differences are ours

Five columns, in this order: `table,key,column,whose,why`.

- `table` — the file name, `diplotypes.csv`.
- `key` — the row, as the check prints it: the key columns joined by `|`, for example
  `SLCO1B1|*10|*15|simvastatin`. The single character `*` means every row of that table.
- `column` — the column the difference is in.
- `whose` — `ours`, the only value there is. The pull's own words need no declaration; only our hand in a frozen
  file does.
- `why` — required, and it names the decision or the commit that authorises it. "Because it reads better" is not a
  declaration, it is the thing the check exists to notice.

A declaration matching no difference is reported as stale rather than left looking used.

## What the check reports

`uv run curate check seed [MODULE ...] [--csv FILE]` names **every differing cell**, never a count, because a count
is what let 3,705 rewritten conclusions pass for a number in a report.

| finding | what it means |
|---|---|
| `seed_table` | a frozen table was compared, with how many cells differ |
| `seed_ours` | the difference is declared as ours, and the line carries the reason |
| `seed_undeclared` | the cell differs and nothing says whose words it holds: **unknown** |
| `no_pull` | the module records no pull, so nothing was compared: **unknown** |
| `stale_declaration` | a declaration matching no difference: a warning |

Nothing here is a failure, and that is deliberate. A cell rewritten on purpose for a reader and a cell filled from
a guess differ from the pull in exactly the same way; the check cannot tell them apart and does not pretend to.
What it can do is refuse to fold either into a pass. The exit is 4 while any cell is undeclared, 1 only when a
declaration itself is malformed.

`--csv` writes the listing whole, one line per cell with both values untruncated, which is what a decision cell by
cell needs. The terminal line shortens a value past 100 characters and says by how much.

## Keys, and when a table has none

The check pairs a seed row with the pull row that means the same thing, by these columns:

| table | key |
|---|---|
| `variants.csv` | `rsid`, `chrom`, `start` |
| `studies.csv` | `rsid`, `chrom`, `start`, `pmid` |
| `haplotypes.csv` | `gene`, `haplotype_name`, `chrom`, `start` |
| `allele_function.csv` | `gene`, `allele` |
| `diplotypes.csv` | `gene`, `haplotype_a`, `haplotype_b`, `drug` |

Several rows under one key pair in file order, so a locus of two lines costs the pairing nothing and an extra line
is reported as a row on one side only. A table whose key columns one side lacks is paired by line, and the
`seed_table` line says so in words: there, a row inserted on one side shifts every cell after it.

## The edit ledger, which answers a different half of the same question

`modules/<m>/spec/logs/trace/<date>-<session>.jsonl` is not ours. The module-creator plugin's host hook writes it
after a tool call that changes a spec table: one line per edit, with the time, the file, the route the edit came by
(`Bash`, one of the plugin's tools, or `unobserved`) and the sha256 of every row added and removed. It holds no
path, no article text and no conversation, by design, and **it publishes inside the artifact**: bones and joints
0.1.0 on the polygon carries both of its files in the manifest's `logs`.

It and `PULL.json` answer two halves of one question and neither covers the other.

| | what it can say | where it is blind |
|---|---|---|
| the ledger | who changed which row, when, and by what route | it begins at our first edit: the pulled state has no event |
| `PULL.json` | what the registry shipped, so the seed can be compared against it | it says nothing about what happened afterwards |

So a pull leaves the ledger empty and the record full, and a long editing session leaves the opposite. Keep both.
The ledger is committed with the module for one plain reason: it already travels inside what we publish, so a
repository that did not hold it could not account for what it had shipped.
