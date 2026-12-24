---
key: db-finngen-r12
database: finngen
release: "R12"
url: https://storage.googleapis.com/finngen-public-data-r12/summary_stats/release/
accessed: 2026-12-24
depth: record
---

## Reading 2026-12-24, record, brain_ageing

FinnGen release R12 public summary statistics, the full per-endpoint files `finngen_R12_G6_EPLEPSY.gz` (epilepsy) and
`finngen_R12_GE.gz` (generalised epilepsy), read at the lead variants of the 2023 epilepsy consortium paper's Table 1
(pmid-37653029), one line per FinnGen record as cached: the rsid, the endpoint with its case and control counts (from
FinnGen's own phenotype list, https://r12.finngen.fi/api/phenos), position on GRCh38, the reference and the alternate
allele, the beta per copy of the alternate allele (a log odds ratio, FinnGen's regression), its standard error, the P
value and the alternate allele's frequency overall, in cases and in controls. Every figure here was measured in
Finland alone, and the endpoints are diagnoses from national health registers, not a specialist's classification.
rs4596374 has no record: it failed FinnGen's quality control (ExcessHet). At rs62014006 FinnGen's T>G record gives T a
frequency near 0.47 where the paper gives 0.05, at a site Ensembl lists with four alleles: which version each source
means is unknown, and that record is not one to cite for the paper's allele. The lead table that turns each beta to the
paper's allele is `scout/leads/pmid-37653029-finngen-r12.tsv`.

> [q1] rs13032423 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 2:57764977 ref G alt A | beta -0.0357652 per alt allele | sebeta 0.0116083 | P 0.002063 | af_alt 0.490157 | af_alt_cases 0.481575 | af_alt_controls 0.490515

> [q2] rs13032423 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 2:57764977 ref G alt A | beta -0.080865 per alt allele | sebeta 0.0346508 | P 0.019611 | af_alt 0.491009 | af_alt_cases 0.472201 | af_alt_controls 0.491075

> [q3] rs59237858 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 2:166084257 ref C alt T | beta -0.0526195 per alt allele | sebeta 0.0144942 | P 0.000283002 | af_alt 0.206013 | af_alt_cases 0.198133 | af_alt_controls 0.206342

> [q4] rs59237858 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 2:166084257 ref C alt T | beta 0.0142792 per alt allele | sebeta 0.0428587 | P 0.739008 | af_alt 0.206598 | af_alt_cases 0.208199 | af_alt_controls 0.206592

> [q5] rs4744696 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 9:73820304 ref A alt G | beta 0.0214691 per alt allele | sebeta 0.0150533 | P 0.15381 | af_alt 0.182185 | af_alt_cases 0.185048 | af_alt_controls 0.182065

> [q6] rs4744696 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 9:73820304 ref A alt G | beta 0.0356394 per alt allele | sebeta 0.0447356 | P 0.425643 | af_alt 0.182282 | af_alt_cases 0.18831 | af_alt_controls 0.182261

> [q7] rs3740422 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 10:101806203 ref G alt C | beta 0.0143942 per alt allele | sebeta 0.0121557 | P 0.236352 | af_alt 0.348809 | af_alt_cases 0.352378 | af_alt_controls 0.34866

> [q8] rs3740422 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 10:101806203 ref G alt C | beta 0.0964852 per alt allele | sebeta 0.0356576 | P 0.0068124 | af_alt 0.348506 | af_alt_cases 0.372417 | af_alt_controls 0.348423

> [q9] rs876793 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 1:237688783 ref T alt C | beta 0.0011377 per alt allele | sebeta 0.0131028 | P 0.930808 | af_alt 0.272416 | af_alt_cases 0.2707 | af_alt_controls 0.272488

> [q10] rs876793 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 1:237688783 ref T alt C | beta 0.103697 per alt allele | sebeta 0.0380675 | P 0.00644926 | af_alt 0.271796 | af_alt_cases 0.293028 | af_alt_controls 0.271722

> [q11] rs11688767 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 2:57761059 ref A alt T | beta -0.0216289 per alt allele | sebeta 0.0116557 | P 0.0635024 | af_alt 0.45432 | af_alt_cases 0.448938 | af_alt_controls 0.454544

> [q12] rs11688767 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 2:57761059 ref A alt T | beta -0.0720144 per alt allele | sebeta 0.0347514 | P 0.0382402 | af_alt 0.455122 | af_alt_cases 0.437616 | af_alt_controls 0.455184

> [q13] rs62151809 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 2:103816798 ref C alt T | beta 0.0360776 per alt allele | sebeta 0.0116339 | P 0.00192819 | af_alt 0.457981 | af_alt_cases 0.466314 | af_alt_controls 0.457633

> [q14] rs62151809 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 2:103816798 ref C alt T | beta 0.120143 per alt allele | sebeta 0.0343922 | P 0.000477057 | af_alt 0.458348 | af_alt_cases 0.489203 | af_alt_controls 0.45824

> [q15] rs11890028 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 2:166086767 ref T alt G | beta -0.0677604 per alt allele | sebeta 0.0140116 | P 1.32465e-06 | af_alt 0.226533 | af_alt_cases 0.216052 | af_alt_controls 0.226971

> [q16] rs11890028 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 2:166086767 ref T alt G | beta -0.0624514 per alt allele | sebeta 0.0414692 | P 0.132075 | af_alt 0.227087 | af_alt_cases 0.215803 | af_alt_controls 0.227126

> [q17] rs6721964 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 2:190713628 ref G alt A | beta -0.00999391 per alt allele | sebeta 0.0119284 | P 0.402129 | af_alt 0.615483 | af_alt_cases 0.612679 | af_alt_controls 0.6156

> [q18] rs6721964 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 2:190713628 ref G alt A | beta -0.0761687 per alt allele | sebeta 0.0355455 | P 0.0321248 | af_alt 0.615743 | af_alt_cases 0.597512 | af_alt_controls 0.615807

> [q19] rs9861238 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 3:36284531 ref A alt G | beta 0.0274525 per alt allele | sebeta 0.0116168 | P 0.0181197 | af_alt 0.488635 | af_alt_cases 0.494527 | af_alt_controls 0.488389

> [q20] rs9861238 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 3:36284531 ref A alt G | beta 0.112572 per alt allele | sebeta 0.0343064 | P 0.001033 | af_alt 0.488406 | af_alt_cases 0.518972 | af_alt_controls 0.4883

> [q21] rs739431 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 3:50217873 ref A alt G | beta 0.018872 per alt allele | sebeta 0.0163012 | P 0.246984 | af_alt 0.148868 | af_alt_cases 0.151101 | af_alt_controls 0.148774

> [q22] rs739431 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 3:50217873 ref A alt G | beta -0.0194966 per alt allele | sebeta 0.0484747 | P 0.687535 | af_alt 0.148973 | af_alt_cases 0.147033 | af_alt_controls 0.14898

> [q23] rs1463849 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 4:31147224 ref A alt G | beta 0.0256713 per alt allele | sebeta 0.0119741 | P 0.0320413 | af_alt 0.381718 | af_alt_cases 0.386705 | af_alt_controls 0.38151

> [q24] rs1463849 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 4:31147224 ref A alt G | beta 0.0700363 per alt allele | sebeta 0.0357195 | P 0.0499103 | af_alt 0.381544 | af_alt_cases 0.398227 | af_alt_controls 0.381486

> [q25] rs2905552 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 5:137293595 ref G alt C | beta -0.0115218 per alt allele | sebeta 0.0116149 | P 0.321205 | af_alt 0.491595 | af_alt_cases 0.489079 | af_alt_controls 0.491701

> [q26] rs2905552 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 5:137293595 ref G alt C | beta -0.0671421 per alt allele | sebeta 0.0346454 | P 0.052626 | af_alt 0.49227 | af_alt_cases 0.475157 | af_alt_controls 0.492329

> [q27] rs13219424 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 6:128010939 ref C alt T | beta -0.0363314 per alt allele | sebeta 0.011891 | P 0.00224786 | af_alt 0.399807 | af_alt_cases 0.391092 | af_alt_controls 0.400171

> [q28] rs13219424 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 6:128010939 ref C alt T | beta -0.0365246 per alt allele | sebeta 0.0353744 | P 0.301831 | af_alt 0.401106 | af_alt_cases 0.391704 | af_alt_controls 0.401139

> [q29] rs37276 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 7:41303926 ref G alt T | beta -0.0224949 per alt allele | sebeta 0.014212 | P 0.113466 | af_alt 0.212417 | af_alt_cases 0.207795 | af_alt_controls 0.21261

> [q30] rs37276 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 7:41303926 ref G alt T | beta -0.0961935 per alt allele | sebeta 0.0422042 | P 0.0226527 | af_alt 0.212441 | af_alt_cases 0.197349 | af_alt_controls 0.212493

> [q31] rs2780103 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 9:83959653 ref C alt T | beta -0.0382272 per alt allele | sebeta 0.0133722 | P 0.00425373 | af_alt 0.254636 | af_alt_cases 0.247995 | af_alt_controls 0.254914

> [q32] rs2780103 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 9:83959653 ref C alt T | beta 0.0170879 per alt allele | sebeta 0.0396843 | P 0.666762 | af_alt 0.254666 | af_alt_cases 0.257351 | af_alt_controls 0.254657

> [q33] rs11191156 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 10:101943006 ref A alt G | beta 0.0140214 per alt allele | sebeta 0.0121477 | P 0.2484 | af_alt 0.34862 | af_alt_cases 0.352136 | af_alt_controls 0.348473

> [q34] rs11191156 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 10:101943006 ref A alt G | beta 0.0977693 per alt allele | sebeta 0.0356244 | P 0.00606122 | af_alt 0.348321 | af_alt_cases 0.372585 | af_alt_controls 0.348237

> [q35] rs114131287 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 12:51938539 ref T alt A | beta 0.00647828 per alt allele | sebeta 0.114906 | P 0.95504 | af_alt 0.00269557 | af_alt_cases 0.00265699 | af_alt_controls 0.00269718

> [q36] rs114131287 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 12:51938539 ref T alt A | beta 0.275537 per alt allele | sebeta 0.329095 | P 0.402448 | af_alt 0.00272872 | af_alt_cases 0.00361643 | af_alt_controls 0.00272562

> [q37] rs62014006 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 16:7294940 ref T alt G | beta -0.00304887 per alt allele | sebeta 0.0116424 | P 0.793416 | af_alt 0.526068 | af_alt_cases 0.525024 | af_alt_controls 0.526112

> [q38] rs62014006 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 16:7294940 ref T alt G | beta -0.0431265 per alt allele | sebeta 0.0347585 | P 0.214699 | af_alt 0.526497 | af_alt_cases 0.515386 | af_alt_controls 0.526536

> [q39] rs2585398 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 17:8151542 ref C alt A | beta -0.0221512 per alt allele | sebeta 0.0119676 | P 0.0641786 | af_alt 0.61805 | af_alt_cases 0.613713 | af_alt_controls 0.618231

> [q40] rs2585398 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 17:8151542 ref C alt A | beta 0.0596817 per alt allele | sebeta 0.035658 | P 0.0941846 | af_alt 0.6187 | af_alt_cases 0.631929 | af_alt_controls 0.618654

> [q41] rs16955463 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 17:48322135 ref G alt T | beta -0.0370698 per alt allele | sebeta 0.0126266 | P 0.00332629 | af_alt 0.304004 | af_alt_cases 0.297616 | af_alt_controls 0.304271

> [q42] rs16955463 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 17:48322135 ref G alt T | beta -0.158109 per alt allele | sebeta 0.0380275 | P 3.21388e-05 | af_alt 0.303936 | af_alt_cases 0.270761 | af_alt_controls 0.304052

> [q43] rs75483641 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 19:2123929 ref C alt T | beta -0.0142363 per alt allele | sebeta 0.0158855 | P 0.370156 | af_alt 0.158397 | af_alt_cases 0.157025 | af_alt_controls 0.158454

> [q44] rs75483641 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 19:2123929 ref C alt T | beta -0.106686 per alt allele | sebeta 0.0473806 | P 0.0243422 | af_alt 0.158816 | af_alt_cases 0.144637 | af_alt_controls 0.158865

> [q45] rs1487946 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 21:20303530 ref G alt A | beta 0.0138834 per alt allele | sebeta 0.0120616 | P 0.249713 | af_alt 0.638951 | af_alt_cases 0.641563 | af_alt_controls 0.638842

> [q46] rs1487946 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 21:20303530 ref G alt A | beta 0.032878 per alt allele | sebeta 0.0359859 | P 0.360908 | af_alt 0.638441 | af_alt_cases 0.64586 | af_alt_controls 0.638415

> [q47] rs7277479 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 21:30789699 ref A alt G | beta 0.0182637 per alt allele | sebeta 0.0119727 | P 0.12715 | af_alt 0.626755 | af_alt_cases 0.629066 | af_alt_controls 0.626659

> [q48] rs7277479 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 21:30789699 ref A alt G | beta 0.0460751 per alt allele | sebeta 0.0357183 | P 0.197065 | af_alt 0.626168 | af_alt_cases 0.635618 | af_alt_controls 0.626135

> [q49] rs469999 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 22:48241244 ref A alt G | beta 0.0158878 per alt allele | sebeta 0.0122835 | P 0.195866 | af_alt 0.662082 | af_alt_cases 0.665636 | af_alt_controls 0.661933

> [q50] rs469999 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 22:48241244 ref A alt G | beta 0.0829858 per alt allele | sebeta 0.0366912 | P 0.0237137 | af_alt 0.662118 | af_alt_cases 0.680918 | af_alt_controls 0.662053

> [q51] rs12185644 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 2:57824634 ref C alt A | beta -0.0550464 per alt allele | sebeta 0.012711 | P 1.4871e-05 | af_alt 0.711881 | af_alt_cases 0.701226 | af_alt_controls 0.712326

> [q52] rs12185644 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 2:57824634 ref C alt A | beta -0.130715 per alt allele | sebeta 0.03725 | P 0.000449583 | af_alt 0.71275 | af_alt_cases 0.683991 | af_alt_controls 0.712851

> [q53] rs17537141 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 4:46300407 ref T alt C | beta -0.0160015 per alt allele | sebeta 0.0186161 | P 0.390037 | af_alt 0.110899 | af_alt_cases 0.108657 | af_alt_controls 0.110993

> [q54] rs17537141 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 4:46300407 ref T alt C | beta 0.0285903 per alt allele | sebeta 0.0555522 | P 0.606794 | af_alt 0.110979 | af_alt_cases 0.113015 | af_alt_controls 0.110971

> [q55] rs3019359 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 8:108742712 ref T alt C | beta 0.0147469 per alt allele | sebeta 0.0119777 | P 0.218251 | af_alt 0.609447 | af_alt_cases 0.616012 | af_alt_controls 0.609173

> [q56] rs3019359 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 8:108742712 ref T alt C | beta 0.016242 per alt allele | sebeta 0.0356752 | P 0.648911 | af_alt 0.609062 | af_alt_cases 0.614047 | af_alt_controls 0.609045

> [q57] rs1046276 | finngen R12 G6_EPLEPSY (Epilepsy, 15645 cases, 374605 controls) | 16:30903305 ref T alt C | beta -0.0121982 per alt allele | sebeta 0.012234 | P 0.318731 | af_alt 0.659787 | af_alt_cases 0.65788 | af_alt_controls 0.659867

> [q58] rs1046276 | finngen R12 GE (Generalized epilepsy, 1690 cases, 484697 controls) | 16:30903305 ref T alt C | beta -0.0972604 per alt allele | sebeta 0.0358353 | P 0.00664569 | af_alt 0.659165 | af_alt_cases 0.637153 | af_alt_controls 0.659241
