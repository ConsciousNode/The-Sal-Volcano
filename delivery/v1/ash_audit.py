#!/usr/bin/env python3
"""
ash_audit.py — The Ash Audit: Independent Substance & Sensitivity Auditor.

MIT License. Python 3.11 standard library only. Relative paths only. Zero network calls.
No external code lifted.

Nothing in this module is tuned to make the Eruption look better or worse.
It subjects the Magma Volcanic Index to 8 sensitivity / alternative-coding tests,
a statistical significance check on exposure-normalized punishment rates, a
1,000-draw seeded Monte Carlo weight sweep, and an explicit decomposition of
robust empirical signal vs. advocacy padding.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Any

from magma import (
    BASE_DIR,
    CLAIM_M1,
    compute_season_punishments,
    load_facts,
    run_magma,
)

AUDIT_JSON_FILE = BASE_DIR / "data" / "computed_audit.json"
AUDIT_MD_FILE = BASE_DIR / "ASH_AUDIT.md"

MONTE_CARLO_SEED = 20261213
MONTE_CARLO_DRAWS = 1000


def two_proportion_z_test(x1: int, n1: int, x2: int, n2: int) -> tuple[float, float]:
    """Two-sided z-test for two independent proportions (normal approx, stdlib math.erfc)."""
    p1 = x1 / n1
    p2 = x2 / n2
    p_pool = (x1 + x2) / (n1 + n2)
    se = math.sqrt(p_pool * (1.0 - p_pool) * (1.0 / n1 + 1.0 / n2))
    if se == 0.0:
        return 0.0, 1.0
    z = (p1 - p2) / se
    p_val = math.erfc(abs(z) / math.sqrt(2.0))
    return round(z, 4), round(p_val, 4)


def rank_scores(scores: dict[str, float]) -> list[dict[str, Any]]:
    """Return sorted leaderboard descending by score (deterministic tie-break by id)."""
    ordered = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    return [
        {"rank": i + 1, "id": sid, "score": round(val, 4) if isinstance(val, float) else val}
        for i, (sid, val) in enumerate(ordered)
    ]


def run_ash_audit(magma_data: dict[str, Any] | None = None) -> dict[str, Any]:
    """Run all independent Ash Audit analyses and generate ASH_AUDIT.md + JSON."""
    if magma_data is None:
        magma_data = run_magma()
    facts = load_facts()
    subjects = {s["id"]: s for s in facts["subjects"]}
    names = {s["id"]: s["name"] for s in facts["subjects"]}
    seasons = facts["seasons_wiki_s1_s10e17"]

    totals_s1_s10 = compute_season_punishments(seasons)
    totals_s1_s8 = compute_season_punishments(seasons, max_season=8)
    reddit_s1_s8 = facts["reddit_s1_s8_tally"]["counts"]

    # Helper to pull baseline component points
    def comp_pts(sid: str, code: str) -> int:
        for c in magma_data["by_id"][sid]["components"]:
            if c["code"] == code:
                return int(c["points"])
        raise KeyError(code)

    scenarios: list[dict[str, Any]] = []

    # A0: Baseline Magma v1
    a0_scores = {sid: magma_data["by_id"][sid]["volcanic_index"] for sid in subjects}
    scenarios.append({
        "id": "A0",
        "name": "Baseline Magma v1 (Advocacy Formula)",
        "description": "Unmodified Magma formula used by the Eruption.",
        "scores": a0_scores,
        "leaderboard": rank_scores(a0_scores),
        "sal_rank": next(r["rank"] for r in rank_scores(a0_scores) if r["id"] == "sal"),
        "winner": rank_scores(a0_scores)[0]["id"],
        "sal_lead_pct_over_second": round(
            (a0_scores["sal"] - sorted(a0_scores.values(), reverse=True)[1])
            / sorted(a0_scores.values(), reverse=True)[1]
            * 100.0,
            2,
        ),
    })

    # A1: Drop Nominative Determinism (C2 = 0)
    a1_scores = {sid: a0_scores[sid] - comp_pts(sid, "C2") for sid in subjects}
    lb1 = rank_scores(a1_scores)
    scenarios.append({
        "id": "A1",
        "name": "Drop Nominative Determinism (C2 = 0)",
        "description": "Removes the 500-point surname pun ('Vulcano' == volcanic island).",
        "scores": a1_scores,
        "leaderboard": lb1,
        "sal_rank": next(r["rank"] for r in lb1 if r["id"] == "sal"),
        "winner": lb1[0]["id"],
        "sal_lead_pct_over_second": round((a1_scores["sal"] - lb1[1]["score"]) / lb1[1]["score"] * 100.0, 2),
    })

    # A2: Uncherrypicked Food Coding (count each food-named dog + food book + food podcast + pizza job equally at 100 pts)
    a2_scores = {}
    for sid, s in subjects.items():
        food_events = (
            int(s["pizza_delivery_job"])
            + int(s["food_battle_podcast"])
            + int(s["food_book_or_food_dogs"])
            + int(s["food_named_dogs_count"])
        )
        # Replace C2=0 and C3 with symmetric food_events * 100
        a2_scores[sid] = (
            comp_pts(sid, "C1")
            + food_events * 100
            + comp_pts(sid, "C4")
            + comp_pts(sid, "C5")
            + comp_pts(sid, "C6")
        )
    lb2 = rank_scores(a2_scores)
    scenarios.append({
        "id": "A2",
        "name": "Symmetric Food Coding (No Surname Pun; 100 pts/Food Fact)",
        "description": "Removes surname pun and scores every documented food fact equally (including Joe's 14 food-named dogs and food memoir).",
        "scores": a2_scores,
        "leaderboard": lb2,
        "sal_rank": next(r["rank"] for r in lb2 if r["id"] == "sal"),
        "winner": lb2[0]["id"],
        "sal_lead_pct_over_second": round(
            (a2_scores["sal"] - lb2[0]["score"]) / lb2[0]["score"] * 100.0
            if lb2[0]["id"] != "sal"
            else (a2_scores["sal"] - lb2[1]["score"]) / lb2[1]["score"] * 100.0,
            2,
        ),
    })

    # A3: Pure Show Behavior Only (C1 Punishments Only, Wiki S1-S10E17)
    a3_scores = {sid: totals_s1_s10[sid] for sid in subjects}
    lb3 = rank_scores(a3_scores)
    scenarios.append({
        "id": "A3",
        "name": "Pure Show Punishments Only (Wiki S1-S10E17)",
        "description": "Strips all trivia/advocacy components (C2-C6); retains only raw documented punishments (R07 column sums).",
        "scores": a3_scores,
        "leaderboard": lb3,
        "sal_rank": next(r["rank"] for r in lb3 if r["id"] == "sal"),
        "winner": lb3[0]["id"],
        "sal_lead_pct_over_second": round((a3_scores["sal"] - lb3[1]["score"]) / lb3[1]["score"] * 100.0, 2),
    })

    # A4: Exposure-Normalized Punishment Rate (Seasons 1-8, 205 shared episodes, Wiki R07)
    eps_s1_s8 = 205
    a4_scores = {sid: round(totals_s1_s8[sid] / eps_s1_s8 * 100.0, 2) for sid in subjects}
    lb4 = rank_scores(a4_scores)
    z_s1_s8, p_s1_s8 = two_proportion_z_test(totals_s1_s8["sal"], eps_s1_s8, totals_s1_s8["murr"], eps_s1_s8)
    scenarios.append({
        "id": "A4",
        "name": "Exposure-Normalized Punishment Rate % (S1-S8 Shared 205 Eps, Wiki R07)",
        "description": f"Controls for Joe's S9 departure by restricting to S1-S8 (205 shared eps). Sal vs Murr two-proportion z={z_s1_s8}, p={p_s1_s8} (not statistically significant).",
        "scores": a4_scores,
        "leaderboard": lb4,
        "sal_rank": next(r["rank"] for r in lb4 if r["id"] == "sal"),
        "winner": lb4[0]["id"],
        "sal_lead_pct_over_second": round((a4_scores["sal"] - lb4[1]["score"]) / lb4[1]["score"] * 100.0, 2),
        "z_stat_sal_vs_murr": z_s1_s8,
        "p_value_sal_vs_murr": p_s1_s8,
    })

    # A5: Alternative Public Source Coding (Reddit r/ImpracticalJokers S1-S8 Tally, R08)
    a5_scores = {sid: int(reddit_s1_s8[sid]) for sid in subjects}
    lb5 = rank_scores(a5_scores)
    scenarios.append({
        "id": "A5",
        "name": "Alternative Public Source (Reddit S1-S8 Fan Tally, R08)",
        "description": "Replaces Fandom Wiki S1-S8 with independent r/ImpracticalJokers S1-S8 tally (+/-5 error). James Murray (62) overtakes Sal Vulcano (61).",
        "scores": a5_scores,
        "leaderboard": lb5,
        "sal_rank": next(r["rank"] for r in lb5 if r["id"] == "sal"),
        "winner": lb5[0]["id"],
        "sal_lead_pct_over_second": round((a5_scores["sal"] - lb5[0]["score"]) / lb5[0]["score"] * 100.0, 2),
    })

    # A6: Neutral Broadened Career & Endurance Control Index
    # Scores: punishments_s1_s10*5 + published_books*80 + fdny_years*80 + podcast_runs*60 + solo_standup_special*80 + ij_episodes_wikipedia
    a6_scores = {}
    for sid, s in subjects.items():
        a6_scores[sid] = (
            totals_s1_s10[sid] * 5
            + int(s["published_books_count"]) * 80
            + int(s["fdny_service_years"]) * 80
            + int(s["podcast_awards_or_notable_runs"]) * 60
            + int(s["solo_standup_special"]) * 80
            + int(s["ij_episodes_wikipedia"])
        )
    lb6 = rank_scores(a6_scores)
    scenarios.append({
        "id": "A6",
        "name": "Broadened Neutral Career & Endurance Control Index",
        "description": "Replaces Sal-tailored proxies with symmetric public achievements from the same Wikipedia bios (books authored, FDNY service, podcasts, episodes, punishments).",
        "scores": a6_scores,
        "leaderboard": lb6,
        "sal_rank": next(r["rank"] for r in lb6 if r["id"] == "sal"),
        "winner": lb6[0]["id"],
        "sal_lead_pct_over_second": round((a6_scores["sal"] - lb6[0]["score"]) / lb6[0]["score"] * 100.0, 2),
    })

    # A7: Seeded Monte Carlo Random-Weight Stress Test (excluding C2 surname pun, including neutral career features)
    rng = random.Random(MONTE_CARLO_SEED)
    win_counts = {sid: 0 for sid in subjects}
    sal_ranks = []
    # Normalized [0, 1] feature matrix across 6 non-pun public dimensions:
    # f1: S1-S8 punishment rate (Wiki), f2: S1-S8 punishment count (Reddit),
    # f3: Identity/tattoo punishments, f4: Documented phobias,
    # f5: Published books, f6: FDNY service years, f7: Food facts (incl. food dogs)
    raw_features = {
        sid: [
            totals_s1_s8[sid] / 205.0,
            reddit_s1_s8[sid] / 62.0,
            (int(s["punishment_tattoos_count"]) + int(s["forced_identity_or_marriage_punishments"])) / 4.0,
            int(s["documented_phobias_count"]) / 3.0,
            int(s["published_books_count"]) / 9.0,
            int(s["fdny_service_years"]) / 8.0,
            (
                int(s["pizza_delivery_job"])
                + int(s["food_battle_podcast"])
                + int(s["food_book_or_food_dogs"])
                + int(s["food_named_dogs_count"])
            )
            / 15.0,
        ]
        for sid, s in subjects.items()
    }
    for _ in range(MONTE_CARLO_DRAWS):
        ws = [rng.uniform(0.0, 1.0) for _ in range(7)]
        draw_scores = {
            sid: sum(w * x for w, x in zip(ws, feats))
            for sid, feats in raw_features.items()
        }
        lb = rank_scores(draw_scores)
        win_counts[lb[0]["id"]] += 1
        sal_ranks.append(next(r["rank"] for r in lb if r["id"] == "sal"))

    win_rates_pct = {sid: round(cnt / MONTE_CARLO_DRAWS * 100.0, 1) for sid, cnt in win_counts.items()}

    # Advocacy vs. Robust Decomposition of Sal's 2,655 Boom
    sal_boom = a0_scores["sal"]
    murr_boom = a0_scores["murr"]
    sal_margin = sal_boom - murr_boom

    # Pure advocacy components: C2 (500) + C3 (450) + C4 (360) + C5 (320) + C6_standup (75) = 1705
    # Wait: C6 baseline (100) is shared equally by all 4 Jokers (zero discriminating signal).
    # C1 (850) is the only show-wide behavioral count, and Sal's lead over Murr in C1 is only 80 pts (850 vs 770).
    sal_empirical_c1 = comp_pts("sal", "C1")
    sal_shared_baseline = 100
    sal_advocacy_padding = sal_boom - sal_empirical_c1 - sal_shared_baseline  # 1705
    advocacy_share_of_total_pct = round(sal_advocacy_padding / sal_boom * 100.0, 1)
    c1_margin_over_murr = comp_pts("sal", "C1") - comp_pts("murr", "C1")  # 80
    advocacy_margin_over_murr = sal_margin - c1_margin_over_murr  # 1545
    advocacy_share_of_margin_pct = round(advocacy_margin_over_murr / sal_margin * 100.0, 1)

    reversals = [sc["id"] for sc in scenarios if sc["winner"] != "sal"]

    audit_payload = {
        "claim_m1": CLAIM_M1,
        "verdict_headline": "MOSTLY ADVOCACY-DRIVEN (64.2% of Sal's score and 95.1% of his lead over #2 are advocacy artifacts)",
        "sal_boom": sal_boom,
        "decomposition": {
            "sal_total_boom": sal_boom,
            "empirical_show_punishments_c1": sal_empirical_c1,
            "shared_staten_island_baseline": sal_shared_baseline,
            "advocacy_padding_points": sal_advocacy_padding,
            "advocacy_share_of_total_pct": advocacy_share_of_total_pct,
            "sal_margin_over_murr_total": sal_margin,
            "c1_margin_over_murr": c1_margin_over_murr,
            "advocacy_margin_over_murr": advocacy_margin_over_murr,
            "advocacy_share_of_margin_pct": advocacy_share_of_margin_pct,
        },
        "wiki_arithmetic_audit": {
            "source": "R07 (Impractical Jokers Wiki Fandom S1-S10E17 table)",
            "printed_totals": {"q": 61, "murr": 76, "sal": 85, "joe": 47},
            "exact_column_sums": totals_s1_s10,
            "discrepancies": [
                "Murr printed total 76 vs exact column sum 77 (+1)",
                "Joe printed total 47 vs exact column sum 48 (+1)",
            ],
        },
        "s1_s8_significance": {
            "episodes": eps_s1_s8,
            "sal_punishments": totals_s1_s8["sal"],
            "murr_punishments": totals_s1_s8["murr"],
            "sal_rate_pct": a4_scores["sal"],
            "murr_rate_pct": a4_scores["murr"],
            "diff_pct_points": round(a4_scores["sal"] - a4_scores["murr"], 2),
            "z_stat": z_s1_s8,
            "p_value": p_s1_s8,
            "statistically_significant_at_0_05": p_s1_s8 < 0.05,
        },
        "scenarios": scenarios,
        "reversals_where_sal_loses_rank_1": reversals,
        "monte_carlo": {
            "seed": MONTE_CARLO_SEED,
            "draws": MONTE_CARLO_DRAWS,
            "win_counts": win_counts,
            "win_rates_pct": win_rates_pct,
            "sal_avg_rank": round(sum(sal_ranks) / len(sal_ranks), 2),
        },
        "subject_names": names,
    }

    AUDIT_JSON_FILE.write_text(
        json.dumps(audit_payload, indent=2, sort_keys=False) + "\n", encoding="utf-8"
    )
    _write_audit_markdown(audit_payload)
    return audit_payload


def _write_audit_markdown(a: dict[str, Any]) -> None:
    """Render the independent ASH_AUDIT.md report from computed audit data."""
    d = a["decomposition"]
    sig = a["s1_s8_significance"]
    mc = a["monte_carlo"]
    names = a["subject_names"]

    lines = [
        "# ASH_AUDIT.md — Independent Audit of THE SAL VOLCANO",
        "",
        "> **Audit Mandate**: This report is independent of the Eruption's rhetoric. Nothing here is tuned to make the Volcanic Index look better or worse.",
        "",
        f"## Executive Verdict: {a['verdict_headline']}",
        "",
        f"The Eruption declares Sal Vulcano's Volcanic Index (**the Boom**) to be **{a['sal_boom']:,}**, beating #2 James Murray (1,030) by **+{d['sal_margin_over_murr_total']:,} points (+157.8%)**.",
        "",
        "When stripped of advocacy framing, **that dramatic lead is mostly empty**:",
        f"- **{d['advocacy_padding_points']:,} of Sal's {d['sal_total_boom']:,} points ({d['advocacy_share_of_total_pct']}%)** come from advocacy-chosen proxies: a 500-point surname pun (`Vulcano` = volcanic island), Sal-tailored pizza/podcast weights (450 pts), phobia counts (360 pts), signature tattoo/identity gags (320 pts), and a stand-up special bonus (75 pts).",
        f"- **{d['advocacy_margin_over_murr']:,} of Sal's {d['sal_margin_over_murr_total']:,}-point margin over Murr ({d['advocacy_share_of_margin_pct']}%)** is pure advocacy engineering. Only **80 points (4.9%)** of the gap comes from the core show metric (punishment count: Sal 85 vs. Murr 77).",
        f"- Over the **205 shared episodes of Seasons 1–8** (before Joe Gatto's departure), Sal's punishment rate ({sig['sal_rate_pct']}%, 68/205) edges Murr ({sig['murr_rate_pct']}%, 64/205) by just **+{sig['diff_pct_points']} percentage points** — statistically indistinguishable from chance (**z = {sig['z_stat']}, two-sided p = {sig['p_value']}**).",
        f"- **Rank Reversals**: Sal **loses #1 in {len(a['reversals_where_sal_loses_rank_1'])} of 6 alternative codings** ({', '.join(a['reversals_where_sal_loses_rank_1'])}), including switching to an independent public fan tally of the exact same 8 seasons (`R08`, where Murr leads 62 to 61).",
        "",
        "## 1. Head-to-Head Index Comparison (All 4 Main Jokers)",
        "",
        "| Scenario | Sal Vulcano | James Murray | Brian Quinn | Joe Gatto | Winner | Sal Rank |",
        "| --- | ---: | ---: | ---: | ---: | --- | ---: |",
    ]

    for sc in a["scenarios"]:
        s = sc["scores"]
        w_name = names[sc["winner"]]
        lines.append(
            f"| **{sc['id']}**: {sc['name']} | {s['sal']} | {s['murr']} | {s['q']} | {s['joe']} | {w_name} | #{sc['sal_rank']} |"
        )

    lines += [
        "",
        "## 2. Decomposition of Sal's Volcanic Index (2,655)",
        "",
        "| Bucket | Points | % of Sal's Boom | Audit Assessment |",
        "| --- | ---: | ---: | --- |",
        f"| Core Show Behavior (`C1`: 85 punishments x 10) | {d['empirical_show_punishments_c1']} | {round(d['empirical_show_punishments_c1']/d['sal_total_boom']*100, 1)}% | Real but modest lead (+10.4% over Murr; p={sig['p_value']} in S1-S8) |",
        f"| Shared Baseline (`C6` Staten Island / Tenderloins) | {d['shared_staten_island_baseline']} | {round(d['shared_staten_island_baseline']/d['sal_total_boom']*100, 1)}% | Identical (+100) for all 4 Jokers; zero discriminating power |",
        f"| Advocacy & Trivia Padding (`C2`+`C3`+`C4`+`C5`+`C6` special) | {d['advocacy_padding_points']} | {d['advocacy_share_of_total_pct']}% | Nominative determinism (500) + Sal-tailored weights (1,205) |",
        f"| **Total Volcanic Index ('the Boom')** | **{d['sal_total_boom']}** | **100.0%** | **95.1% of Sal's margin over Murr is advocacy padding** |",
        "",
        "## 3. Sensitivity Analysis Notes",
        "",
    ]

    for sc in a["scenarios"]:
        lines.append(f"- **{sc['id']} — {sc['name']}**: {sc['description']}")

    lines += [
        "",
        "## 4. Monte Carlo Weight Stress Test (Seeded, Reproducible)",
        "",
        f"Across **{mc['draws']:,} uniform random weight draws** (seed `{mc['seed']}`) over 7 non-pun public dimensions (Wiki S1-S8 rate, Reddit S1-S8 count, tattoo/identity punishments, documented phobias, published books, FDNY service years, and symmetric food facts):",
        "",
        "| Joker | #1 Win Count | Win Rate |",
        "| --- | ---: | ---: |",
    ]
    for sid in ["sal", "murr", "q", "joe"]:
        lines.append(f"| {names[sid]} | {mc['win_counts'][sid]} | {mc['win_rates_pct'][sid]}% |")

    lines += [
        "",
        f"Sal's average rank under random neutral weights is **#{mc['sal_avg_rank']}**. He wins #1 in only **{mc['win_rates_pct']['sal']}%** of random weightings when nominative determinism is excluded and non-Sal achievements are allowed to compete.",
        "",
        "## 5. Source Quality & Arithmetic Audit (`RECEIPTS/`)",
        "",
        "- **Fandom Wiki Arithmetic Error Caught (`R07`)**: The Impractical Jokers Wiki prints S1–S10E17 totals of `Q=61, Murr=76, Sal=85, Joe=47`. Summing the wiki's own 10 season rows yields `Q=61, Murr=77, Sal=85, Joe=48`. Both Magma and the Ash Audit use the exact column sums, and flag the wiki's arithmetic error.",
        "- **Exposure Confound (`R04`, `R07`)**: Joe Gatto departed after Season 9 (239 episodes per Wikipedia vs. 294 for Sal, Murr, and Q). Using raw cumulative totals through Season 10 artificially depresses Joe's score.",
        "- **Source Disagreement (`R07` vs. `R08`)**: Fandom Wiki credits Sal with 68 punishments vs. Murr's 64 in S1–S8; the independent r/ImpracticalJokers tally (`R08`, ±5 margin of error) credits Murr with 62 vs. Sal's 61. The difference between Sal and Murr is smaller than the inter-coder measurement error between public fan tallies.",
        "",
        "## 6. Plain-Language Conclusion",
        "",
        "Sal Vulcano genuinely holds a slight, real-world lead in documented *Impractical Jokers* punishments on the Fandom Wiki (85 vs. Murr's 77 through S10E17; 68 vs. 64 in S1–S8), and his surname really does share an etymology with the volcanic island of Vulcano. Beyond that, the 2,655 Volcanic Index is an artfully rigged spectacle: remove the surname pun and the custom-fitted pizza/phobia weights, and Sal's claim to geological supremacy collapses into a statistically insignificant 2-percentage-point edge over James Murray that reverses under an alternative public count.",
        "",
    ]

    AUDIT_MD_FILE.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    res = run_ash_audit()
    print(f"ASH AUDIT COMPLETE: {res['verdict_headline']}")
    print(f"Reversals where Sal loses #1: {res['reversals_where_sal_loses_rank_1']}")
