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
holds the anchor's pair, but an A/T or C/G pair reads the same on either strand, so the record cannot confirm which allele the anchor means (flag strand_unconfirmed).

> [q17] rest rs10099225 mappings: GRCh38 8:8361182 G/A/C/T; GRCh38 HG76_PATCH:4986659 G/C/T/A | minor_allele: C | MAF: 0.488815

> [q18] rest rs10974252 mappings: GRCh38 9:3947262 T/A | minor_allele: T | MAF: 0.392661

> [q19] rest rs1123428 mappings: GRCh38 16:52543923 T/A/C/G | minor_allele: T | MAF: 0.451727

> [q20] rest rs1431040 mappings: GRCh38 14:41356549 T/A/C | minor_allele: T | MAF: 0.370879

> [q21] rest rs161345 mappings: GRCh38 7:137361031 T/A/C/G | minor_allele: A | MAF: 0.414835

> [q22] rest rs1983949 mappings: GRCh38 13:67197592 T/A | minor_allele: A | MAF: 0.431711

> [q23] rest rs2512886 mappings: GRCh38 11:131596696 C/G | minor_allele: G | MAF: 0.431711

> [q24] rest rs602546 mappings: GRCh38 11:99653865 A/C/G/T | minor_allele: A | MAF: 0.487637

> [q25] rest rs888194 mappings: GRCh38 12:109549113 C/G/T | minor_allele: G | MAF: 0.470369

## Reading 2026-11-30, record, big_five_personality_snps

Anchor leads whose allele pair is strand-ambiguous (A/T or C/G) at a EUR frequency of 0.4 to 0.6: the GRCh38 record
holds the anchor's pair, but an A/T or C/G pair reads the same on either strand, so the record cannot confirm which allele the anchor means (flag strand_unconfirmed).

> [q26] rest rs10046853 mappings: GRCh38 9:14456933 C/G/T | minor_allele: G | MAF: 0.367543

> [q27] rest rs10767735 mappings: GRCh38 11:28621014 G/A/C/T | minor_allele: G | MAF: 0.454867

> [q28] rest rs10883027 mappings: GRCh38 10:98038477 G/A/C | minor_allele: G | MAF: 0.450157

> [q29] rest rs10885345 mappings: GRCh38 10:112404318 C/G | minor_allele: G | MAF: 0.484498

> [q30] rest rs11123286 mappings: GRCh38 2:115192040 C/G/T | minor_allele: G | MAF: 0.3073

> [q31] rest rs112200895 mappings: GRCh38 15:37317883 C/A/G/T | minor_allele: C | MAF: 0.406397

> [q32] rest rs11688767 mappings: GRCh38 2:57761059 A/G/T | minor_allele: T | MAF: 0.355573

> [q33] rest rs11916360 mappings: GRCh38 3:156012093 T/A/C | minor_allele: A | MAF: 0.333987

> [q34] rest rs12954609 mappings: GRCh38 18:28908074 C/A/G/T | minor_allele: G | MAF: 0.3854

> [q35] rest rs13096519 mappings: GRCh38 3:18302641 G/C/T | minor_allele: C | MAF: 0.270408

> [q36] rest rs13196806 mappings: GRCh38 6:164677340 G/C/T | minor_allele: C | MAF: 0.227433

> [q37] rest rs1319995 mappings: GRCh38 16:61617487 G/C | minor_allele: C | MAF: 0.404827

> [q38] rest rs13402497 mappings: GRCh38 2:115068741 A/T | minor_allele: A | MAF: 0.439364

> [q39] rest rs1568971 mappings: GRCh38 1:98406024 A/C/G/T | minor_allele: A | MAF: 0.396389

> [q40] rest rs1912212 mappings: GRCh38 2:214349128 C/G/T | minor_allele: G | MAF: 0.333987

> [q41] rest rs1970497 mappings: GRCh38 9:15776171 T/A | minor_allele: None | MAF: None

> [q42] rest rs1989800 mappings: GRCh38 17:51761949 T/A/C | minor_allele: None | MAF: None

> [q43] rest rs2080001 mappings: GRCh38 7:157473346 C/A/G/T | minor_allele: C | MAF: 0.336538

> [q44] rest rs2278122 mappings: GRCh38 4:10094617 T/A/C | minor_allele: A | MAF: 0.438776

> [q45] rest rs230075 mappings: GRCh38 5:13509794 G/C | minor_allele: G | MAF: 0.302394

> [q46] rest rs2944830 mappings: GRCh38 7:72384692 A/G/T | minor_allele: T | MAF: 0.285126

> [q47] rest rs34539947 mappings: GRCh38 12:72332348 G/C | minor_allele: C | MAF: 0.262363

> [q48] rest rs4980950 mappings: GRCh38 12:94474 G/C/T; GRCh38 HSCHR12_1_CTG1:88489 G/C/T | minor_allele: C | MAF: 0.363815

> [q49] rest rs6469260 mappings: GRCh38 8:109418829 G/C | minor_allele: G | MAF: 0.422096

> [q50] rest rs663533 mappings: GRCh38 1:112586182 G/A/C | minor_allele: G | MAF: 0.350863

> [q51] rest rs6706886 mappings: GRCh38 2:160691103 T/A/C/G | minor_allele: A | MAF: 0.450942

> [q52] rest rs6734476 mappings: GRCh38 2:46554759 G/A/C | minor_allele: C | MAF: 0.424843

> [q53] rest rs6860089 mappings: GRCh38 5:148461267 T/A/G | minor_allele: A | MAF: 0.478414

> [q54] rest rs7300010 mappings: GRCh38 12:119796572 G/A/C | minor_allele: C | MAF: 0.438776

> [q55] rest rs732550 mappings: GRCh38 3:127442960 T/A/G | minor_allele: A | MAF: 0.433477

> [q56] rest rs925867 mappings: GRCh38 11:28696067 A/T | minor_allele: T | MAF: 0.248234

> [q57] rest rs9359960 mappings: GRCh38 6:91880155 A/C/G/T | minor_allele: A | MAF: 0.437206

> [q58] rest rs9545108 mappings: GRCh38 13:79411175 T/A | minor_allele: A | MAF: 0.310636

> [q59] rest rs9614090 mappings: GRCh38 22:29873918 T/A/C | minor_allele: A | MAF: 0.337912

## Reading 2026-11-30, record, big_five_personality_snps

Legacy variants whose 2.1.2 seed genotypes are not the earlier GWAS table's allele pair: the GRCh38 record's
alleles, to see whether the table's pair is among them.

> [q60] rest rs1039916 mappings: GRCh38 8:8828344 A/C/G/T | minor_allele: A | MAF: 0.401491

> [q61] rest rs1045430 mappings: GRCh38 14:74663532 T/C/G | minor_allele: None | MAF: None

> [q62] rest rs10737693 mappings: GRCh38 1:197629900 T/A/C | minor_allele: T | MAF: 0.28179

> [q63] rest rs10750866 mappings: GRCh38 11:57637306 A/C/G | minor_allele: G | MAF: 0.283556

> [q64] rest rs1077393 mappings: GRCh38 6:31642752 A/C/G | minor_allele: None | MAF: None

> [q65] rest rs10850137 mappings: GRCh38 12:109436989 C/A/G/T | minor_allele: G | MAF: 0.345173

> [q66] rest rs11082011 mappings: GRCh38 18:37565159 C/G/T | minor_allele: T | MAF: 0.487049

> [q67] rest rs11130306 mappings: GRCh38 3:52507237 A/C/G/T | minor_allele: A | MAF: 0.367739

> [q68] rest rs11576073 mappings: GRCh38 1:36735079 A/C/G | minor_allele: G | MAF: 0.427198

> [q69] rest rs11690710 mappings: GRCh38 2:58257037 A/C/G | minor_allele: G | MAF: 0.252943

> [q70] rest rs12155745 mappings: GRCh38 8:11504768 G/C/T | minor_allele: None | MAF: None

> [q71] rest rs13226841 mappings: GRCh38 7:126749354 T/A/C | minor_allele: C | MAF: 0.258242

> [q72] rest rs1427041 mappings: GRCh38 18:37628357 A/C/G/T | minor_allele: A | MAF: 0.249608

> [q73] rest rs1565001 mappings: GRCh38 9:11786602 C/A/G/T | minor_allele: C | MAF: 0.193289

> [q74] rest rs1642294 mappings: GRCh38 18:55707682 C/A/G/T | minor_allele: C | MAF: 0.0671115

> [q75] rest rs17487484 mappings: GRCh38 18:53196913 T/A/G | minor_allele: G | MAF: 0.308673

> [q76] rest rs17665188 mappings: GRCh38 17:46279985 T/A/C | minor_allele: None | MAF: None

> [q77] rest rs1881193 mappings: GRCh38 17:46171403 T/A/C | minor_allele: None | MAF: None

> [q78] rest rs2008560 mappings: GRCh38 6:32761957 C/A/G/T | minor_allele: C | MAF: 0.292386

> [q79] rest rs204893 mappings: GRCh38 6:32126816 T/A/C | minor_allele: T | MAF: 0.489796

> [q80] rest rs2428 mappings: GRCh38 8:8783635 C/A/G/T | minor_allele: C | MAF: 0.419152

> [q81] rest rs2627019 mappings: GRCh38 2:147971481 T/A/C/G | minor_allele: T | MAF: 0.362049

> [q82] rest rs2953805 mappings: GRCh38 8:9057247 T/A/C/G | minor_allele: T | MAF: 0.497253

> [q83] rest rs34160346 mappings: GRCh38 18:53457069 C/A/G | minor_allele: G | MAF: 0.17916

> [q84] rest rs34328494 mappings: GRCh38 8:10278537 T/A/C/G | minor_allele: C | MAF: 0.271978

> [q85] rest rs353547 mappings: GRCh38 3:52234850 T/A/C | minor_allele: T | MAF: 0.348901

> [q86] rest rs35851103 mappings: GRCh38 8:12012051 T/A/C/G | minor_allele: T | MAF: 0.391091

> [q87] rest rs3759741 mappings: GRCh38 14:74880338 A/C/G/T | minor_allele: A | MAF: 0.334969

> [q88] rest rs4578918 mappings: GRCh38 20:46093017 T/A/C | minor_allele: T | MAF: 0.148352

> [q89] rest rs4799461 mappings: GRCh38 18:37605895 A/C/G/T | minor_allele: None | MAF: None

> [q90] rest rs5758268 mappings: GRCh38 22:41226415 A/G/T | minor_allele: T | MAF: 0.375196

> [q91] rest rs613872 mappings: GRCh38 18:55543071 G/A/C/T | minor_allele: None | MAF: None

> [q92] rest rs62054807 mappings: GRCh38 17:45838131 C/A/T | minor_allele: None | MAF: None

> [q93] rest rs6791142 mappings: GRCh38 3:136658535 T/A/C | minor_allele: T | MAF: 0.43387

> [q94] rest rs7104036 mappings: GRCh38 11:47440589 A/C/G | minor_allele: G | MAF: 0.329867

> [q95] rest rs7152906 mappings: GRCh38 14:74658837 T/A/C | minor_allele: C | MAF: 0.342033

> [q96] rest rs722599 mappings: GRCh38 14:74860740 T/A/C | minor_allele: C | MAF: 0.41405

> [q97] rest rs7228159 mappings: GRCh38 18:55437022 A/G/T | minor_allele: A | MAF: 0.418564

> [q98] rest rs727903 mappings: GRCh38 7:126738788 A/G/T | minor_allele: T | MAF: 0.310832

> [q99] rest rs943035 mappings: GRCh38 10:103079395 T/A/C | minor_allele: C | MAF: 0.418367

> [q100] rest rs9811585 mappings: GRCh38 3:35683104 T/C/G | minor_allele: G | MAF: 0.441915

## Reading 2026-11-30, record, big_five_personality_snps

Legacy variants whose 2.1.2 seed genotypes are not the earlier GWAS table's allele pair: the GRCh38 record's
alleles, to see whether the table's pair is among them.

> [q101] rest rs793545 mappings: GRCh38 3:107373056 C/A/G/T | minor_allele: C | MAF: 0.462127

## Reading 2026-11-30, record, sleep_rhythm_quirks

Insomnia leads (Lane 2019) whose pair is A/T or C/G at frequency 0.4-0.6: the GRCh38 record holds the pair, but it reads the same on either strand.

> [q102] rest rs10280045 mappings: GRCh38 7:114436339 C/G/T | minor_allele: C | MAF: 0.390699

> [q103] rest rs2147141 mappings: GRCh38 13:112053640 C/A/G | minor_allele: G | MAF: 0.306122

> [q104] rest rs2644128 mappings: GRCh38 1:201824312 C/G | minor_allele: G | MAF: 0.363422

> [q105] rest rs4683301 mappings: GRCh38 3:46889988 A/C/G/T | minor_allele: T | MAF: 0.448391

## Reading 2026-11-30, record, sleep_rhythm_quirks

Napping leads (Dashti 2021) whose pair is A/T or C/G at frequency 0.4-0.6: the GRCh38 record holds the pair, but it reads the same on either strand.

> [q106] rest rs13023587 mappings: GRCh38 2:49186721 C/G | minor_allele: C | MAF: 0.42033

> [q107] rest rs1843815 mappings: GRCh38 1:98124159 A/C/T | minor_allele: T | MAF: 0.406201

> [q108] rest rs2417268 mappings: GRCh38 12:13340972 A/T | minor_allele: T | MAF: 0.401688

> [q109] rest rs285815 mappings: GRCh38 8:105096075 T/A/C/G | minor_allele: T | MAF: 0.343995

## Reading 2026-11-30, record, sleep_rhythm_quirks

Walking-pace leads (Timmins 2020) whose pair is A/T or C/G at frequency 0.4-0.6: the GRCh38 record holds the pair, but it reads the same on either strand.

> [q110] rest rs11881338 mappings: GRCh38 19:18727204 T/A/C/G | minor_allele: T | MAF: 0.448195

## Reading 2026-11-30, record, sleep_rhythm_quirks

Handedness leads (Cuellar-Partida 2021) whose pair is A/T or C/G at frequency 0.4-0.6: the GRCh38 record holds the pair, but it reads the same on either strand.

> [q111] rest rs1398651 mappings: GRCh38 3:18125670 T/A/C/G | minor_allele: T | MAF: 0.292582

> [q112] rest rs246628 mappings: GRCh38 5:72594360 C/A/G/T | minor_allele: C | MAF: 0.217425

## Reading 2026-11-30, record, sleep_rhythm_quirks

Restless-legs variants (Didriksen 2020) whose pair is A/T or C/G at frequency 0.4-0.6: the GRCh38 record holds the pair, but it reads the same on either strand.

> [q113] rest rs10188680 mappings: GRCh38 2:189584800 A/T | minor_allele: T | MAF: 0.355769

> [q114] rest rs45544231 mappings: GRCh38 16:52598818 G/C/T | minor_allele: C | MAF: 0.329082

## Reading 2026-11-30, record, sleep_rhythm_quirks

Beat-synchronization rows (Niarchou 2022): the gene label each row without a source gene carries, from VEP 116 (picked consequence) or, with none, the nearest protein-coding gene.

> [q115] rest overlap/region (feature=gene, biotype=protein_coding) around rs10168817: nearest protein-coding gene, 524025 bp: TMEM182

> [q116] rest vep/homo_sapiens/id/rs10744255?pick=1: gene LINC02350, most severe consequence intron_variant

> [q117] rest overlap/region (feature=gene, biotype=protein_coding) around rs10877461: nearest protein-coding gene, 842793 bp: TAFA2

> [q118] rest overlap/region (feature=gene, biotype=protein_coding) around rs10885458: nearest protein-coding gene, 103358 bp: HABP2

> [q119] rest vep/homo_sapiens/id/rs11210206?pick=1: gene LINC01360, most severe consequence intron_variant

> [q120] rest overlap/region (feature=gene, biotype=protein_coding) around rs11996434: nearest protein-coding gene, 475954 bp: ZFHX4

> [q121] rest overlap/region (feature=gene, biotype=protein_coding) around rs12913592: nearest protein-coding gene, 1478752 bp: SPESP1

> [q122] rest vep/homo_sapiens/id/rs1596431?pick=1: gene LINC01339, most severe consequence intron_variant

> [q123] rest overlap/region (feature=gene, biotype=protein_coding) around rs1832909: nearest protein-coding gene, 930946 bp: ASTN2

> [q124] rest overlap/region (feature=gene, biotype=protein_coding) around rs1901739: nearest protein-coding gene, 1462187 bp: MCC

> [q125] rest vep/homo_sapiens/id/rs2453873?pick=1: gene LINC02955, most severe consequence intron_variant

> [q126] rest overlap/region (feature=gene, biotype=protein_coding) around rs28392605: nearest protein-coding gene, 1432996 bp: CTNND2

> [q127] rest vep/homo_sapiens/id/rs476141?pick=1: gene LINC02774, most severe consequence intron_variant

> [q128] rest overlap/region (feature=gene, biotype=protein_coding) around rs4898322: nearest protein-coding gene, 1499326 bp: SAT1

> [q129] rest overlap/region (feature=gene, biotype=protein_coding) around rs72633496: nearest protein-coding gene, 974950 bp: CTNND2

> [q130] rest overlap/region (feature=gene, biotype=protein_coding) around rs764935655: nearest protein-coding gene, 100821 bp: MOSPD2

> [q131] rest overlap/region (feature=gene, biotype=protein_coding) around rs9388171: nearest protein-coding gene, 706724 bp: POU3F2

## Reading 2026-11-30, record, sleep_rhythm_quirks

Beat-synchronization leads (Niarchou 2022) whose pair is A/T or C/G at frequency 0.4-0.6: the GRCh38 record holds the pair, but it reads the same on either strand.

> [q132] rest rs10497355 mappings: GRCh38 2:170017699 A/G/T | minor_allele: T | MAF: 0.395408

> [q133] rest rs10848650 mappings: GRCh38 12:268041 G/C | minor_allele: C | MAF: 0.325942

> [q134] rest rs2849543 mappings: GRCh38 6:162668552 G/A/C/T | minor_allele: None | MAF: None

> [q135] rest rs72633496 mappings: GRCh38 5:12879457 T/A/G | minor_allele: T | MAF: 0.355573

> [q136] rest rs7542 mappings: GRCh38 16:30114519 G/C/T | minor_allele: None | MAF: None

> [q137] rest rs9388171 mappings: GRCh38 6:98127850 C/G | minor_allele: G | MAF: 0.392661

## Reading 2026-11-30, record, sleep_rhythm_quirks

Restless-legs rows (Didriksen 2020): the gene label each row without a source gene carries, from VEP 116 (picked consequence) or, with none, the nearest protein-coding gene.

> [q138] rest overlap/region (feature=gene, biotype=protein_coding) around rs10208712: nearest protein-coding gene, 138848 bp: DCDC2C

> [q139] rest overlap/region (feature=gene, biotype=protein_coding) around rs10952927: nearest protein-coding gene, 29954 bp: ZNF804B

> [q140] rest overlap/region (feature=gene, biotype=protein_coding) around rs111652004: nearest protein-coding gene, 115910 bp: SEMA6D

> [q141] rest overlap/region (feature=gene, biotype=protein_coding) around rs12046503: nearest protein-coding gene, 403957 bp: PRMT6

> [q142] rest vep/homo_sapiens/id/rs12450895?pick=1: gene LINC02086, most severe consequence intron_variant

> [q143] rest overlap/region (feature=gene, biotype=protein_coding) around rs12962305: nearest protein-coding gene, 1174555 bp: RIT2

> [q144] rest vep/homo_sapiens/id/rs17636328?pick=1: gene LINC02520, most severe consequence intron_variant

> [q145] rest overlap/region (feature=gene, biotype=protein_coding) around rs1820989: nearest protein-coding gene, 198372 bp: C1D

> [q146] rest overlap/region (feature=gene, biotype=protein_coding) around rs1848460: nearest protein-coding gene, 348497 bp: CNTN4

> [q147] rest overlap/region (feature=gene, biotype=protein_coding) around rs340561: nearest protein-coding gene, 406654 bp: DACH1

> [q148] rest overlap/region (feature=gene, biotype=protein_coding) around rs35987657: nearest protein-coding gene, 33781 bp: ATP2C1

> [q149] rest vep/homo_sapiens/id/rs45544231?pick=1: gene CASC16, most severe consequence intron_variant

> [q150] rest overlap/region (feature=gene, biotype=protein_coding) around rs996064: nearest protein-coding gene, 1478946 bp: GOLGA8A

## Reading 2026-11-30, record, coronary

Linkage between the legacy GUCY1A1 variant rs7692387 and the anchor's lead at the same locus, rs3796587 (Aragam 2022),
from the Ensembl REST LD endpoint over 1000 Genomes phase 3; the two variants are one signal in both ancestries.

> [q151] rest ld/human/pairwise/rs7692387/rs3796587 (1000GENOMES:phase_3:EUR): r2 1.000000, d_prime 1.000000

> [q152] rest ld/human/pairwise/rs7692387/rs3796587 (1000GENOMES:phase_3:EAS): r2 0.988205, d_prime 1.000000

## Reading 2026-11-30, record, coronary

Linkage between ten legacy coronary variants and the anchor's lead at the same locus (Aragam 2022), from the Ensembl
REST LD endpoint over 1000 Genomes phase 3, Europeans and East Asians. An empty answer (the endpoint returns no pair) is
written as such.

> [q153] rest ld/human/pairwise/rs12413409/rs77787671 (1000GENOMES:phase_3:EUR): r2 1.000000, d_prime 1.000000

> [q154] rest ld/human/pairwise/rs12413409/rs77787671 (1000GENOMES:phase_3:EAS): r2 0.980614, d_prime 0.990260

> [q155] rest ld/human/pairwise/rs1333049/rs2891168 (1000GENOMES:phase_3:EUR): r2 0.876929, d_prime 0.974484

> [q156] rest ld/human/pairwise/rs1333049/rs2891168 (1000GENOMES:phase_3:EAS): r2 0.859402, d_prime 0.938193

> [q157] rest ld/human/pairwise/rs17465637/rs17163363 (1000GENOMES:phase_3:EUR): r2 1.000000, d_prime 1.000000

> [q158] rest ld/human/pairwise/rs17465637/rs17163363 (1000GENOMES:phase_3:EAS): r2 0.898016, d_prime 0.995573

> [q159] rest ld/human/pairwise/rs17514846/rs7183988 (1000GENOMES:phase_3:EUR): r2 0.886957, d_prime 0.966547

> [q160] rest ld/human/pairwise/rs17514846/rs7183988 (1000GENOMES:phase_3:EAS): r2 0.771438, d_prime 0.983984

> [q161] rest ld/human/pairwise/rs2943634/rs952227 (1000GENOMES:phase_3:EUR): r2 1.000000, d_prime 1.000000

> [q162] rest ld/human/pairwise/rs2943634/rs952227 (1000GENOMES:phase_3:EAS): r2 0.974894, d_prime 1.000000

> [q163] rest ld/human/pairwise/rs3184504/rs10774625 (1000GENOMES:phase_3:EUR): r2 0.949450, d_prime 0.999999

> [q164] rest ld/human/pairwise/rs3184504/rs10774625 (1000GENOMES:phase_3:EAS): r2 1.000000, d_prime 1.000000

> [q165] rest ld/human/pairwise/rs4977574/rs2891168 (1000GENOMES:phase_3:EUR): r2 1.000000, d_prime 1.000000

> [q166] rest ld/human/pairwise/rs4977574/rs2891168 (1000GENOMES:phase_3:EAS): r2 1.000000, d_prime 1.000000

> [q167] rest ld/human/pairwise/rs55730499/rs10455872 (1000GENOMES:phase_3:EUR): r2 0.971595, d_prime 1.000000

> [q168] rest ld/human/pairwise/rs55730499/rs10455872 (1000GENOMES:phase_3:EAS): no pair returned

> [q169] rest ld/human/pairwise/rs599839/rs12740374 (1000GENOMES:phase_3:EUR): r2 0.937272, d_prime 0.993940

> [q170] rest ld/human/pairwise/rs599839/rs12740374 (1000GENOMES:phase_3:EAS): r2 0.603957, d_prime 0.974494

> [q171] rest ld/human/pairwise/rs6725887/rs148812085 (1000GENOMES:phase_3:EUR): r2 1.000000, d_prime 1.000000

> [q172] rest ld/human/pairwise/rs6725887/rs148812085 (1000GENOMES:phase_3:EAS): r2 1.000000, d_prime 1.000000

rs2943634 has no gene in the seed; the nearest protein-coding gene in Ensembl 116 can label its row.

> [q173] rest overlap/region (feature=gene, biotype=protein_coding) around rs2943634: nearest protein-coding gene, 473477 bp: NYAP2

## Reading 2026-11-30, record, sleep_rhythm_quirks

The module seat's review of 1.0.0: rows whose source labels the spot with a clone, pseudogene, LOC or two-name cell get the nearest protein-coding gene (0 bp: the variant lies inside it); and rs10081960's record, a C/G pair near the strand rule's frequency bound.

> [q174] rest overlap/region (feature=gene, biotype=protein_coding) around rs10113066: nearest protein-coding gene, 488657 bp: ZFHX4

> [q175] rest overlap/region (feature=gene, biotype=protein_coding) around rs10257273: nearest protein-coding gene, 6902 bp: TMEM225B

> [q176] rest overlap/region (feature=gene, biotype=protein_coding) around rs1031654: nearest protein-coding gene, 754637 bp: OLFM4

> [q177] rest overlap/region (feature=gene, biotype=protein_coding) around rs10744255: nearest protein-coding gene, 762592 bp: TMEM132B

> [q178] rest overlap/region (feature=gene, biotype=protein_coding) around rs11097861: nearest protein-coding gene, 59332 bp: CXXC4

> [q179] rest overlap/region (feature=gene, biotype=protein_coding) around rs11125776: nearest protein-coding gene, 1009972 bp: FANCL

> [q180] rest overlap/region (feature=gene, biotype=protein_coding) around rs11184946: nearest protein-coding gene, 414071 bp: PRMT6

> [q181] rest overlap/region (feature=gene, biotype=protein_coding) around rs11210206: nearest protein-coding gene, 712314 bp: LRRIQ3

> [q182] rest overlap/region (feature=gene, biotype=protein_coding) around rs112716420: nearest protein-coding gene, 85455 bp: MICALL2

> [q183] rest overlap/region (feature=gene, biotype=protein_coding) around rs11635495: nearest protein-coding gene, 8761 bp: C15orf61

> [q184] rest overlap/region (feature=gene, biotype=protein_coding) around rs11636600: nearest protein-coding gene, 18853 bp: COMMD4

> [q185] rest overlap/region (feature=gene, biotype=protein_coding) around rs11651809: nearest protein-coding gene, 7613 bp: HEXIM2

> [q186] rest overlap/region (feature=gene, biotype=protein_coding) around rs11793831: nearest protein-coding gene, 327786 bp: ELAVL2

> [q187] rest overlap/region (feature=gene, biotype=protein_coding) around rs11804386: nearest protein-coding gene, 55164 bp: LMO4

> [q188] rest overlap/region (feature=gene, biotype=protein_coding) around rs12450895: nearest protein-coding gene, 25399 bp: PRAC2

> [q189] rest overlap/region (feature=gene, biotype=protein_coding) around rs1430205: nearest protein-coding gene, 113292 bp: TMEM161B

> [q190] rest overlap/region (feature=gene, biotype=protein_coding) around rs1531133: nearest protein-coding gene, 0 bp: CRIPT

> [q191] rest overlap/region (feature=gene, biotype=protein_coding) around rs1544637: nearest protein-coding gene, 102510 bp: HNRNPA1L3

> [q192] rest overlap/region (feature=gene, biotype=protein_coding) around rs1592757: nearest protein-coding gene, 991480 bp: NUDT12

> [q193] rest overlap/region (feature=gene, biotype=protein_coding) around rs1596431: nearest protein-coding gene, 278983 bp: CETN3

> [q194] rest overlap/region (feature=gene, biotype=protein_coding) around rs1652376: nearest protein-coding gene, 0 bp: NPC1

> [q195] rest overlap/region (feature=gene, biotype=protein_coding) around rs17636328: nearest protein-coding gene, 22826 bp: CCDC167

> [q196] rest overlap/region (feature=gene, biotype=protein_coding) around rs17669584: nearest protein-coding gene, 44287 bp: GOSR1

> [q197] rest overlap/region (feature=gene, biotype=protein_coding) around rs1863115: nearest protein-coding gene, 0 bp: LRRC37A2

> [q198] rest overlap/region (feature=gene, biotype=protein_coding) around rs1923770: nearest protein-coding gene, 159170 bp: OLFM4

> [q199] rest overlap/region (feature=gene, biotype=protein_coding) around rs1942262: nearest protein-coding gene, 16099 bp: TCF4

> [q200] rest overlap/region (feature=gene, biotype=protein_coding) around rs2062113: nearest protein-coding gene, 707909 bp: GOT2

> [q201] rest overlap/region (feature=gene, biotype=protein_coding) around rs2147141: nearest protein-coding gene, 13509 bp: SOX1

> [q202] rest overlap/region (feature=gene, biotype=protein_coding) around rs2192338: nearest protein-coding gene, 844487 bp: BCL11A

> [q203] rest overlap/region (feature=gene, biotype=protein_coding) around rs2431108: nearest protein-coding gene, 1049450 bp: NUDT12

> [q204] rest overlap/region (feature=gene, biotype=protein_coding) around rs2453873: nearest protein-coding gene, 232187 bp: ETNK1

> [q205] rest overlap/region (feature=gene, biotype=protein_coding) around rs246628: nearest protein-coding gene, 86932 bp: ZNF366

> [q206] rest overlap/region (feature=gene, biotype=protein_coding) around rs2613503: nearest protein-coding gene, 91552 bp: NEGR1

> [q207] rest overlap/region (feature=gene, biotype=protein_coding) around rs28061: nearest protein-coding gene, 0 bp: PPIP5K2

> [q208] rest overlap/region (feature=gene, biotype=protein_coding) around rs2956278: nearest protein-coding gene, 555036 bp: SLC6A15

> [q209] rest overlap/region (feature=gene, biotype=protein_coding) around rs302165: nearest protein-coding gene, 0 bp: HDAC9

> [q210] rest overlap/region (feature=gene, biotype=protein_coding) around rs3104778: nearest protein-coding gene, 51938 bp: TOX3

> [q211] rest overlap/region (feature=gene, biotype=protein_coding) around rs314280: nearest protein-coding gene, 0 bp: LIN28B

> [q212] rest overlap/region (feature=gene, biotype=protein_coding) around rs324017: nearest protein-coding gene, 0 bp: NAB2

> [q213] rest overlap/region (feature=gene, biotype=protein_coding) around rs35859241: nearest protein-coding gene, 3248 bp: DMXL2

> [q214] rest overlap/region (feature=gene, biotype=protein_coding) around rs35881094: nearest protein-coding gene, 454376 bp: FANCL

> [q215] rest overlap/region (feature=gene, biotype=protein_coding) around rs4577309: nearest protein-coding gene, 0 bp: MFSD6

> [q216] rest overlap/region (feature=gene, biotype=protein_coding) around rs476141: nearest protein-coding gene, 35425 bp: ZBTB18

> [q217] rest overlap/region (feature=gene, biotype=protein_coding) around rs4886140: nearest protein-coding gene, 406198 bp: DIAPH3

> [q218] rest overlap/region (feature=gene, biotype=protein_coding) around rs62158170: nearest protein-coding gene, 45597 bp: PAX8

> [q219] rest overlap/region (feature=gene, biotype=protein_coding) around rs6593005: nearest protein-coding gene, 518704 bp: POM121L12

> [q220] rest overlap/region (feature=gene, biotype=protein_coding) around rs6785034: nearest protein-coding gene, 10033 bp: VPS8

> [q221] rest overlap/region (feature=gene, biotype=protein_coding) around rs6798941: nearest protein-coding gene, 0 bp: STIMATE-MUSTN1

> [q222] rest overlap/region (feature=gene, biotype=protein_coding) around rs72826719: nearest protein-coding gene, 175824 bp: MEIS1

> [q223] rest overlap/region (feature=gene, biotype=protein_coding) around rs8012503: nearest protein-coding gene, 285986 bp: MDGA2

> [q224] rest overlap/region (feature=gene, biotype=protein_coding) around rs8016028: nearest protein-coding gene, 388632 bp: FOXG1

> [q225] rest overlap/region (feature=gene, biotype=protein_coding) around rs9626920: nearest protein-coding gene, 55853 bp: WNT7B

> [q226] rest overlap/region (feature=gene, biotype=protein_coding) around rs9845387: nearest protein-coding gene, 0 bp: LSAMP

> [q227] rest rs10081960 mappings: GRCh38 1:169143161-169143161 C/G | minor_allele: G | MAF: 0.239992

## Reading 2026-11-30, record, coronary

Allele frequencies in 1000 Genomes phase 3 (Europeans, East Asians) for coronary's 9p21 rows and rs688034, from which
the rows' genotype shares are estimated (Hardy-Weinberg proportions, not observed counts).

> [q228] rest variation/human/rs4977574?pops=1, 1000GENOMES:phase_3:EUR: A 0.508, G 0.492

> [q229] rest variation/human/rs4977574?pops=1, 1000GENOMES:phase_3:EAS: A 0.4692, G 0.5308

> [q230] rest variation/human/rs1333049?pops=1, 1000GENOMES:phase_3:EUR: C 0.4722, G 0.5278

> [q231] rest variation/human/rs1333049?pops=1, 1000GENOMES:phase_3:EAS: C 0.5367, G 0.4633

> [q232] rest variation/human/rs688034?pops=1, 1000GENOMES:phase_3:EUR: C 0.6918, T 0.3082

> [q233] rest variation/human/rs688034?pops=1, 1000GENOMES:phase_3:EAS: C 0.998, T 0.002

> [q234] rest variation/human/rs2891168?pops=1, 1000GENOMES:phase_3:EUR: A 0.508, G 0.492

> [q235] rest variation/human/rs2891168?pops=1, 1000GENOMES:phase_3:EAS: A 0.4692, G 0.5308

Allele frequencies in 1000 Genomes phase 3 for the eight legacy coronary rows kept beside a lead (Decision 2) and
their leads, read 2026-11-30, for the genotype shares their texts estimate.

> [q236] rest variation/human/rs599839?pops=1, 1000GENOMES:phase_3:EUR: A 0.7783, G 0.2217

> [q237] rest variation/human/rs599839?pops=1, 1000GENOMES:phase_3:EAS: A 0.9345, G 0.0655

> [q238] rest variation/human/rs12740374?pops=1, 1000GENOMES:phase_3:EUR: G 0.7873, T 0.2127

> [q239] rest variation/human/rs12740374?pops=1, 1000GENOMES:phase_3:EAS: G 0.9573, T 0.0427

> [q240] rest variation/human/rs17465637?pops=1, 1000GENOMES:phase_3:EUR: A 0.2624, C 0.7376

> [q241] rest variation/human/rs17465637?pops=1, 1000GENOMES:phase_3:EAS: A 0.3948, C 0.6052

> [q242] rest variation/human/rs17163363?pops=1, 1000GENOMES:phase_3:EUR: C 0.2624, T 0.7376

> [q243] rest variation/human/rs17163363?pops=1, 1000GENOMES:phase_3:EAS: C 0.4187, T 0.5813

> [q244] rest variation/human/rs12413409?pops=1, 1000GENOMES:phase_3:EUR: A 0.0895, G 0.9105

> [q245] rest variation/human/rs12413409?pops=1, 1000GENOMES:phase_3:EAS: A 0.2857, G 0.7143

> [q246] rest variation/human/rs77787671?pops=1, 1000GENOMES:phase_3:EUR: C 0.9105, T 0.0895

> [q247] rest variation/human/rs77787671?pops=1, 1000GENOMES:phase_3:EAS: C 0.7143, T 0.2857

> [q248] rest variation/human/rs17514846?pops=1, 1000GENOMES:phase_3:EUR: A 0.4612, C 0.5388

> [q249] rest variation/human/rs17514846?pops=1, 1000GENOMES:phase_3:EAS: A 0.1587, C 0.8413

> [q250] rest variation/human/rs7183988?pops=1, 1000GENOMES:phase_3:EUR: G 0.5258, T 0.4742

> [q251] rest variation/human/rs7183988?pops=1, 1000GENOMES:phase_3:EAS: G 0.8085, T 0.1915

> [q252] rest variation/human/rs2943634?pops=1, 1000GENOMES:phase_3:EUR: A 0.341, C 0.6521, G 0.007

> [q253] rest variation/human/rs2943634?pops=1, 1000GENOMES:phase_3:EAS: A 0.0843, C 0.9157

> [q254] rest variation/human/rs952227?pops=1, 1000GENOMES:phase_3:EUR: A 0.341, G 0.659

> [q255] rest variation/human/rs952227?pops=1, 1000GENOMES:phase_3:EAS: A 0.0863, G 0.9137

> [q256] rest variation/human/rs3184504?pops=1, 1000GENOMES:phase_3:EUR: C 0.5358, T 0.4642

> [q257] rest variation/human/rs3184504?pops=1, 1000GENOMES:phase_3:EAS: C 0.997, T 0.003

> [q258] rest variation/human/rs10774625?pops=1, 1000GENOMES:phase_3:EUR: A 0.4771, G 0.5229

> [q259] rest variation/human/rs10774625?pops=1, 1000GENOMES:phase_3:EAS: A 0.003, G 0.997

> [q260] rest variation/human/rs55730499?pops=1, 1000GENOMES:phase_3:EUR: C 0.9245, T 0.0755

> [q261] rest variation/human/rs55730499?pops=1, 1000GENOMES:phase_3:EAS: C 0.999, T 0.001

> [q262] rest variation/human/rs10455872?pops=1, 1000GENOMES:phase_3:EUR: A 0.9264, G 0.0736

> [q263] rest variation/human/rs10455872?pops=1, 1000GENOMES:phase_3:EAS: A 0.995, G 0.005

> [q264] rest variation/human/rs6725887?pops=1, 1000GENOMES:phase_3:EUR: C 0.1302, T 0.8698

> [q265] rest variation/human/rs6725887?pops=1, 1000GENOMES:phase_3:EAS: C 0.0159, T 0.9841

> [q266] rest variation/human/rs148812085?pops=1, 1000GENOMES:phase_3:EUR: C 0.8698, T 0.1302

> [q267] rest variation/human/rs148812085?pops=1, 1000GENOMES:phase_3:EAS: C 0.9841, T 0.0159

## Reading 2026-11-30, record, coronary

1000 Genomes phase 3 allele frequencies (Europeans, then East Asians) for the GUCY1A1 legacy row rs7692387 and its
anchor lead rs3796587, and for the APOB anchor lead rs515135, to estimate genotype shares and check allele pairing.

> [q268] rest variation/human/rs7692387?pops=1, 1000GENOMES:phase_3:EUR: A 0.2048, G 0.7952

> [q269] rest variation/human/rs7692387?pops=1, 1000GENOMES:phase_3:EAS: A 0.2113, G 0.7887

> [q270] rest variation/human/rs3796587?pops=1, 1000GENOMES:phase_3:EUR: C 0.7952, G 0.2048

> [q271] rest variation/human/rs3796587?pops=1, 1000GENOMES:phase_3:EAS: C 0.7867, G 0.2133

> [q272] rest variation/human/rs515135?pops=1, 1000GENOMES:phase_3:EUR: C 0.7962, T 0.2038

> [q273] rest variation/human/rs515135?pops=1, 1000GENOMES:phase_3:EAS: C 0.9167, T 0.0833

## Reading 2026-12-01, record, coronary

Linkage and 1000 Genomes phase 3 allele frequencies at CXCL12 (10q11): the legacy rows rs1746048 and rs501120 and the
anchor's lead rs494207, for their locus overlap and allele pairing.

> [q274] rest ld/human/pairwise/rs1746048/rs494207 (1000GENOMES:phase_3:EUR): r2 0.704333, d_prime 0.948597

> [q275] rest ld/human/pairwise/rs1746048/rs494207 (1000GENOMES:phase_3:EAS): r2 0.824683, d_prime 0.984768

> [q276] rest ld/human/pairwise/rs501120/rs494207 (1000GENOMES:phase_3:EUR): r2 0.713885, d_prime 0.958830

> [q277] rest ld/human/pairwise/rs501120/rs494207 (1000GENOMES:phase_3:EAS): r2 0.973839, d_prime 0.995545

> [q278] rest ld/human/pairwise/rs1746048/rs501120 (1000GENOMES:phase_3:EUR): r2 0.992042, d_prime 1.000000

> [q279] rest ld/human/pairwise/rs1746048/rs501120 (1000GENOMES:phase_3:EAS): r2 0.848177, d_prime 0.989957

> [q280] rest variation/human/rs1746048?pops=1, 1000GENOMES:phase_3:EUR: C 0.8549, T 0.1451

> [q281] rest variation/human/rs1746048?pops=1, 1000GENOMES:phase_3:EAS: C 0.6895, T 0.3105

> [q282] rest variation/human/rs501120?pops=1, 1000GENOMES:phase_3:EUR: C 0.1461, T 0.8539

> [q283] rest variation/human/rs501120?pops=1, 1000GENOMES:phase_3:EAS: C 0.3423, T 0.6577

> [q284] rest variation/human/rs494207?pops=1, 1000GENOMES:phase_3:EUR: A 0.1173, G 0.8827

> [q285] rest variation/human/rs494207?pops=1, 1000GENOMES:phase_3:EAS: A 0.3462, G 0.6538

## Reading 2026-12-01, record, coronary

Linkage and 1000 Genomes phase 3 allele frequencies at PCSK9 (1p32): the legacy row rs11206510 and the anchor's lead
rs34232196 (near BSND).

> [q286] rest ld/human/pairwise/rs11206510/rs34232196 (1000GENOMES:phase_3:EUR): r2 0.554096, d_prime 0.901776

> [q287] rest ld/human/pairwise/rs11206510/rs34232196 (1000GENOMES:phase_3:EAS): r2 0.244840, d_prime 0.942044

> [q288] rest variation/human/rs11206510?pops=1, 1000GENOMES:phase_3:EUR: C 0.172, T 0.828

> [q289] rest variation/human/rs11206510?pops=1, 1000GENOMES:phase_3:EAS: C 0.0446, T 0.9554

> [q290] rest variation/human/rs34232196?pops=1, 1000GENOMES:phase_3:EUR: C 0.7664, T 0.2336

> [q291] rest variation/human/rs34232196?pops=1, 1000GENOMES:phase_3:EAS: C 0.8552, T 0.1448

## Reading 2026-12-01, record, coronary

Linkage and 1000 Genomes phase 3 allele frequencies at SMAD3 (15q22): the legacy row rs17228212 and the anchor-era
lead rs56062135.

> [q292] rest ld/human/pairwise/rs17228212/rs56062135 (1000GENOMES:phase_3:EUR): r2 0.111811, d_prime 0.999969

> [q293] rest ld/human/pairwise/rs17228212/rs56062135 (1000GENOMES:phase_3:EAS): no pair returned

> [q294] rest variation/human/rs17228212?pops=1, 1000GENOMES:phase_3:EUR: C 0.2903, T 0.7097

> [q295] rest variation/human/rs17228212?pops=1, 1000GENOMES:phase_3:EAS: C 0.001, T 0.999

## Reading 2026-12-01, record, coronary

Linkage and 1000 Genomes phase 3 allele frequencies at LDLR (19p13): the legacy row rs1122608 and the anchor's lead
rs55997232.

> [q296] rest ld/human/pairwise/rs1122608/rs55997232 (1000GENOMES:phase_3:EUR): r2 0.195954, d_prime 0.721107

> [q297] rest ld/human/pairwise/rs1122608/rs55997232 (1000GENOMES:phase_3:EAS): no pair returned

> [q298] rest variation/human/rs1122608?pops=1, 1000GENOMES:phase_3:EUR: G 0.7505, T 0.2495

> [q299] rest variation/human/rs1122608?pops=1, 1000GENOMES:phase_3:EAS: G 0.9206, T 0.0794

> [q300] rest variation/human/rs55997232?pops=1, 1000GENOMES:phase_3:EUR: C 0.8887, T 0.1113

> [q301] rest variation/human/rs55997232?pops=1, 1000GENOMES:phase_3:EAS: C 0.9861, T 0.0139

## Reading 2026-12-01, record, coronary

Linkage and 1000 Genomes phase 3 allele frequencies at MTHFD1L (6q25): the legacy row rs6922269 and rs803463, the
anchor's best MTHFD1L variant (not genome-wide significant there).

> [q302] rest ld/human/pairwise/rs6922269/rs803463 (1000GENOMES:phase_3:EUR): no pair returned

> [q303] rest ld/human/pairwise/rs6922269/rs803463 (1000GENOMES:phase_3:EAS): no pair returned

> [q304] rest variation/human/rs6922269?pops=1, 1000GENOMES:phase_3:EUR: A 0.2654, G 0.7346

> [q305] rest variation/human/rs6922269?pops=1, 1000GENOMES:phase_3:EAS: A 0.0337, G 0.9663

## Reading 2026-12-01, record, coronary

1000 Genomes phase 3 allele frequencies for the legacy row rs964184 (APOA5 cluster, 11q23), itself an anchor lead.

> [q306] rest variation/human/rs964184?pops=1, 1000GENOMES:phase_3:EUR: C 0.838, G 0.162

> [q307] rest variation/human/rs964184?pops=1, 1000GENOMES:phase_3:EAS: C 0.7599, G 0.2401

## Reading 2026-12-01, record, coronary

1000 Genomes phase 3 allele frequencies for the legacy row rs8055236 (CDH13, 16q23).

> [q308] rest variation/human/rs8055236?pops=1, 1000GENOMES:phase_3:EUR: G 0.8181, T 0.1819

> [q309] rest variation/human/rs8055236?pops=1, 1000GENOMES:phase_3:EAS: G 0.869, T 0.131

## Reading 2026-12-01, record, coronary

1000 Genomes phase 3 allele frequencies for the WTCCC legacy rows rs17672135 (FMN2), rs383830 (APC) and rs7250581
(VSTM2B).

> [q310] rest variation/human/rs17672135?pops=1, 1000GENOMES:phase_3:EUR: C 0.1093, T 0.8907

> [q311] rest variation/human/rs17672135?pops=1, 1000GENOMES:phase_3:EAS: C 0.1488, T 0.8512

> [q312] rest variation/human/rs383830?pops=1, 1000GENOMES:phase_3:EUR: A 0.1899, T 0.8101

> [q313] rest variation/human/rs383830?pops=1, 1000GENOMES:phase_3:EAS: A 0.1518, T 0.8482

> [q314] rest variation/human/rs7250581?pops=1, 1000GENOMES:phase_3:EUR: A 0.163, G 0.837

> [q315] rest variation/human/rs7250581?pops=1, 1000GENOMES:phase_3:EAS: G 1

## Reading 2026-12-01, record, coronary

Alleles and 1000 Genomes phase 3 frequencies for the anchor lead rs75655731 (LINC00599, 8p23). The seed's alleles, C
and G, are two of Ensembl's three; C is rare in Europeans and about 8 in 100 in East Asians.

> [q316] rest variation/human/rs75655731?pops=1, 1000GENOMES:phase_3:EUR: C 0.003, G 0.997

> [q317] rest variation/human/rs75655731?pops=1, 1000GENOMES:phase_3:EAS: C 0.0843, G 0.9157

> [q318] rest variation/human/rs75655731, GRCh38 8:9863884 allele string G/A/C

## Reading 2026-12-01, record, coronary

LD and 1000 Genomes European frequencies pairing two Table 17 leads with Tcheandjieu 2022's leads at the same loci
(pmid-35915156): MECOM rs11721038 with rs16853198, GNPDA2 rs12641981 with rs10938398. In each pair the alleles of
matching frequency go together (T with A at MECOM, T with A at GNPDA2); the opposite phase would cap r2 near 0.01 and
0.5 respectively, below the reported r2.

> [q319] rest ld/human/pairwise/rs11721038/rs16853198 (1000GENOMES:phase_3:EUR): r2 0.938072, d_prime 1.000000

> [q320] rest variation/human/rs11721038?pops=1, 1000GENOMES:phase_3:EUR: C 0.0875, T 0.9125

> [q321] rest variation/human/rs16853198?pops=1, 1000GENOMES:phase_3:EUR: A 0.9175, G 0.0825

> [q322] rest ld/human/pairwise/rs12641981/rs10938398 (1000GENOMES:phase_3:EUR): r2 0.991869, d_prime 1.000000

> [q323] rest variation/human/rs12641981?pops=1, 1000GENOMES:phase_3:EUR: C 0.5815, T 0.4185

> [q324] rest variation/human/rs10938398?pops=1, 1000GENOMES:phase_3:EUR: A 0.4205, G 0.5795

## Reading 2026-12-14, record, big_five_personality_snps

European frequencies of the C/G and A/T pairs that `curate check alleles` found between 0.4 and 0.6 without the strand flag.

> [q325] rest variation/human/rs12632202?pops=1, 1000GENOMES:phase_3:EUR: C 0.4294, G 0.5706

> [q326] rest variation/human/rs4902704?pops=1, 1000GENOMES:phase_3:EUR: C 0.5934, G 0.4066

> [q327] rest variation/human/rs804372?pops=1, 1000GENOMES:phase_3:EUR: C 0.4105, G 0.5895

> [q328] rest variation/human/rs923724?pops=1, 1000GENOMES:phase_3:EUR: C 0.5716, G 0.4284

> [q330] rest variation/human/rs1407258?pops=1, 1000GENOMES:phase_3:EUR: A 0.4066, T 0.5934

## Reading 2026-12-14, record, sleep_rhythm_quirks

The European frequencies of the C/G and A/T pairs that `curate check alleles` found between 0.4 and 0.6 without the strand flag.

> [q329] rest variation/human/rs112520848?pops=1, 1000GENOMES:phase_3:EUR: C 0.4215, G 0.5785

> [q331] rest variation/human/rs10984506?pops=1, 1000GENOMES:phase_3:EUR: A 0.5974, T 0.4026

## Reading 2026-12-26, record, coronary

Linkage and European frequencies for ten leads of the anchor, and the sequenced frequency of rs527052, whose G the anchor puts at about 0.10:

> [q332] rest ld/human/pairwise/rs41312891/rs62578408?population_name=1000GENOMES:phase_3:EUR: r2 0.982567, D' 1.000000

> [q333] rest ld/human/pairwise/rs12468870/rs4346430?population_name=1000GENOMES:phase_3:EUR: r2 0.991644, D' 1.000000

> [q334] rest ld/human/pairwise/rs15052/rs73045269?population_name=1000GENOMES:phase_3:EUR: r2 0.947994, D' 0.984706

> [q335] rest variation/human/rs10857147?pops=1, 1000GENOMES:phase_3:EUR: A 0.7356, T 0.2644

> [q336] rest variation/human/rs11316597?pops=1, 1000GENOMES:phase_3:EUR: TTTTTTTTT 0.7227, TTTTTTTTTT 0.2773

> [q337] rest variation/human/rs41312891?pops=1, 1000GENOMES:phase_3:EUR: CAAACAAACAAACAAAC 0.0596, CAAACAAACAAACAAACAAAC 0.9404

> [q338] rest variation/human/rs4345341?pops=1, 1000GENOMES:phase_3:EUR: A 0.1571, T 0.8429

> [q339] rest variation/human/rs5887949?pops=1, 1000GENOMES:phase_3:EUR: CCCTG 0.2097, CCCTGCTCTCCCCTG 0.7903

> [q340] rest variation/human/rs60315715?pops=1, 1000GENOMES:phase_3:EUR: TTA 0.1581, TTATGGTATTA 0.8419

> [q341] rest variation/human/rs11410951?pops=1, 1000GENOMES:phase_3:EUR: AAAAAAA 0.6620, AAAAAAAA 0.3380

> [q342] rest variation/human/rs12468870?pops=1, 1000GENOMES:phase_3:EUR: C 0.6153, G 0.3847

> [q343] rest variation/human/rs35219138?pops=1, 1000GENOMES:phase_3:EUR: TTTTTTTT 0.3738, TTTTTTTTT 0.6262

> [q344] rest variation/human/rs75082222?pops=1, 1000GENOMES:phase_3:EUR: AAA 0.6859, AAAA 0.3141

> [q345] rest variation/human/rs527052?pops=1, gnomADg:nfe: A 0.9995, G 0.0005263

## Reading 2026-12-26, record, eyes_ears

European frequencies of three spots whose second letter had been written wrongly:

> [q346] rest variation/human/rs249768?pops=1, gnomADg:nfe: G 0.7911, T 0.2089

> [q347] rest variation/human/rs116998555?pops=1, gnomADg:nfe: C 0.9987, T 0.001264

> [q348] rest variation/human/rs544072714?pops=1, gnomADg:nfe: C 0.9986, T 0.001397

## Reading 2026-12-27, record, coronary

The record of rs527052 read again after the model-reviewer found that the panels in it disagree with each other
(655493352). TOPMed puts G on about 10.5 per cent of chromosomes, close to the 9.8 per cent Aragam 2022's table
implies, where gnomAD's genomes show it on under 0.1 per cent overall and 0.05 per cent in non-Finnish Europeans
(q345); the ALFA panel's European group sits between, at 4.3 per cent. The site lies in a stretch of repeated letters.
So the disagreement is between datasets and is not settled: neither "the paper's frequency is wrong" nor "sequenced
genomes never show G" follows from this record.

> [q349] rest variation/human/rs527052?pops=1, TOPMed: G 0.105361239

> [q350] rest variation/human/rs527052?pops=1, gnomADg:ALL: G 0.0009599

> [q351] rest variation/human/rs527052?pops=1, ALFA:SAMN10492695: G 0.04334
