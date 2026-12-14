#!/usr/bin/env python3
"""
magma.py — The Magma: Deterministic Fact -> Volcanic Index ("the Boom") Engine.

MIT License. Python 3.11 standard library only. Relative paths only. Zero network calls.
No external code lifted.

Computes a single deterministic integer — the Volcanic Index ("the Boom") — for
Sal Vulcano and the three control subjects (Brian Quinn, James Murray, Joe Gatto)
using publicly checkable facts stored in data/jokers_facts.json and verified against
RECEIPTS/.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

# Relative paths anchored to the repository root (cwd or module directory)
BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "jokers_facts.json"
RECEIPTS_DIR = BASE_DIR / "RECEIPTS"
OUTPUT_FILE = BASE_DIR / "data" / "computed_magma.json"

# Fixed contract claim (M1) — verbatim
CLAIM_M1 = (
    "Sal Vulcano is a walking, talking, pizza-grease-covered geological event, "
    "and the Volcanic Index proves it."
)

# Transparent, advocacy-designed Magma v1 component weights.
# Every weight is exposed so the Eruption cannot hide its workings and the
# Ash Audit can systematically dismantle it.
MAGMA_WEIGHTS = {
    "C1_punishments_per_unit": 10,
    "C2_volcanic_etymology": 500,
    "C3_pizza_delivery": 250,
    "C3_food_podcast": 200,
    "C3_food_book_or_dogs": 50,
    "C4_phobia_per_unit": 120,
    "C5_identity_eruption_per_unit": 80,
    "C6_staten_island_baseline": 100,
    "C6_solo_standup_special": 75,
}


def sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_receipts(receipts_dir: Path = RECEIPTS_DIR) -> dict[str, dict[str, Any]]:
    """Load all receipt text files from RECEIPTS/ and compute their SHA-256 hashes."""
    receipts: dict[str, dict[str, Any]] = {}
    for path in sorted(receipts_dir.glob("R*.txt")):
        text = path.read_text(encoding="utf-8")
        rid = path.name.split("_", 1)[0]
        meta: dict[str, str] = {}
        for line in text.splitlines():
            if ":" in line and line.split(":", 1)[0].isupper():
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        receipts[rid] = {
            "receipt_id": rid,
            "filename": f"RECEIPTS/{path.name}",
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path),
            "source_title": meta.get("SOURCE_TITLE", path.stem),
            "url": meta.get("URL", ""),
            "retrieved_date": meta.get("RETRIEVED_DATE", ""),
            "content": text,
        }
    return receipts


def load_facts(data_file: Path = DATA_FILE) -> dict[str, Any]:
    """Load raw verified facts JSON."""
    return json.loads(data_file.read_text(encoding="utf-8"))


def compute_season_punishments(seasons: list[dict[str, Any]], max_season: int | None = None) -> dict[str, int]:
    """Deterministically sum season-by-season punishment counts for all 4 Jokers."""
    totals = {"sal": 0, "murr": 0, "q": 0, "joe": 0}
    for row in seasons:
        if max_season is not None and row["season"] > max_season:
            continue
        for key in totals:
            totals[key] += int(row[key])
    return totals


def compute_subject_volcanic_index(
    subject: dict[str, Any],
    punishments_s1_s10: int,
    punishments_s1_s8: int,
    weights: dict[str, int] = MAGMA_WEIGHTS,
) -> dict[str, Any]:
    """
    Compute the deterministic integer Volcanic Index ("the Boom") and full
    component-by-component arithmetic trace for a single Joker.
    """
    c1 = punishments_s1_s10 * weights["C1_punishments_per_unit"]
    c2 = int(subject["volcanic_surname_etymology"]) * weights["C2_volcanic_etymology"]
    c3 = (
        int(subject["pizza_delivery_job"]) * weights["C3_pizza_delivery"]
        + int(subject["food_battle_podcast"]) * weights["C3_food_podcast"]
        + int(subject["food_book_or_food_dogs"]) * weights["C3_food_book_or_dogs"]
    )
    c4 = int(subject["documented_phobias_count"]) * weights["C4_phobia_per_unit"]
    identity_units = int(subject["punishment_tattoos_count"]) + int(
        subject["forced_identity_or_marriage_punishments"]
    )
    c5 = identity_units * weights["C5_identity_eruption_per_unit"]
    c6 = (
        int(subject["staten_island_tenderloins"]) * weights["C6_staten_island_baseline"]
        + int(subject["solo_standup_special"]) * weights["C6_solo_standup_special"]
    )

    boom = int(c1 + c2 + c3 + c4 + c5 + c6)

    components = [
        {
            "code": "C1",
            "name": "Seismic Punishment Load",
            "raw_value": punishments_s1_s10,
            "formula": f"{punishments_s1_s10} punishments (S1-S10E17) x {weights['C1_punishments_per_unit']}",
            "points": c1,
            "receipt_ids": ["R07"],
            "advocacy_flag": "moderate (raw cumulative count favors active S10 cast over Joe)",
        },
        {
            "code": "C2",
            "name": "Nominative Geological Resonance",
            "raw_value": int(subject["volcanic_surname_etymology"]),
            "formula": f"{subject['volcanic_surname_etymology']} x {weights['C2_volcanic_etymology']} (exact surname match to Italian volcanic island Vulcano)",
            "points": c2,
            "receipt_ids": ["R01", "R06"],
            "advocacy_flag": "pure advocacy (nominative determinism)",
        },
        {
            "code": "C3",
            "name": "Pizza-Grease & Food-Combat Coefficient",
            "raw_value": {
                "pizza_delivery_job": int(subject["pizza_delivery_job"]),
                "food_battle_podcast": int(subject["food_battle_podcast"]),
                "food_book_or_food_dogs": int(subject["food_book_or_food_dogs"]),
            },
            "formula": (
                f"{subject['pizza_delivery_job']}*{weights['C3_pizza_delivery']} (pizza job) + "
                f"{subject['food_battle_podcast']}*{weights['C3_food_podcast']} (Taste Buds) + "
                f"{subject['food_book_or_food_dogs']}*{weights['C3_food_book_or_dogs']} (food book/dogs)"
            ),
            "points": c3,
            "receipt_ids": ["R04", "R07", "R09"],
            "advocacy_flag": "high advocacy (Sal-tailored food weights)",
        },
        {
            "code": "C4",
            "name": "Phobic Pressure Chamber",
            "raw_value": int(subject["documented_phobias_count"]),
            "formula": f"{subject['documented_phobias_count']} documented phobias x {weights['C4_phobia_per_unit']}",
            "points": c4,
            "receipt_ids": ["R02", "R07"],
            "advocacy_flag": "high advocacy (selected neuroticism proxy)",
        },
        {
            "code": "C5",
            "name": "Permanent Ink & Identity Eruptions",
            "raw_value": identity_units,
            "formula": f"({subject['punishment_tattoos_count']} tattoos + {subject['forced_identity_or_marriage_punishments']} identity/marriage punishments) x {weights['C5_identity_eruption_per_unit']}",
            "points": c5,
            "receipt_ids": ["R01", "R02", "R03", "R04", "R07"],
            "advocacy_flag": "moderate advocacy (highlights Sal's signature gags)",
        },
        {
            "code": "C6",
            "name": "Staten Island Tectonic Baseline + Solo Special",
            "raw_value": {
                "staten_island_tenderloins": int(subject["staten_island_tenderloins"]),
                "solo_standup_special": int(subject["solo_standup_special"]),
            },
            "formula": (
                f"{subject['staten_island_tenderloins']}*{weights['C6_staten_island_baseline']} (Staten Island / Tenderloins) + "
                f"{subject['solo_standup_special']}*{weights['C6_solo_standup_special']} (solo TV stand-up special)"
            ),
            "points": c6,
            "receipt_ids": ["R01", "R02", "R03", "R04", "R05"],
            "advocacy_flag": "moderate advocacy (rewards stand-up special over novels/brewery)",
        },
    ]

    return {
        "id": subject["id"],
        "name": subject["name"],
        "full_name": subject["full_name"],
        "volcanic_index": boom,
        "punishments_s1_s10e17": punishments_s1_s10,
        "punishments_s1_s8": punishments_s1_s8,
        "ij_episodes_wikipedia": int(subject["ij_episodes_wikipedia"]),
        "components": components,
        "receipts": subject["receipts"],
    }


def run_magma() -> dict[str, Any]:
    """Execute the full Magma pipeline and write data/computed_magma.json."""
    facts = load_facts()
    receipts = load_receipts()

    # Verify every referenced receipt exists on disk
    seasons = facts["seasons_wiki_s1_s10e17"]
    for row in seasons:
        if row["receipt_id"] not in receipts:
            raise FileNotFoundError(f"Missing receipt {row['receipt_id']}")
    for subj in facts["subjects"]:
        for rid in subj["receipts"]:
            if rid not in receipts:
                raise FileNotFoundError(f"Missing receipt {rid} for {subj['id']}")

    totals_s1_s10 = compute_season_punishments(seasons)
    totals_s1_s8 = compute_season_punishments(seasons, max_season=8)

    results = []
    for subj in facts["subjects"]:
        sid = subj["id"]
        res = compute_subject_volcanic_index(
            subj,
            punishments_s1_s10=totals_s1_s10[sid],
            punishments_s1_s8=totals_s1_s8[sid],
        )
        results.append(res)

    # Rank descending by Volcanic Index (tie-break deterministically by id)
    ranked = sorted(results, key=lambda r: (-r["volcanic_index"], r["id"]))
    for idx, item in enumerate(ranked, start=1):
        item["rank"] = idx

    sal_result = next(r for r in ranked if r["id"] == "sal")

    payload = {
        "claim_m1": CLAIM_M1,
        "target_subject": "sal",
        "the_boom": sal_result["volcanic_index"],
        "weights": MAGMA_WEIGHTS,
        "subjects_ranked": ranked,
        "by_id": {r["id"]: r for r in ranked},
        "season_totals_s1_s10e17": totals_s1_s10,
        "season_totals_s1_s8": totals_s1_s8,
        "receipts_index": {
            rid: {k: v for k, v in rec.items() if k != "content"}
            for rid, rec in receipts.items()
        },
    }

    OUTPUT_FILE.write_text(
        json.dumps(payload, indent=2, sort_keys=False) + "\n", encoding="utf-8"
    )
    return payload


if __name__ == "__main__":
    out = run_magma()
    print(f"MAGMA COMPLETE: Sal Vulcano Volcanic Index ('the Boom') = {out['the_boom']}")
    for row in out["subjects_ranked"]:
        print(f"  #{row['rank']} {row['name']}: {row['volcanic_index']}")
