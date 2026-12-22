🟡 **#7 Bones, joints and pain — being curated, no version yet**
📊 **Coverage:** fourteen conditions now carry rows, 765 in all, and the module is close to the twelve traits planned rather than partway into them.

| Condition | Rows |
|---|---|
| Migraine | 119 |
| Osteoarthritis of the hip | 108 |
| Osteoarthritis, any joint | 95 |
| Osteoarthritis of the knee | 88 |
| Chronic back pain | 85 |
| Dupuytren's disease | 84 |
| Carpal tunnel syndrome | 51 |
| Breaking a bone in the forearm | 50 |
| Pain in several places at once | 39 |
| Frailty | 14 |
| Muscle weakness | 13 |
| Breaking a bone, any | 12 |
| Trigger finger | 5 |
| Breaking a hip | 2 |

📝 We drafted the requirements on 2026-12-13, and you can [read them](https://github.com/dna-seq/just-dna-curation/blob/main/modules/bones_joints_pain/REQUIREMENTS.md). The defaults hold until you correct them.
🔬 **What the evidence looks like:** the scout read it trait by trait and found 14 papers. Migraine, carpal tunnel and Dupuytren gained bigger studies. Five traits rest on a single study each, and every report says so. Frailty is reported the way a reader can recognise it, as slower, weaker and more tired, rather than as a hospital score. Migraine's source covers 873,341 people of European ancestry; because that study never replicated itself, the curator read a second one in United States veterans whose people did not take part in the first. Seven spots hold up strongly there, and only three rows reach our top tier, because the veterans table prints a p-value without an allele. The other 116 rows say so plainly.
🔴 **What is holding the first version, and it is not the curation.** The build waits on a re-derivation of the variant table under the libraries released on 22 December, then a strict compile. Tonight a second block was found and cleared: the heritability check read the middle dot that the Lancet journals print as a decimal point as two separate numbers, so a correct figure failed and `curate export` refuses while any rule fails. The module seat found it, tested it against the old code and fixed it.
➡️ **Next:** the re-derivation, the strict compile, then both genomes, then your go.
