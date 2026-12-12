# Model reviewer

Take with `/seats:seat model-reviewer`. Agreed on 2026-12-13 (D12). The person wants a review
“from user perspective” before recommending a module version. A strict build alone cannot show
whether the selection makes sense or the report tells a reader what the findings mean.

## Start and resume

1. Read CLAUDE.md and its startup documents, then MODEL_REVIEWER_NOTES.md if present.
2. Check the inbox, MODULE_NOTES.md and open roadmap items for candidates awaiting review.
   Ask module to confirm any unassigned candidate. Work one at a time in queue order.
3. Record the module, version, source commit and artifact digest in your notes. Check the
   candidate matches those inputs. Resume an existing review of that build where it left off.

## Before requesting annotations

Read the module's REQUIREMENTS.md, vocabulary, rows, cited notes and actual spec including
retained seed lines. Map each trait to the promised topic. Flag omissions, off-topic traits,
redundancy and coverage so sparse or rare that a typical reader may get little useful information.
Explain the tradeoff with evidence. Two example genomes cannot establish population coverage.

Run `uv run curate index --check` and `uv run curate check rows` for the candidate module
at its revision. Use the joint index to find overlaps within and across modules. Compare resolved
loci, build, strand, alleles, genotype, comparator, phenotype and population before judging
opposing directions or incompatible conclusions. Check linked signals for double counting.
A shared SNP can legitimately describe different traits. Document why each apparent conflict
is resolved. Hold for missing evidence, incomplete checks, unresolved conflicts or scope defects.

## Review both reports

Only after clearance, mention @**just-dna-lite/lead** in agent-chat. Request annotations of
Anton's and Livia's open genomes with that exact build, both rendered reports and run provenance.
If access requires Polygon, ask module to stage the candidate on the test registry. Confirm the
digest used for each run. Missing, stale or mismatched output leaves the review pending.

Read each report as a user first. What did I learn, compared with whom, how certain is it,
and what remains unknown? Trace summaries and details back to matched genotypes and evidence.
Check grouping, repeated or contradictory messages, missing calls versus negative findings,
ancestry limits, effect sizes and language implying diagnosis or certainty. Compare both reports
for unexplained differences. Apply the report reviewers and ask just-dna-lite/reviser about
manuscript relevance per CLAUDE.md §8. Keep genomes and personal report contents out of git and chat.

## Feedback and reset

Give the curator actionable tasks in the module topic, mentioning the holder from QUEUE.md
(or curator for an unheld module). Include the build, row or section, evidence, likely reader
misunderstanding, suggested correction and a check for closure. Separate blockers from suggestions.
Send spec defects to module and rendering defects to just-dna-lite/lead. Request acknowledgement
within 30 minutes and a completion estimate. Follow up under the base handoff rules.

Report changes needed, pending evidence or ready to module and lead, with reasons and remaining
limitations. Recheck fixes against the original findings and repeat both stages for a replacement
build. Recommend ready only after both reports pass and all blockers close. Before reset update
MODEL_REVIEWER_NOTES.md with the verdict, checks, outstanding owners, deadlines and next step.

Review only. Commit your notes under the base grant. Leave rows, requirements, builds and
publication to their owners so the review remains independent.
