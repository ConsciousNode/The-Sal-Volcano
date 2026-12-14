# LIFTS.md — Provenance & Lifts Ledger (Phase 2)

## Template Provenance
- **Spec template referenced by v1 prompt**: `TEMPLATE.md` v2 (commit `6c05623`)
- **SHA-256 of `TEMPLATE.md`**: **UNAVAILABLE (FAILING REQUIREMENT — NOT FABRICATED)**
  - Reason: `TEMPLATE.md` was not attached to the build input package. Per project rules, no placeholder or guessed hash is substituted.

## Code, Media, Font, and Audio Lifts
- **Phase 2 3D & Audio Wrapper Lift**: Adapted the sculpted 3D Sal Vulcano bust renderer, 2D finite-difference thermal PDE heatmap, Mogi uplift, seismograph / phase-portrait scope, balanced ternary readout, 8 phobia/punishment triggers, 60s Episode Survival mode, dual-formant stereo Web Audio cat/foley synthesizer, and T1/T5 live engine checks from the user-provided v5 HTML file (`THE SAL VULCANO v5 · Sculpted 3D Vulcano, Formant Cat Audio & Epistemic Audit.html`).
- **Audited Core (`magma.py`, `ash_audit.py`, `data/jokers_facts.json`, `RECEIPTS/R01–R09`)**: 100% original from delivery/v1, unmodified.
- **Pre-made binary assets (images, fonts, audio)**: None. All visuals are procedural Canvas 2D/3D; all audio is procedural Web Audio API; typography uses system font stacks.

| Item | Type | Source | SHA-256 | Notes |
| --- | --- | --- | --- | --- |
| `TEMPLATE.md` (commit `6c05623`) | Spec template | Not provided in build input | `UNAVAILABLE` | Logged as unmet requirement in `REPORT.md` |
| `THE SAL VULCANO v5 · Sculpted 3D Vulcano, Formant Cat Audio & Epistemic Audit.html` | HTML/JS 3D & Web Audio wrapper | User-attached Phase 2 input | `be6ded195c2208ff66bcb21a4dbadeb3c500d69b354a2b30f594980868b188b0` | Adapted into `eruption.py` with v5's un-audited 7,041.68 brief replaced by v1 audited Magma (2,655) & Ash Audit |
| Binary media / fonts / audio | Assets | None | N/A | 100% procedural in code |
