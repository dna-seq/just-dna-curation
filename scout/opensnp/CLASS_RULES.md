# openSNP answers: how each is classed, written before any count

Written 2026-12-23, before any genotype was read (the reviewer's rule, 654413332). Source: the openSNP dump of
2025-04-07, `phenotypes_202504070100.csv` (';'-separated). A rule changed after counting is a new dated line here
with its reason, never an edit.

## Rules for every trait

1. **One person, one vote.** A person is a `user_id`. Several genotype files of one user count once. A user whose
   answers fall in two different classes is a conflict: counted apart and left out of every share.
2. **An answer is normalised before it is classed**: lower case, hyphens to spaces, runs of spaces to one, ends
   trimmed. The class lists below are written in that form.
3. **`-` is skipped**: counted apart, never read as "no".
4. **An answer that cites genetics is dropped**: a genotype (`cc`, `ag`, `c/t wet`), an rsid, "snp", "genetic",
   "genetically", "hetero", "heterozygous". Such an answer may have been read off the person's own genotype, and
   a share computed from it would check the genotype against itself.
5. **An answer that does not answer the question is dropped as unclear**, and the dropped answers are listed with
   their counts beside every share.
6. **Genotypes are read on the strand of the published variant**, after checking which alleles each file source
   reports; a call whose alleles fit neither strand is dropped and counted. Several files of one user that
   disagree on the call: the user is dropped and counted.
7. **Every share is shown with its count** (n with the answer, out of N with that genotype).

## Lactose intolerance (column `Lactose intolerance`), tested against lactose_tolerance's rs4988235 rows

- tolerant: `lactose tolerant`
- intolerant: `lactose intolerant`
- partly intolerant, kept as its own class and also shown summed with intolerant: `partially lactose intolerant
  surfaces with a lot of dairy products in one day`, `slight lactose intolerance`
- dropped, the lead's rule: `false`, `no`, `no but i seem to have less inflammation in joints if avoid milk products`
- dropped, cites genetics: every answer with "genetic", "genetics", `aa`, `rs4988235`
- dropped, unclear or not lactose: `allergic to all forms of dairy` (a milk allergy is not lactose intolerance),
  `severe gi pain`, `only with cows milk products`, `problems if i drink more 1 liter milk`,
  `lactose intolerance appearing with age at mid 40s.`
- Variant: rs4988235, forward-strand alleles G/A, A the persistence version (written T, -13910*T, on the gene's
  strand), as the module's rows have it. The test: the share calling themselves intolerant by number of A copies,
  beside the module's 58 % (no A), 5 % (one) and 7 % (two) tested intolerant in Danish care.

## Earwax (column `Earwax type`), described

- wet: `wet`; dry: `dry`
- dropped, cites genetics: `varies with humidity/amt. of ambient dust (heterozygous)`, `wet dry (hetero)`, `cc`,
  `c/t wet`, `rs17822931`
- dropped, unclear: `wet, dry`
- Variant rs17822931 (ABCC11 538G>A, A dry, Yoshiura 2006). Forward-strand alleles C/T; T is the dry version (A on
  the gene's strand): Ensembl's 1000 Genomes gives T at 13.6 % in Europeans and 97.1 % in Han Chinese in Beijing.

## Asparagus (column `Asparagus Metabolite Detection`), described

- can smell: `yes`; cannot: `can't smell`
- dropped, unclear: `don't know`
- dropped, cites genetics: `gg but... i can smell it`, `ag`
- Variant rs4481887 (near OR2M7, Eriksson 2010, Markt 2016). Forward alleles G/A; A, the minor version (27.7 % in
  Europeans), lowers the odds of not smelling it: Eriksson 2010 Table 2 lists G/A, minor-allele frequency 0.26, odds
  ratio 0.598.

## Photic sneeze (column `Photic Sneeze Reflex (Photoptarmis)`), described

- sneezes at bright light: `photic sneezer`, `yes`
- does not: `no sneezing`, `no`, `not in light but do have sneezing fits on occasion`
- dropped, unclear: `sometimes`, `instant sneezing using pepper on my plate`, `bright light helps control my
  sneezing (moves it along) but not an uncontrollable source of.`
- dropped, cites genetics: `photic sneezer with the snp`, `i have the snp but no sneezing`, `photic sneezer but do
  not have snp`, `rs10427255`, `cc`
- Variant rs10427255 (Eriksson 2010, Wang 2019). Forward alleles C/T; C raises the share of sneezers. Eriksson 2010
  Table 10 counts sneezers at 27.6 % of TT, 32.1 % of TC and 40.1 % of CC. Wang 2019 names T as its risk allele at
  44 %, but in Han Chinese in Beijing 1000 Genomes puts T at 54.4 % and C at 45.6 %, so its letters look swapped; read by
  frequency, its risk allele is C too. Eriksson's table is the comparison for openSNP's shares.

## Coriander tastes of soap (column `Does cilantro taste like soap to you?`), described

- soap: `yes`; not soap: `no`
- dropped, unclear: `it used to but i like it now`, `never tasted`, `not sure about soap but i dont like it`,
  `spectrum child, but love love cilantro now`, `never until i got pregnant`
- dropped, cites genetics: the answer that is a line of a genotype file (`rs190214723 1 693625 T T`)
- Variant rs72921001 (OR6A2, Eriksson 2012). Forward alleles C/A; A, the minor version (35.7 % in Europeans), lowers
  the odds of tasting soap, odds ratio 0.81 per A.

Tanning, freckling and hair colour get their rules here before they are counted, beside skin_looks' MC1R and HERC2
rows.

## Changes after the first count

- 2026-12-24, how a genotype file is read, after the two scripts disagreed by one person in six cells: a line is
  split on tabs, or on commas only when it has no tab; a row is read as VCF by its shape (ten or more fields, the
  rsid in the third), never by the file's name, since 172 files named `23andme-exome-vcf.txt` and one named
  `.ancestry.txt` are VCF; the id column may hold several ids separated by commas (some 23andMe files write
  `2:136608646,rs4988235,rs4988235.1`); a file that is a zip archive is opened and its members read; a decodeme file
  (`Name,Variation,Chromosome,Position,Strand,YourCode`) gives its genotype in the last column. No answer class
  changed.
