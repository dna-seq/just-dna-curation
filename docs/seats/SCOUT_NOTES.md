# SCOUT notes

Working state of the scout seat.

## State, 2026-11-29

- First seating done on the cluster login node; ledger and queue laid out in 2ec2423.
- No sweep is due: all four modules wait for `REQUIREMENTS.md` (`modules/QUEUE.md`). No sweep is half run.
- Read mark: none yet; the repository's history before the seats is not the backlog.
- Picture: open. cursor-agent is not on this machine; asked in `#agent-chat>avatars` (2026-11-29) for the heron. Once one
  replies with the picture: `watchdog.py avatar scout --from ID --says 'TEXT'`.
- Tools: the repository had no machinery of its own to retire or move; nothing kept.

## Credits

- The maintainer, 2026-11-29: "I also, think it is better not to go all modules curation in parallel as it may such all
  the credits". So the scout runs no parallel sub-agents and sweeps one module at a time; the DNA Complete extraction
  (three agents, ~1.3M tokens) is not a pattern to repeat.

## Before queueing

- Look the variant and the PMID up in `index/variants.csv` and `index/studies.csv` (the lead, f84818b): a paper a
  module already cites is not queued again. The index covers this repository's modules only; for a new module, the
  registries' modules still need the download check below.

## Module ideas (asked by the maintainer, 2026-11-29)

- Now at v6 (5d109b6): eleven modules from the 153 DNA Complete reports' source studies, duplicates of ours left
  out; per-report table in `scout/dna-complete/sources.csv`. Posted in `#just-dna-curation > new module ideas`.
- Open, waiting on the maintainer's pick: for the chosen module, take each study's lead variants from the study
  itself (supplement or GWAS Catalog), dedupe across its studies, count what replicates. Default first: module 1
  (sleep, rhythm and quirks).
- The extraction cost ~1.3M tokens of sub-agents at 85% of the weekly window; the next step is cheaper per module.
- Sweeps: all four seeded modules had their first sweep on 2026-11-30 (coronary ecf42a9, lipidmetabolism b9042f1,
  thrombophilia 2e101ff, vo2max in the commit after). Second sweep 2026-12-13 (one new paper, thrombophilia); next reruns from 2026-12-13. sleep_rhythm_quirks and Big Five had their first sweep 2026-12-13. Sweeps now query PubMed E-utilities by entry date (curl with the proxy), since the PubMed MCP tool is gone and the module creator's literature_search filters by year only. The eleven new modules are swept when each reaches the queue; their source studies
  come first, queued ahead of the curator one module at a time (sleep_rhythm_quirks 2026-11-29; skin_looks 469808b, eyes_ears d1ee651, gut_liver_teeth 9c142ce; bones_joints_pain 2026-12-13; next heart_vessels by the QUEUE order). Big Five: Schwaba 2026 queued; the curator has it.

## How the overlap with our modules was checked (2026-11-29, for the joint table)

Our rsIDs: column 1 of each `modules/*/spec/variants.csv`, plus every module on both registries (latest version,
variant count under 5000), downloaded through `/api/v1/modules/<ns>/<name>/versions/<v>/download` and every `rs` id
in its files collected. The script, run as `uv run --no-project --with polars python -I regrs.py OUTDIR`:

```python
import json, urllib.request, io, re, sys, pathlib
import polars as pl
out = pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True)
def get(u):
    with urllib.request.urlopen(u, timeout=120) as r: return r.read()
for reg in ["https://module-registry.just-dna.life","https://module-polygon.just-dna.life"]:
    items = json.loads(get(reg+"/api/v1/modules?per_page=100"))["items"]
    for m in items:
        key=f'{m["namespace"]}__{m["name"]}'
        if m["stats"]["variant_count"]>5000: print("skip big",key); continue
        base=f'{reg}/api/v1/modules/{m["namespace"]}/{m["name"]}'
        try:
            listing=json.loads(get(f'{base}/versions/{m["latest_version"]}/download'))
            rs=set()
            for e in listing["files"]:
                b=get(reg+e["url"])
                if e["name"].endswith(".parquet"):
                    df=pl.read_parquet(io.BytesIO(b))
                    for c in df.columns:
                        if df[c].dtype==pl.Utf8:
                            rs |= {x for x in df[c].drop_nulls().to_list() if re.fullmatch(r"rs\d+",x)}
                else:
                    rs |= set(re.findall(rb"\brs\d+\b",b).__iter__().__class__ and [x.decode() for x in re.findall(rb"\brs\d+\b",b)])
            (out/f"{key}.txt").write_text("\n".join(sorted(rs)))
            print(key,len(rs))
        except Exception as ex: print("fail",key,ex)
```

## Downloads: headless browser before asking a person (Anton, 2026-12-14)

Anton (649795483): "in ALL cases after failure to download programmatically or through MCP-s a headless browser attempt must be carried out and only if it also failed, then you can ask humans". Order: curl/E-utilities, then MCP tools (fetch_supplementary, fetch_fulltext), then a headless Chromium (Playwright browsers are installed for this account), then a person. On 2026-12-14 the auto-mode classifier refused the headless step as "unauthorized access"; filed as https://github.com/winternewt/agent-seat-blueprints/issues/1252. Until it is widened, say that the classifier is the blocker and that a person can approve the step in the seat's session. Never skip TLS verification (`curl -k` was refused, rightly).
