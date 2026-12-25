🔴 **#25 Genes and medicines — production gives most carriers of the common clopidogrel gene version no result**

🚑 **What is wrong.** CYP2C19 `*2` is the common version that stops clopidogrel working properly. Production 0.1.2 cannot name it in the spelling almost everyone carries: the report tells those readers that the module does not list their combination, and shows no clopidogrel advice at all. It never states a wrong result; it withholds one. Found by just-dna-lite's survey against PharmCAT, [issue 52](https://github.com/dna-seq/just-dna-lite/issues/52), and measured here on their own caller against both tables.

🔧 **The fix is written and the way is clear.** The curator wrote the missing lines on 24 December; our own panel check had been refusing the whole module over two genes this release does not publish, so the lines could not reach the table. That check now warns there instead (landed `e25e05d63`). With the corrected table the caller names both common carriers and the rarer spelling.

📊 **Coverage:** one medicine and one gene, clopidogrel and CYP2C19, all 15 pairs of gene versions over three treatment settings.

📄 **Assess, you and Livia:** [both reports for 0.1.0, 20 Dec](https://longevity-genie.zulipchat.com/#narrow/channel/660041/near/653190766). A cohort report comes with the next version.

➡️ **Next:** the module seat builds and publishes 0.1.3 with the repair, reviewed first. After it, two more corrections from the same survey: the `*38` version, which the module does not carry, and SLCO1B1 `*45` written as its two forms, because statin response can otherwise state a more severe result than the file supports.
