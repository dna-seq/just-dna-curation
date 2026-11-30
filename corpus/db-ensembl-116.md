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

rs1002655, rs7144654, rs8067056: each multi-allelic in Ensembl (four alleles), and the 2.1.2 seed wrote its genotypes on
an alternate the GWAS did not test (A/C, A/C, A/T); Nagel 2018 tests C/G, A/G and C/T, alleles all present here.

> [q7] rest rs1002655 mappings: GRCh38 1:36727076 C/A/G/T | minor_allele: G | MAF: 0.458791

> [q8] grch37.rest rs1002655 mappings: GRCh37 1:37192677 C/A/G/T | minor_allele: G | MAF: 0.458067

> [q9] rest rs7144654 mappings: GRCh38 14:74831934 A/C/G/T | minor_allele: G | MAF: 0.444074

> [q10] grch37.rest rs7144654 mappings: GRCh37 14:75298637 A/C/G/T | minor_allele: G | MAF: 0.442891

> [q11] rest rs8067056 mappings: GRCh38 17:46006582 T/A/C/G; GRCh38 HSCHR17_1_CTG5:781800 G/A/T/C; GRCh38 HSCHR17_2_CTG5:708701 T/A/C/G | minor_allele: None | MAF: None

> [q12] grch37.rest rs8067056 mappings: GRCh37 17:44083948 T/A/C/G; GRCh37 HSCHR17_1:44168656 G/A/T/C | minor_allele: C | MAF: 0.309105


rs7830939: multi-allelic (four alleles); the seed wrote A/C, Luciano 2018 tests A/G.

> [q13] rest rs7830939 mappings: GRCh38 8:9522622 A/C/G/T; GRCh38 HG76_PATCH:3828859 C/T/G/A | minor_allele: A | MAF: 0.435047

> [q14] grch37.rest rs7830939 mappings: GRCh37 8:9380132 A/C/G/T | minor_allele: A | MAF: 0.434105


rs1282545: multi-allelic; the seed wrote A/T, Nagel's item-level GWAS tests C/T.

> [q15] rest rs1282545 mappings: GRCh38 3:107480862 T/A/C/G | minor_allele: T | MAF: 0.40679

> [q16] grch37.rest rs1282545 mappings: GRCh37 3:107199709 T/A/C/G | minor_allele: T | MAF: 0.406749


## Reading 2026-11-30, record, big_five_personality_snps

Anchor leads whose allele pair is strand-ambiguous (A/T or C/G) at a EUR frequency of 0.4 to 0.6: the GRCh38 record
holds the anchor's pair, which places the allele with the anchor's forward-strand harmonisation.

> [q17] rest rs10099225 mappings: GRCh38 8:8361182 G/A/C/T; GRCh38 HG76_PATCH:4986659 G/C/T/A | minor_allele: C | MAF: 0.488815

> [q18] rest rs10974252 mappings: GRCh38 9:3947262 T/A | minor_allele: T | MAF: 0.392661

> [q19] rest rs1123428 mappings: GRCh38 16:52543923 T/A/C/G | minor_allele: T | MAF: 0.451727

> [q20] rest rs1431040 mappings: GRCh38 14:41356549 T/A/C | minor_allele: T | MAF: 0.370879

> [q21] rest rs161345 mappings: GRCh38 7:137361031 T/A/C/G | minor_allele: A | MAF: 0.414835

> [q22] rest rs1983949 mappings: GRCh38 13:67197592 T/A | minor_allele: A | MAF: 0.431711

> [q23] rest rs2512886 mappings: GRCh38 11:131596696 C/G | minor_allele: G | MAF: 0.431711

> [q24] rest rs602546 mappings: GRCh38 11:99653865 A/C/G/T | minor_allele: A | MAF: 0.487637

> [q25] rest rs888194 mappings: GRCh38 12:109549113 C/G/T | minor_allele: G | MAF: 0.470369
