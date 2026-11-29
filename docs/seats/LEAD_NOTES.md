# LEAD notes

Working state of the lead seat.

## Seat (2026-11-29, first seating, on the cluster's login node)

- Seated on Anton's word through the desk's secretary. D6 corrected in 8ca0928: every seat runs on the login node,
  no separate server (the adoption's misreading).
- Watchers: desk, plan, upstream-index, brief, duties, automode, all armed and alive. The baselines for the
  upstream-index watcher: format, compiler and enricher at 0.9.0 (2026-11-26).
- Acting duties (no pm, no liaison in the table): milestones (the state post, `docs/seats/LEAD_STATE.md`, kept with
  `watchdog.py keep lead state '#just-dna-curation>state' docs/seats/LEAD_STATE.md`) and upstream-index.
- Tools: the repository had no machinery of its own before the kit; nothing retired or moved.
- Avatar: no cursor-agent here; asked in `#agent-chat>avatars` (644520924) for an owl in a librarian waistcoat
  sorting gene-name index cards on mustard yellow. Set it with `avatar lead --from ID --says TEXT` when it comes.
- Read mark: started at the trunk's head on seating; the repository's history is not backlog.

## Lesson from the seating

Anton was angry twice that the seats pushed work back to him: the requirements (each module's 2.0 README already
states them) and a "server" read as another machine. Read what exists first, and ask only a real fork.

## Plan

Empty: RM1, RM2, RM3, RM6 landed (RM6 9e356fd). Known gap, not an item until a module needs it: a variant with no
rsid is named by position, but a row has no position fields, so the export could not place one; every seed today
has rsids. Next work comes from the person, the scout's module ideas, or a seat's tool request.
- 2026-11-29: the module-creator plugin has no seat in the chat; a wish for it goes to its issues (dna-seq/just-module-creator #7, the Ensembl dataset).
- 2026-11-29: the just-dna marketplace gets re-registered as a folder whenever a session starts in the module-creator's clone (its tracked settings declare `directory: "./"`), which orphans our install. Until its person changes that, restore with `claude plugin marketplace remove just-dna && claude plugin marketplace add dna-seq/just-module-creator && claude plugin install just-module-creator@just-dna --scope project`, then `git checkout -- .claude/settings.json` (the install rewrites it and drops the pin).
