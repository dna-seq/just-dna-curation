# Big Five Personality SNPs: curation progress

The curator's order of work for this module, and why that order.

## Next

1. Done 2026-11-30: read the new anchor at full text and its supplement: Schwaba et al. 2026, Nature, PMID 42686911 (PMC13589609;
   queued by the scout, a34a3cb): 46 cohorts, 611k to 1.14M people, 1,260 lead variants (824 novel), within-family
   GWAS. Title-check the PMID first.
2. Done (6eb0dfe): draft REQUIREMENTS.md from it: what the module reports, the inclusion rule (its lead-variant table), tiers, what
   becomes of the 330 seed variants (kept where the new GWAS supports them, re-tiered or dropped otherwise).
3. Done (49af91a): vocab.yaml.
4. Rows, the 39 legacy variants that are anchor leads or in a lead's independent set first. The 10 that are leads
   themselves are in (all neuroticism, tier A, kept; the seed's alleles were wrong for rs7502590 and rs7025144 and
   its orientation for rs75614054). Next: the 29 inside a lead's independent set (a legacy row whose variant is
   not the lead: does it stay beside the lead, or give way to it? Default: the lead's row carries the signal, the
   legacy row stays at tier C or D on its own GWAS, marked `locus_overlap:`), then the Replicated leads trait by
   trait.
5. After each batch: a second model's review of the new rows (Anton: ChatGPT 6.2 sol). Batch 1 reviewed by Codex
   (it named itself GPT-6; the relay ran Codex's default model): every allele, beta, P, direction and tier matched
   Table S9. Fixed: the seed's "z statistic" was an inference, now not claimed; headlines name the allele and compare
   with the common version; the Ensembl lookups cited (db-ensembl-116); "Replicated" explained as reported before
   in overlapping cohorts. Open: the earlier GWAS (Nagel 2018 x2, Luciano 2018, Baselmans 2019) go into each lead
   row's studies, and the affective rows' own results with them, once their notes are read; `kept` is the nearest
   verdict for a seed row that had no tier (asked of the lead).

## Done
