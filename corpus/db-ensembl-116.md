---
key: db-ensembl-116
database: ensembl
release: "116"
url: https://rest.ensembl.org/variation/human/
accessed: 2026-11-30
depth: record
---

## Reading 2026-11-30, record, big_five_personality_snps

Ensembl release 116 variation records, read through the REST API (rest.ensembl.org for GRCh38, grch37.rest.ensembl.org
for GRCh37) to settle the alleles of three Big Five rows whose seed alleles disagreed with the anchor's, or that are
strand-ambiguous. Each line is the record's mappings (assembly, position, allele string with the reference first),
its minor allele and global minor allele frequency, as cached.

rs7502590: the reference is A and the alternates C and G; the anchor's pair is A/G (its minor allele G, about 0.16
globally, against the anchor's A at 0.85 in EUR), so the seed's A/C genotypes were the wrong alternate.

> [q1] rest rs7502590 mappings: GRCh38 17:81108281 A/C/G | minor_allele: G | MAF: 0.156201

> [q2] grch37.rest rs7502590 mappings: GRCh37 17:79082081 A/C/G | minor_allele: G | MAF: 0.157348

rs7025144: reference T, alternates A, C and G; the anchor's pair is C/T, the seed's A/T.

> [q3] rest rs7025144 mappings: GRCh38 9:117734109 T/A/C/G | minor_allele: T | MAF: 0.166405

> [q4] grch37.rest rs7025144 mappings: GRCh37 9:120496387 T/A/C/G | minor_allele: T | MAF: 0.166733

rs6982308: biallelic C/G, reference C, on both assemblies; the anchor's pair.

> [q5] rest rs6982308 mappings: GRCh38 8:10336262 C/G; GRCh38 HG76_PATCH:3010780 C/G | minor_allele: G | MAF: 0.374019

> [q6] grch37.rest rs6982308 mappings: GRCh37 8:10193772 C/G | minor_allele: G | MAF: 0.374401
