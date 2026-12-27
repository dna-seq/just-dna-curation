# The two reasoning scores on people who published their genome, read once on 2026-12-27

**We could not tell whether either score points the right way.** Among 175 European people of openSNP who stated
their schooling, neither reasoning score of `cognitive_intelligence` could be told from no relation at all. The
method itself was shown to see a score that works: the height score read on the same people, with the same filling
and the same code, points the right way. So the answer is about the number of people and the size of these scores,
and it is neither "the scores work" nor "the scores do not work".

What this does and does not say:

- **It is not "no effect".** The rules written before the read (`docs/SCORES_VALIDATION.md`) said that a relation
  under about 0.22 would not be told from zero four times in five with this many people, and scores of this kind
  explain a few percent. The intervals below hold zero and also hold relations of the size such a score has.
- **Both scores lean the right way on both targets, and none of the four readings is told from zero.** That is
  reported because the rules say all four are; it is not evidence.
- **Only two of the module's five scores were read.** These two are the ones the written rules name; the others
  were outside the rules before the read and stay outside it.
- **No figure of this enters the module's text** (D43), and the people are not read again with another rule. A
  second public set, if one is found, is a second read and never pooled with this one.
- The people who typed an IQ are few (71) and skewed high, so schooling decided the verdict, as written.

Everything below is the read's own output, `result.md` of the run, unchanged.

- **PGS001232: we could not tell** (schooling decides the verdict).
- **PGS001919: we could not tell** (schooling decides the verdict).

**The height check** (PGS002991, 744 people): points the right way, correlation +0.282, interval +0.215 to +0.346.

| Score | Target | People | Families | Correlation (above zero is the right way) | Interval | Reading |
|---|---|---|---|---|---|---|
| PGS001232 | schooling | 175 | 173 | +0.018 | -0.127 to +0.154 | we could not tell |
| PGS001919 | schooling | 175 | 173 | +0.023 | -0.128 to +0.168 | we could not tell |
| PGS001232 | iq | 71 | 68 | +0.126 | -0.128 to +0.366 | we could not tell |
| PGS001919 | iq | 71 | 68 | +0.189 | -0.061 to +0.420 | we could not tell |

| Score | Lines of its file | Share counted | What became of the others |
|---|---|---|---|
| PGS001232 | 10055 | 0.932 | 38 filled too uncertainly in some group of files; 5 its two alleles are not the data's; 188 not in the filled data; 454 on no chromosome from 1 to 22 |
| PGS001919 | 26145 | 0.999 | 17 filled too uncertainly in some group of files |
| PGS002991 | 7080 | 0.871 | 626 filled too uncertainly in some group of files; 121 its two alleles are not the data's; 164 not in the filled data |

Schooling classes read: {1.0: 15, 2.0: 26, 3.0: 67, 4.0: 46, 5.0: 21}.

| Step | People or answers |
|---|---|
| height: left out: not one height between 140 and 210 cm | 122 |
| height: read | 744 |
| in the colour model's design | 1684 |
| iq: left out: not one number between 70 and 200 | 12 |
| iq: one number | 71 |
| not read: group AFR | 32 |
| not read: group AMR | 57 |
| not read: group EAS | 31 |
| not read: group SAS | 30 |
| schooling: Academic degree: classed | 125 |
| schooling: Academic degree: left out: not in the table | 24 |
| schooling: Highest Education: classed | 68 |
| schooling: Highest Education: left out: not in the table | 1 |
| schooling: left out: under 25 | 1 |
| European, with filled data and components | 1534 |
