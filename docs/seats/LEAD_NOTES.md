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

Empty after RM3 (8c87ac0): RM1, RM2, RM3 landed. Small follow-ups, not yet items: `curate check rows` does not
validate a scale's `compute` (only the export does); a row named by position is lightly tested. Next work comes from
the person, the scout's module ideas, or a seat's tool request.
