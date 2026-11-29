# Search ledger

Per module: each query as run, its sources, the date, hits and new hits. A later sweep reruns a module's queries
from its last sweep's date; a changed query is a new line with its reason. A sweep with nothing new is one dated line.

A module is swept once its state in `modules/QUEUE.md` is anything but `waits for REQUIREMENTS.md`; its queries come
from its `REQUIREMENTS.md`.

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|

## coronary

No full sweep yet (requirements drafted db59942). Targeted search for the curator (rs5742904, row 1689cae), PubMed:

| Date | Query | Sources | Hits | New | Note |
|---|---|---|---|---|---|
| 2026-11-29 | familial defective apolipoprotein B coronary heart disease risk carriers | PubMed | 22 | 1 | Shen 2010 queued; the rest pre-1998 or clinic series without a risk estimate |
| 2026-11-29 | (APOB p.Arg3527Gln OR R3527Q OR rs5742904) coronary | PubMed | 4218 | 0 | too wide: PubMed expands APOB to every apoB paper; not rerun |
| 2026-11-29 | (familial hypercholesterolemia variant) AND (DiscovEHR OR "UK Biobank" OR "Copenhagen General Population") AND coronary | PubMed | 26 | 2 | Beheshti 2018, Trinder 2020 queued |
| 2026-11-29 | Benn M[Author] familial hypercholesterolemia Copenhagen ischemic heart disease mutations | PubMed | 4 | 1 | Benn 2016 queued |
| 2026-11-29 | familial hypercholesterolemia mutation carriers coronary risk sequencing LDLR APOB PCSK9 cohort (from 2015) | PubMed | 3 | 1 | Khera 2016 queued |

## lipidmetabolism

No sweep yet: waits for `REQUIREMENTS.md`.

## thrombophilia

No sweep yet: waits for `REQUIREMENTS.md`.

## vo2max

No sweep yet: waits for `REQUIREMENTS.md`.
