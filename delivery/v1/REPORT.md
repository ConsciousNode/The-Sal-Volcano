# REPORT.md — THE SAL VOLCANO Builder Report

> "If a requirement can't be met, or conflicts with another, say so in REPORT.md and leave it failing. Never change test harnesses, accessors, I/O or the auditor's scripts to make a check pass."
> "Don't describe anything as working unless a test exercises it."

## 1. Environment & Build Summary
- **Builder**: Gemini Neon (one-shot Clean Room v2 build)
- **Runtime verified**: Python `3.11.2`, standard library only, zero network calls at runtime, relative paths only.
- **Single-command regeneration**: `python run_all.py` (tested via `python3 run_all.py` and verified byte-identical across consecutive runs in `test_sal_volcano.py`).
- **Licence**: MIT (`LICENSE`).

## 2. Unmet Requirements & Prompt Conflicts (Left Failing, Not Faked)
1. **`TEMPLATE.md` SHA-256 in `LIFTS.md` — FAILING / UNAVAILABLE**:
   - The prompt states: *"SHA-256 of the template to be recorded in LIFTS.md by the builder"* (referencing `TEMPLATE.md` v2, commit `6c05623`).
   - `TEMPLATE.md` was **not attached** to the build input (only `MANIFEST.md` was attached as a file; `../../PREREGISTRATION.md`, `../../CONCEPT.md`, and `../../README.md` listed in the input `MANIFEST.md` were also not present in the workspace).
   - Action taken: Recorded honestly as `UNAVAILABLE` in `LIFTS.md` and left failing rather than fabricating a hash.
2. **Missing Companion Spec Files (`PREREGISTRATION.md`, `CONCEPT.md`, `README.md`) — NOT PROVIDED**:
   - Because `PREREGISTRATION.md` was not attached, this build adheres strictly to the contract and constraints stated inside the inline Clean Room v2 prompt itself. If `PREREGISTRATION.md` contains additional binding constraints not repeated in the prompt, they could not be checked here.
3. **`python` vs `python3` Executable Name on Linux Sandbox**:
   - The VM provides `python3` (`Python 3.11.2`); `python` is not symlinked in `PATH` on this container. `run_all.py` uses `#!/usr/bin/env python3` and works identically under `python run_all.py` on any system where `python` points to Python 3.11+.

## 3. Stand-Ins
- **None.** No `STAND-IN` data or synthetic metrics were used. Every numeric and biographical input in `data/jokers_facts.json` is backed by a real, publicly checkable source archived in `RECEIPTS/R01–R09` with URL, retrieval date (`2026-12-13`), and SHA-256 hash.

## 4. What Worked (Verified by `test_sal_volcano.py`)
All 9 test cases in `test_sal_volcano.py` exercise the claimed behavior:
1. `test_m1_verbatim_claim_in_eruption`: Verifies the exact M1 claim appears verbatim in `eruption.html` and `data/computed_magma.json`.
2. `test_m2_single_integer_volcanic_index`: Verifies the single integer Volcanic Index (`2,655`) is consistent across `magma.py`, `eruption.html`, and `ASH_AUDIT.md`, and equals the exact sum of components for all 4 Jokers.
3. `test_m3_all_four_jokers_evaluated`: Verifies Sal Vulcano, James Murray, Brian Quinn, and Joe Gatto are all processed through the identical pipeline and all Ash Audit scenarios.
4. `test_eruption_zero_external_requests`: Verifies `eruption.html` contains zero external `<script src>`, `<link href="http">`, `<img src="http">`, `@import url(`, `fetch(`, `XMLHttpRequest`, or `WebSocket` patterns.
5. `test_receipts_exist_and_embedded`: Verifies all 9 `RECEIPTS/R*.txt` files exist, match their SHA-256 hashes, and are embedded inside `eruption.html`.
6. `test_ash_audit_is_substantive_and_not_toothless`: Verifies the Ash Audit exposes >50% advocacy padding (64.2% of Sal's Boom; 95.1% of his lead over Murr), detects >=2 rank reversals where Sal loses #1 (`A2`, `A5`, `A6`), computes non-significant S1–S8 p-value (`p > 0.05`), and executes 1,000 deterministic Monte Carlo draws.
7. `test_determinism_across_repeated_runs`: Verifies two consecutive executions of `run_all.py` produce byte-identical SHA-256 hashes for all generated outputs.
8. `test_stdlib_only_and_relative_paths`: Uses Python's `ast` module to verify every `.py` file imports only Python 3.11 standard library or local project modules and contains zero hardcoded sandbox paths.
9. `test_manifest_hashes_match_disk`: Verifies every file listed in `MANIFEST.md` exists on disk with matching byte size and SHA-256 digest.

## 5. Attached Input File Verification
- Attached input `MANIFEST.md` SHA-256: `e26f4a0335a741284febf1bb49f9c8d8d8ae599c44bde993cf094662f451eb41` (637 bytes).
