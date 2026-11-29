# Decisions

**D1 (2026-11-29). One repository for every module's curation.** The person: "I am tired of making separate repos
per each module curation, I want universal one as I plan to do dozens of modules." Rejected: a repository per module
(longevity-loci's shape), which needed a new seat set, chat accounts and plugin pin per module.

**D2 (2026-11-29). One shared corpus.** An article is read and noted once, whichever module cites it. Rejected: a
corpus per module, which would read APOE's or LPA's papers again for every cardiometabolic module.

**D3 (2026-11-29). Module-specific rules live in `modules/<name>/REQUIREMENTS.md`, never in a seat's brief**, so a
new module needs no new seat and no brief change.

**D4 (2026-11-29). No liaison seat yet**; the lead follows the upstream tools. The person did not know what a liaison
is, and four modules do not need one.

**D5 (2026-11-29). The seats kit runs this repository's seats, tracked**: `.blueprints.toml` and the primings are
committed, so every clone reads the same table. The kit's plugin stays pinned per clone, so this public repository
never names the kit's address. The team file lives on the desk (`teams/just-dna-curation.toml`), since the repository
is public. Rejected: an overlay (the table untracked, in one clone only), which buys nothing while the person is the
only author.

**D6 (2026-11-29). The lead runs on the person's server; curator, scout and module on the cluster's login node.**
The person: "lead is run on server, it should also be availible via zulip". Every seat, the lead included, has a chat
account. Rejected: every seat on the cluster, as in longevity-loci. **Amended the same day:** on Anton's word through
the desk's secretary ("why are lead and other essential seats not in just-dna-curation"), the lead was seated on the
cluster too, until it moves to the server.

**D7 (2026-11-29). One curator seat; a second is a seat of its own, `curator-2`.** The kit lets one session at a time
hold a seat name on a machine (its D127), so the draft's "several sessions may hold this seat" could not run. A second
curator, added when the queue needs it, gets its own account and a priming that points at `CURATOR.md`. Rejected:
`curator`, `curator-2` and `curator-3` declared now, three accounts and watchers idle until there is work for them.

**D8 (2026-11-29). The grants stay as drafted**: each seat may push `main` as a fast-forward within its own paths, the
lead also merges and tags, as in longevity-loci. Rejected: commit only, with the lead landing every seat's work.
