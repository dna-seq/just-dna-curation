🟡 **#7 Bones, joints and pain — 0.1.0 on the polygon, reports to come**
Published 23 December: [its page](https://module-polygon.just-dna.life/ui/#/m/test-just-dna-curation/bones_joints_pain). Eleven conditions in fourteen sections over 765 variants, from eight studies. just-dna-lite runs it on both genomes next, then the model-reviewer reads the pair, then your go.

📊 **What it reports:** osteoarthritis of the hip, of the knee and overall, chronic back pain, migraine, carpal tunnel syndrome, Dupuytren's disease, breaking a bone in the forearm, pain in several places at once, frailty, muscle weakness and trigger finger. Every section says how heritable its trait is, or that no figure has been found.

📉 **The effects are small, and the module says so rather than dressing them up.** One row reaches the top tier: a Dupuytren's spot at 2.04× odds per copy. Outside that condition the largest effect is about 1.21× per copy. Five traits rest on a single study each, and every report says which.

🔬 **How the rows were chosen:** the scout read the field trait by trait and found 14 papers. Migraine's source covers 873,341 people of European ancestry and never replicated itself, so the curator read a second study in United States veterans whose people did not take part in the first. Seven spots hold up strongly there; only three rows reach our top tier, because the veterans' table prints a p-value without an allele, and the other 116 rows say so plainly. Frailty is reported as a reader would recognise it, slower, weaker and more tired, rather than as a hospital score.

🧰 **This is the first thing we have built on the new toolchain**, and what produced it is read from the artifact's own attestation rather than from our settings: enricher 0.12.3, format and compiler 0.12.3, the module-creator plugin at main 44ec303.

✅ **Both of the limits above are now closed, and the version was replaced to carry the fix.**

**The impact check has run**, against the 27 August AlphaGenome snapshot the module seat pulled, 28.4 GB and now a cache every module can use. It decides 744 of the 765 variant labels and **finds no disagreement**; the 21 it cannot answer are absent from the snapshot, which is no answer rather than a low score. The replaced version carries that record rather than the "skipped" the first build had.

**The one uncertain spot is resolved.** rs5800113 read as both an insertion and a deletion at the same place; the curator keyed the row on the event itself, 12:93748410 AT to A, rather than on an identifier covering both. Every warning that the row asserted nothing has gone with it.

So the page now serves a different artifact, digest sha256:a619142dd60c, and the reports built an hour ago describe rows we no longer ship. just-dna-lite is running both genomes again.

➡️ **Next:** both genomes, the reviewer's read, then your go. 📄 Reports: none yet.
