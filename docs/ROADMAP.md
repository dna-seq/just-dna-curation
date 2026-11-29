# Roadmap

Open work only, in order. Each item is a `## RM<n> — <title>` heading with its state and owner on the line below
(the seats kit's plan grammar: `unattended`, `urgent`, `building`, `waits until YYYY-MM-DD`, `after <ID>`,
`blocked: desk #N`).

## RM8 — The export says where each quote was located

**State:** unattended · **Owner:** lead

`curate export` also writes `modules/<name>/quote_sources.csv` (outside `spec/`, not read by the compiler): per
exported study, the note, the quote id, the reading's depth, and the cached file `curate check quotes` located it in
(the article or a named supplement). It lets the module's README explain why the enricher's literature pass, which
searches only the abstract or the body text, finds fewer quotes than were authored. The upstream fix is filed as
dna-seq/just-dna-compiler#53.
