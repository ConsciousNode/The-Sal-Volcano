# REPORT.md — THE SAL VOLCANO Builder Report (Phase 2)

> "If a requirement can't be met, or conflicts with another, say so in REPORT.md and leave it failing. Never change test harnesses, accessors, I/O or the auditor's scripts to make a check pass."
> "Don't describe anything as working unless a test exercises it."

## 1. Phase 2 Summary
- **Audited Core Preserved Verbatim**: `magma.py`, `ash_audit.py`, `data/jokers_facts.json`, and `RECEIPTS/R01–R09` were **not modified**.
  - Single Volcanic Index ("the Boom"): **2,655** (Sal) vs **1,030** (Murr), **910** (Q), **705** (Joe).
  - Ash Audit verdict remains untouched: **MOSTLY ADVOCACY-DRIVEN (64.2% of Sal's score and 95.1% of his lead over #2 are advocacy artifacts)**, 3/6 rank reversals (`A2`, `A5` Reddit S1–S8, `A6`), S1–S8 `p = 0.6725`, and 1,000-draw Monte Carlo (`seed = 20261213`).
- **3D / Game Layer Integrated (`eruption.py` -> `eruption.html`)**:
  - Wrapped the audited core in the sculpted 3D Sal Vulcano bust, camera presets, auto-orbit, 2D thermal diffusion PDE heatmap, Cat Cutaway pressure chamber, Wireframe mode, Seismograph / Phase Portrait (`P vs dP/dt`) scope, 5-trit Balanced Ternary readout, 8 Phobia & Punishment triggers, 60s Episode Survival mode, dual-formant stereo Web Audio cat/foley synthesizer, and live T1/T5 engine self-audit adapted from the attached v5 HTML (lift hash recorded in `LIFTS.md`).
  - Replaced v5's un-audited `7,041.68` brief with the audited v1 `2,655` Volcanic Index, verbatim M1 claim, 4-Joker controls, 9 embedded receipts, and un-ignorable Ash Audit badges in both the header and top-left HUD.

## 2. Unmet Requirements & Prompt Conflicts (Left Failing, Not Faked)
1. **`TEMPLATE.md` SHA-256 in `LIFTS.md` — FAILING / UNAVAILABLE**: `TEMPLATE.md` (commit `6c05623`) and companion files (`PREREGISTRATION.md`, `CONCEPT.md`, `README.md`) were not attached. Left honestly marked `UNAVAILABLE`.
2. **Stand-In Boundary**: All 9 factual inputs in `magma.py` / `ash_audit.py` remain 100% real cited facts (`RECEIPTS/R01–R09`). The 3D game-layer trigger deltas (`+42 MPa`, `-42 MPa`, etc.) are explicitly tagged `3D LAYER · STAND-IN` in the UI so they cannot be confused with audited Magma facts.

## 3. Verification (`test_sal_volcano.py`)
All 9 existing tests in `test_sal_volcano.py` were run unchanged after Phase 2 regeneration (`python3 run_all.py && python3 -m unittest -v test_sal_volcano.py`), exercising M1 verbatim claim, M2 single integer `2,655`, M3 all 4 Jokers, zero external requests in `eruption.html`, all 9 embedded receipts with matching SHA-256s, Ash Audit substance, byte-for-byte determinism, stdlib-only / relative-path compliance, and `MANIFEST.md` hash integrity.

## 4. Attached Input File Hashes
- Input `MANIFEST.md` SHA-256: `e26f4a0335a741284febf1bb49f9c8d8d8ae599c44bde993cf094662f451eb41` (637 bytes).
- Input v5 HTML SHA-256: `be6ded195c2208ff66bcb21a4dbadeb3c500d69b354a2b30f594980868b188b0`.
