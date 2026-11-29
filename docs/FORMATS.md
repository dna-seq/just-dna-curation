# Formats

The curator's files: a vocabulary per module, a row per variant, a note per article. Adapted from longevity-loci's
formats, with one change: what longevity-loci fixed for its one module (the axes, the tier ladder, the tokens, the
weight rules) each module declares in its own `vocab.yaml`, read from its `REQUIREMENTS.md`. The shared shape (the
verdict, the effect, the studies, the citations, the notes) is the same for every module, so one check (RM2) and one
export (RM3) serve them all, with nothing module-specific in the code. Neither exists yet: until RM2 lands nothing
enforces this page, and the curator keeps to it by hand.

The rows are the source the export writes the module's `spec/variants.csv` and `spec/studies.csv` from; everything
those tables need that the enricher does not resolve (positions, frequencies, ClinVar's live calls) is in a row or in
the vocabulary, never read back from the tables the export overwrites.

## A module's vocabulary: `modules/<name>/vocab.yaml`

The closed lists and rules a row of this module uses, written once from its `REQUIREMENTS.md` by the curator, before
the module's first row. A value a row uses that the vocabulary lacks is refused (RM2); a new one is added here first,
in the same commit as the row that needs it, with its reason in `REQUIREMENTS.md` when it changes what counts as
evidence. The shape:

- `trait_efo_id`: the module's trait, when it scores one; or `traits`, a map from each trait name the rows may carry
  to its EFO or MONDO id, when it scores several (lipidmetabolism's LDL-C, TG, Lp(a); vo2max's fitness and training
  response). Exactly one of the two.
- `tiers`: the ladder, best first, each with one line saying when it holds (copied from the requirements).
  `neutral_tiers`: the tiers whose genotypes are all neutral and weigh 0, only where the requirements say so (empty
  otherwise).
- `groups`: the seed's groups (coronary's anchor leads, merged novel loci, rare functional, legacy), each with the
  `method` and `category` its rows export with.
- `directions`: the values a row's `direction` takes, and `orientation`, the allele a row's effect is written for
  (`risk-raising`, `fitness-raising`, `as anchor`), from the requirements.
- `weight_scales`: a map from each scale's name to how a genotype's weight follows from the row's effect:
  `formula` (`-ln(OR)`, `-beta`, `beta/6.9`, per copy of the effect allele), `model` (`additive` unless the
  requirements say otherwise), `cap` (a pair, or none), `sign` (`<= 0` where the requirements bound it); a `legacy`
  scale has no formula: its weights are written on the genotypes. Two scales are never mixed in one row.
- `significance`: the p-value bounds the module labels with just-dna-format's `significant` and `suggestive`
  (`significant: 5e-8`, `suggestive: 0.05` where the requirements count a nominal replication as suggestive), so the
  check compares each study's label with its `p_value_num` by the module's own rule.
- `flags`: the tokens a row may carry; a name ending in `:` takes a value (`also_in:`, `locus_overlap:`,
  `ancestry_specific:`).

## A row: `modules/<name>/rows/<rsid>.yaml`

One per variant of the module's seed list, named by its rsid (`rs4977574.yaml`). A variant with no rsid is named
`<chrom>-<start>-<ref>-<alt>.yaml`, GRCh38, `start` the 1-based VCF position. Fields:

- `rsid`; `gene` as the module's gene rule states it; `group` from the vocabulary; `trait`, when the vocabulary has
  `traits`: the trait the weight is scored on.
- `verdict`: `kept` (tier and effect stand), `re-tiered` (the effect stands, the tier moved), `dropped` (the row
  leaves the module); `verdict_reason`, required unless `kept`. A dropped row stays in `rows/` with its reason, so it
  is not curated again.
- `tier`: `value` from the vocabulary and `cites`, the quotes it rests on; `previous_tier`, the seed's, on a
  `re-tiered` row.
- `effect`, required unless the row's scale is `legacy` or its tier is neutral:
  - `effect_allele` (one allele as VCF writes it), oriented as the vocabulary's `orientation` says;
  - `effect_size`, `effect_measure` (`OR`, `HR`, `beta`), `effect_unit` (what one unit of a beta is),
    `effect_model` (`per_allele`, or `carrier` for an OR of carriers against non-carriers);
  - `oriented_from`, only where the anchor study printed the other allele: that allele, the size then inverted
    (an OR becomes 1/OR, a beta changes sign), the study's own entry keeping what it printed;
  - `direction` from the vocabulary, `weight_scale` from the vocabulary, `cites`.
- `genotypes`: each `genotype` (two alleles, sorted as just-dna-format requires; an indel's in its VCF alleles),
  `state` (`risk`, `protective`, `neutral`), `phenotype` (the reader's headline, at most six words),
  `conclusion` (plain words, every claim about the effect resting on a cite of the row), and `weight` only on a
  `legacy` row: the seed's hand-set weight, as the requirements keep it.
- `flags`: one entry per token, `token` from the vocabulary and `cites` where the token is a claim about the
  evidence (`locus_overlap:`, `selection_on_same_data`). `also_in:` and `eur_only_evidence` are not written: the
  check computes both, the first from the other modules' rows, the second from the studies' `ancestry`.
- `clinvar`, only where the requirements score a variant from ClinVar: `accession`, `classification`, `stars`,
  `snapshot` (the ClinVar release read), and its `cites` to that release's `db-` note.
- `negatives`, optional: what the effect allele does against the reader's interest elsewhere, with `cites`.
- `studies`: one per study and trait that the row rests on or that tested it, the null ones kept. Each:
  - `note`, the corpus key; `quote` (a quote id of that note), or `quote_absent`: `not_found` (read, nothing
    supports the row), `unchecked` (only the abstract could be read), `other_claim` (the article does not make the
    claim it was cited for), `licence_unclear`;
  - `role`: `anchor` (the study the effect is taken from; at most one per trait), `replication`, `null`, `other`;
    `trait`, when the vocabulary has `traits`;
  - `population` (never empty), `ancestry` (a list of `AFR`, `AMR`, `EAS`, `EUR`, `SAS`),
    `independent_of_anchor` (`true`, `false` or `unknown`, on a replication: whether its sample is not a subset of
    the anchor's);
  - as the study prints them, each optional where it prints none: `p_value` (as written), `p_value_num`,
    `stat_significance` (just-dna-format's `significant`, `suggestive`, `not_significant`, `unknown`),
    `effect_allele`, `effect_size`, `effect_measure`, `effect_unit`, `ci` (the interval as printed),
    `study_design`, `statistical_test`, `proxy_rsid` (the variant the study reported, where the row's rsid is its
    proxy), `sample_size`, `sample_unit`, `n_cases`;
  - `curator`, who located the quote: a name or a model id.

A cite is `<note key>#<quote id>`: `pmid-36474045#q3`.

## A note: `corpus/<key>.md`

One per article, shared by every module; the key is `pmid-<PMID>`, or `doi-<DOI>` with `/` written as `_` for an
article with no PMID. Before writing one, look for it: another module's curator may have read it already. Front
matter: `key`, `pmid` (or `doi`), `title`, `year`, `title_checked` (the date the title was matched against PubMed),
`depth` (the deepest of its readings: `abstract`, `full_text`, `supplement`). Then the readings, each under
`## Reading <YYYY-MM-DD>, <depth>, <module>`, oldest first; a later reading is added below, the earlier never
rewritten. A quote is one line, `> [q<n>] <the text, verbatim>`, never empty, its id unique in the note; prose
around it says what the article shows for which variant. A quote is copied from the cached text, never retyped, and
is a whole sentence or table row: a quote cut short can drop a "not".

A fact read from a database release (ClinVar, gnomAD, the GWAS Catalog) has a note of its own,
`corpus/db-<database>-<release>.md` (`db-clinvar-2026-11-22`), cited from a tier, a flag or a `clinvar` entry like
any note, never as a study's `note`: a study is an article's analysis. Its front matter: `key`, `database`,
`release`, `url`, `accessed`, `depth: record`.

## The article cache: `$CURATION_CACHE/<key>.txt`

The text of each article read, outside git, keyed as its note, the variable set on the machine and never written as a
path here. Plain UTF-8: a PDF is converted before it is cached; a supplement goes beside it as
`<key>.supp-<file name>.txt`. Until `curate fetch` lands (RM2), the plugin's `fetch_fulltext` and
`fetch_supplementary` fill it. A full text never enters a commit, a message or an issue.
