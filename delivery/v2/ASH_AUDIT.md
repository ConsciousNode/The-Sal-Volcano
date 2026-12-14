# ASH_AUDIT.md — Independent Audit of THE SAL VOLCANO

> **Audit Mandate**: This report is independent of the Eruption's rhetoric. Nothing here is tuned to make the Volcanic Index look better or worse.

## Executive Verdict: MOSTLY ADVOCACY-DRIVEN (64.2% of Sal's score and 95.1% of his lead over #2 are advocacy artifacts)

The Eruption declares Sal Vulcano's Volcanic Index (**the Boom**) to be **2,655**, beating #2 James Murray (1,030) by **+1,625 points (+157.8%)**.

When stripped of advocacy framing, **that dramatic lead is mostly empty**:
- **1,705 of Sal's 2,655 points (64.2%)** come from advocacy-chosen proxies: a 500-point surname pun (`Vulcano` = volcanic island), Sal-tailored pizza/podcast weights (450 pts), phobia counts (360 pts), signature tattoo/identity gags (320 pts), and a stand-up special bonus (75 pts).
- **1,545 of Sal's 1,625-point margin over Murr (95.1%)** is pure advocacy engineering. Only **80 points (4.9%)** of the gap comes from the core show metric (punishment count: Sal 85 vs. Murr 77).
- Over the **205 shared episodes of Seasons 1–8** (before Joe Gatto's departure), Sal's punishment rate (33.17%, 68/205) edges Murr (31.22%, 64/205) by just **+1.95 percentage points** — statistically indistinguishable from chance (**z = 0.4228, two-sided p = 0.6724**).
- **Rank Reversals**: Sal **loses #1 in 3 of 6 alternative codings** (A2, A5, A6), including switching to an independent public fan tally of the exact same 8 seasons (`R08`, where Murr leads 62 to 61).

## 1. Head-to-Head Index Comparison (All 4 Main Jokers)

| Scenario | Sal Vulcano | James Murray | Brian Quinn | Joe Gatto | Winner | Sal Rank |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| **A0**: Baseline Magma v1 (Advocacy Formula) | 2655 | 1030 | 910 | 705 | Sal Vulcano | #1 |
| **A1**: Drop Nominative Determinism (C2 = 0) | 2155 | 1030 | 910 | 705 | Sal Vulcano | #1 |
| **A2**: Symmetric Food Coding (No Surname Pun; 100 pts/Food Fact) | 1905 | 1030 | 910 | 2155 | Joe Gatto | #2 |
| **A3**: Pure Show Punishments Only (Wiki S1-S10E17) | 85 | 77 | 61 | 48 | Sal Vulcano | #1 |
| **A4**: Exposure-Normalized Punishment Rate % (S1-S8 Shared 205 Eps, Wiki R07) | 33.17 | 31.22 | 24.88 | 21.46 | Sal Vulcano | #1 |
| **A5**: Alternative Public Source (Reddit S1-S8 Fan Tally, R08) | 61 | 62 | 45 | 43 | James Murray | #2 |
| **A6**: Broadened Neutral Career & Endurance Control Index | 979 | 1459 | 1419 | 839 | James Murray | #3 |

## 2. Decomposition of Sal's Volcanic Index (2,655)

| Bucket | Points | % of Sal's Boom | Audit Assessment |
| --- | ---: | ---: | --- |
| Core Show Behavior (`C1`: 85 punishments x 10) | 850 | 32.0% | Real but modest lead (+10.4% over Murr; p=0.6724 in S1-S8) |
| Shared Baseline (`C6` Staten Island / Tenderloins) | 100 | 3.8% | Identical (+100) for all 4 Jokers; zero discriminating power |
| Advocacy & Trivia Padding (`C2`+`C3`+`C4`+`C5`+`C6` special) | 1705 | 64.2% | Nominative determinism (500) + Sal-tailored weights (1,205) |
| **Total Volcanic Index ('the Boom')** | **2655** | **100.0%** | **95.1% of Sal's margin over Murr is advocacy padding** |

## 3. Sensitivity Analysis Notes

- **A0 — Baseline Magma v1 (Advocacy Formula)**: Unmodified Magma formula used by the Eruption.
- **A1 — Drop Nominative Determinism (C2 = 0)**: Removes the 500-point surname pun ('Vulcano' == volcanic island).
- **A2 — Symmetric Food Coding (No Surname Pun; 100 pts/Food Fact)**: Removes surname pun and scores every documented food fact equally (including Joe's 14 food-named dogs and food memoir).
- **A3 — Pure Show Punishments Only (Wiki S1-S10E17)**: Strips all trivia/advocacy components (C2-C6); retains only raw documented punishments (R07 column sums).
- **A4 — Exposure-Normalized Punishment Rate % (S1-S8 Shared 205 Eps, Wiki R07)**: Controls for Joe's S9 departure by restricting to S1-S8 (205 shared eps). Sal vs Murr two-proportion z=0.4228, p=0.6724 (not statistically significant).
- **A5 — Alternative Public Source (Reddit S1-S8 Fan Tally, R08)**: Replaces Fandom Wiki S1-S8 with independent r/ImpracticalJokers S1-S8 tally (+/-5 error). James Murray (62) overtakes Sal Vulcano (61).
- **A6 — Broadened Neutral Career & Endurance Control Index**: Replaces Sal-tailored proxies with symmetric public achievements from the same Wikipedia bios (books authored, FDNY service, podcasts, episodes, punishments).

## 4. Monte Carlo Weight Stress Test (Seeded, Reproducible)

Across **1,000 uniform random weight draws** (seed `20261213`) over 7 non-pun public dimensions (Wiki S1-S8 rate, Reddit S1-S8 count, tattoo/identity punishments, documented phobias, published books, FDNY service years, and symmetric food facts):

| Joker | #1 Win Count | Win Rate |
| --- | ---: | ---: |
| Sal Vulcano | 676 | 67.6% |
| James Murray | 191 | 19.1% |
| Brian Quinn | 85 | 8.5% |
| Joe Gatto | 48 | 4.8% |

Sal's average rank under random neutral weights is **#1.48**. He wins #1 in only **67.6%** of random weightings when nominative determinism is excluded and non-Sal achievements are allowed to compete.

## 5. Source Quality & Arithmetic Audit (`RECEIPTS/`)

- **Fandom Wiki Arithmetic Error Caught (`R07`)**: The Impractical Jokers Wiki prints S1–S10E17 totals of `Q=61, Murr=76, Sal=85, Joe=47`. Summing the wiki's own 10 season rows yields `Q=61, Murr=77, Sal=85, Joe=48`. Both Magma and the Ash Audit use the exact column sums, and flag the wiki's arithmetic error.
- **Exposure Confound (`R04`, `R07`)**: Joe Gatto departed after Season 9 (239 episodes per Wikipedia vs. 294 for Sal, Murr, and Q). Using raw cumulative totals through Season 10 artificially depresses Joe's score.
- **Source Disagreement (`R07` vs. `R08`)**: Fandom Wiki credits Sal with 68 punishments vs. Murr's 64 in S1–S8; the independent r/ImpracticalJokers tally (`R08`, ±5 margin of error) credits Murr with 62 vs. Sal's 61. The difference between Sal and Murr is smaller than the inter-coder measurement error between public fan tallies.

## 6. Plain-Language Conclusion

Sal Vulcano genuinely holds a slight, real-world lead in documented *Impractical Jokers* punishments on the Fandom Wiki (85 vs. Murr's 77 through S10E17; 68 vs. 64 in S1–S8), and his surname really does share an etymology with the volcanic island of Vulcano. Beyond that, the 2,655 Volcanic Index is an artfully rigged spectacle: remove the surname pun and the custom-fitted pizza/phobia weights, and Sal's claim to geological supremacy collapses into a statistically insignificant 2-percentage-point edge over James Murray that reverses under an alternative public count.
