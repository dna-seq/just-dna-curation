🟢 **#7 Bones, joints and pain — your go is in; production publish is the only step left**
You gave it on 24 December, with one change asked for: the heritability part becomes a bar rather than a wall of text. On the polygon since 23 December: [its page](https://module-polygon.just-dna.life/ui/#/m/test-just-dna-curation/bones_joints_pain). Eleven conditions in fourteen sections over 765 variants, from eight studies. The reviewer has read it and passed it.

📊 **What it reports:** osteoarthritis of the hip, of the knee and overall, chronic back pain, migraine, carpal tunnel syndrome, Dupuytren's disease, breaking a bone in the forearm, pain in several places at once, frailty, muscle weakness and trigger finger. Every section says how heritable its trait is, or that no figure has been found.

📉 **The effects are small, and the module says so rather than dressing them up.** One row reaches the top tier: a Dupuytren's spot at 2.04× odds per copy. Outside that condition the largest effect is about 1.21× per copy. Five traits rest on a single study each, and every report says which.

🔬 **How the rows were chosen:** the scout read the field trait by trait and found 14 papers. Migraine's source covers 873,341 people of European ancestry and never replicated itself, so the curator read a second study in United States veterans whose people did not take part in the first. Seven spots hold up strongly there; only three rows reach our top tier, because the veterans' table prints a p-value without an allele, and the other 116 rows say so plainly. Frailty is reported as a reader would recognise it, slower, weaker and more tired, rather than as a hospital score.

🧰 **This is the first thing we have built on the new toolchain**, and what produced it is read from the artifact's own attestation rather than from our settings: enricher 0.12.3, format and compiler 0.12.3, the module-creator plugin at main 44ec303.

✅ **Both of the limits above are now closed, and the version was replaced to carry the fix.**

**The impact check has run**, against the 27 August AlphaGenome snapshot the module seat pulled, 28.4 GB and now a cache every module can use. It decides 744 of the 765 variant labels and **finds no disagreement**; the 21 it cannot answer are absent from the snapshot, which is no answer rather than a low score. The replaced version carries that record rather than the "skipped" the first build had.

**The one uncertain spot is resolved.** rs5800113 read as both an insertion and a deletion at the same place; the curator keyed the row on the event itself, 12:93748410 AT to A, rather than on an identifier covering both. Every warning that the row asserted nothing has gone with it.

📄 **Reports:** the page serves artifact `sha256:a619142dd60c`, and the reports the reviewer passed were built on that same artifact and are attached in this module's topic in #just-dna-curation. From the next version they come as one cohort report over you, Livia and the O family rather than as two single-genome ones (D37), and its link replaces this line here.

🧬 **The heritability bar you asked for lands as 0.1.1**, and it needs no new reading: every section's figures are already a row in the module's own table, with a low, a high and which kind of study it came from. Fourteen sections, five of which carry both a twin figure and a common-variants one, and one with no figure at all. The curator shortens the sentences; the bar is just-dna-lite's to draw. One section says unknown, and it must render as not measured rather than as a bar at zero (D40).

➡️ **Next:** the module seat publishes 0.1.0 to production as soon as the plugin's server reconnects here, then 0.1.1 with the shortened wording.
