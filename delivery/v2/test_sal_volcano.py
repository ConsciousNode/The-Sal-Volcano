#!/usr/bin/env python3
"""
test_sal_volcano.py — Verification suite for THE SAL VOLCANO.

MIT License. Python 3.11 standard library only. Relative paths only. Zero network calls.
No external code lifted.

Exercises:
- M1 verbatim claim presence in eruption.html
- M2 single integer Volcanic Index consistency across Magma, Eruption, and Ash Audit
- M3 control subjects (Sal, Murr, Q, Joe) all evaluated under identical pipeline
- Determinism (running run_all.py twice produces byte-identical outputs)
- Zero external requests / offline self-containment of eruption.html
- Stdlib-only imports and relative-path compliance across all shipped .py files
- Receipt presence and SHA-256 verification
- Ash Audit non-toothlessness (rank reversals, p > 0.05 on S1-S8, advocacy share > 50%)
- MANIFEST.md byte size and SHA-256 verification for every listed file
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).parent
STDLIB_MODULES = sys.stdlib_module_names
LOCAL_MODULES = {"magma", "ash_audit", "eruption", "run_all", "test_sal_volcano"}

VERBATIM_CLAIM = (
    "Sal Vulcano is a walking, talking, pizza-grease-covered geological event, "
    "and the Volcanic Index proves it."
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


class TestSalVolcano(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        # Run the single-command pipeline from the repo root
        proc = subprocess.run(
            [sys.executable, "run_all.py"],
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"run_all.py failed:\n{proc.stdout}\n{proc.stderr}")
        cls.magma = json.loads((BASE_DIR / "data" / "computed_magma.json").read_text(encoding="utf-8"))
        cls.audit = json.loads((BASE_DIR / "data" / "computed_audit.json").read_text(encoding="utf-8"))
        cls.eruption_html = (BASE_DIR / "eruption.html").read_text(encoding="utf-8")
        cls.audit_md = (BASE_DIR / "ASH_AUDIT.md").read_text(encoding="utf-8")

    def test_m1_verbatim_claim_in_eruption(self) -> None:
        self.assertIn(VERBATIM_CLAIM, self.eruption_html)
        self.assertEqual(self.magma["claim_m1"], VERBATIM_CLAIM)

    def test_m2_single_integer_volcanic_index(self) -> None:
        boom = self.magma["the_boom"]
        self.assertIsInstance(boom, int)
        self.assertEqual(boom, self.magma["by_id"]["sal"]["volcanic_index"])
        self.assertEqual(boom, self.audit["sal_boom"])
        self.assertIn(f"{boom:,}", self.eruption_html)
        self.assertIn(f"{boom:,}", self.audit_md)
        # Verify exact component sum equals Boom for every subject
        for subj in self.magma["subjects_ranked"]:
            comp_sum = sum(int(c["points"]) for c in subj["components"])
            self.assertEqual(comp_sum, subj["volcanic_index"], f"Sum mismatch for {subj['id']}")

    def test_m3_all_four_jokers_evaluated(self) -> None:
        ids = {s["id"] for s in self.magma["subjects_ranked"]}
        self.assertEqual(ids, {"sal", "murr", "q", "joe"})
        for sc in self.audit["scenarios"]:
            self.assertEqual(set(sc["scores"].keys()), {"sal", "murr", "q", "joe"})

    def test_eruption_zero_external_requests(self) -> None:
        # Must not load external scripts, stylesheets, images, fonts, or fetch/XHR
        forbidden_patterns = [
            r"<script[^>]+src\s*=",
            r"<link[^>]+href\s*=\s*['\"]https?://",
            r"<img[^>]+src\s*=\s*['\"]https?://",
            r"@import\s+url\s*\(",
            r"\bfetch\s*\(",
            r"\bXMLHttpRequest\b",
            r"\bWebSocket\b",
        ]
        for pat in forbidden_patterns:
            self.assertIsNone(
                re.search(pat, self.eruption_html, flags=re.IGNORECASE),
                f"Forbidden external request pattern found in eruption.html: {pat}",
            )

    def test_receipts_exist_and_embedded(self) -> None:
        receipt_files = list((BASE_DIR / "RECEIPTS").glob("R*.txt"))
        self.assertGreaterEqual(len(receipt_files), 9)
        for rid, meta in self.magma["receipts_index"].items():
            p = BASE_DIR / meta["filename"]
            self.assertTrue(p.is_file(), f"Missing receipt file: {p}")
            self.assertEqual(sha256_file(p), meta["sha256"])
            self.assertIn(meta["sha256"], self.eruption_html)

    def test_ash_audit_is_substantive_and_not_toothless(self) -> None:
        # Must expose advocacy dominance (>50% of Sal's Boom and >80% of margin)
        decomp = self.audit["decomposition"]
        self.assertGreater(decomp["advocacy_share_of_total_pct"], 50.0)
        self.assertGreater(decomp["advocacy_share_of_margin_pct"], 80.0)
        # Must include at least one realistic alternative coding where Sal loses #1
        self.assertGreaterEqual(len(self.audit["reversals_where_sal_loses_rank_1"]), 2)
        self.assertIn("A5", self.audit["reversals_where_sal_loses_rank_1"])
        # S1-S8 p-value must show non-significance (> 0.05)
        self.assertGreater(self.audit["s1_s8_significance"]["p_value"], 0.05)
        # Monte Carlo draws must sum to 1000
        self.assertEqual(sum(self.audit["monte_carlo"]["win_counts"].values()), 1000)

    def test_determinism_across_repeated_runs(self) -> None:
        targets = [
            BASE_DIR / "data" / "computed_magma.json",
            BASE_DIR / "data" / "computed_audit.json",
            BASE_DIR / "eruption.html",
            BASE_DIR / "ASH_AUDIT.md",
            BASE_DIR / "MANIFEST.md",
        ]
        before = {p.name: sha256_file(p) for p in targets}
        proc = subprocess.run(
            [sys.executable, "run_all.py"],
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(proc.returncode, 0)
        after = {p.name: sha256_file(p) for p in targets}
        self.assertEqual(before, after, "Outputs are not byte-identical across repeated runs")

    def test_stdlib_only_and_relative_paths(self) -> None:
        for py_file in sorted(BASE_DIR.glob("*.py")):
            src = py_file.read_text(encoding="utf-8")
            self.assertNotIn("/working" + "_dir/", src, f"Hardcoded sandbox path in {py_file.name}")
            tree = ast.parse(src, filename=py_file.name)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        top = alias.name.split(".")[0]
                        self.assertTrue(
                            top in STDLIB_MODULES or top in LOCAL_MODULES,
                            f"Non-stdlib import '{top}' in {py_file.name}",
                        )
                elif isinstance(node, ast.ImportFrom) and node.module:
                    top = node.module.split(".")[0]
                    self.assertTrue(
                        top in STDLIB_MODULES or top in LOCAL_MODULES,
                        f"Non-stdlib import '{top}' in {py_file.name}",
                    )

    def test_manifest_hashes_match_disk(self) -> None:
        manifest_text = (BASE_DIR / "MANIFEST.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\|\s*`([^`]+)`\s*\|\s*(\d+)\s*\|\s*`([0-9a-f]{64})`\s*\|$", manifest_text, flags=re.M)
        self.assertGreaterEqual(len(rows), 15)
        for rel_path, size_str, digest in rows:
            p = BASE_DIR / rel_path
            self.assertTrue(p.is_file(), f"Manifest entry missing on disk: {rel_path}")
            self.assertEqual(p.stat().st_size, int(size_str), f"Size mismatch for {rel_path}")
            self.assertEqual(sha256_file(p), digest, f"SHA-256 mismatch for {rel_path}")


if __name__ == "__main__":
    unittest.main()
