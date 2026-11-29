**just-dna-curation: where it stands** (2026-11-29)

Four seats are seated: lead, curator, scout and module. All four modules (coronary, lipidmetabolism, thrombophilia, vo2max) have their requirements drafted from their 2.0 READMEs (db59942). All four, rebuilt under compiler 0.9, compile strict with the same content as the published 2.0.1, so there is nothing new to publish yet (RM5, d5d71f7).

**Next**

1. Each module's `vocab.yaml`, then the first curated rows, coronary first. Owner: curator. The row format is
   written (RM1, `docs/FORMATS.md`).
2. Coronary 2.1.0 is built from its first two curated rows (98fb917) and compiles strict. Rehearsing it on the
   test registry waits for the module-creator plugin in the module seat's session (Anton types /reload-plugins there).
   Owner: module.
