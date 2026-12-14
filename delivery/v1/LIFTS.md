# LIFTS.md — Provenance & Lifts Ledger

## Template Provenance
- **Spec template referenced by prompt**: `TEMPLATE.md` v2 (commit `6c05623`)
- **SHA-256 of `TEMPLATE.md`**: **UNAVAILABLE (FAILING REQUIREMENT — NOT FABRICATED)**
  - Reason: `TEMPLATE.md` was not attached to the build input package (only `MANIFEST.md` was attached as a file, alongside the inline prompt text). Per project rules ("If a requirement can't be met, or conflicts with another, say so in REPORT.md and leave it failing"), no placeholder or guessed hash is substituted.
- **Attached input `MANIFEST.md` SHA-256**: Computed and recorded in `REPORT.md`.

## Code, Media, Font, and Audio Lifts
- **External code lifted**: None. All Python modules (`magma.py`, `ash_audit.py`, `eruption.py`, `run_all.py`, `test_sal_volcano.py`), HTML, CSS, SVG, Canvas particle engine, and Web Audio synthesizer were written from scratch using only the Python 3.11 standard library and browser-native APIs.
- **Pre-made binary assets (images, fonts, audio)**: None. All visuals are procedurally rendered via inline SVG and HTML5 Canvas; typography uses system font stacks; optional sound effects are synthesized procedurally via the Web Audio API.
- **Public factual sources**: All factual inputs are cited with URLs, retrieval timestamps, excerpts, and SHA-256 hashes in `RECEIPTS/`.

| Item | Type | Source | SHA-256 | Notes |
| --- | --- | --- | --- | --- |
| `TEMPLATE.md` (commit `6c05623`) | Spec template | Not provided in build input | `UNAVAILABLE` | Logged as unmet requirement in `REPORT.md` |
| External libraries / code snippets | Code | None | N/A | Zero external code lifted |
| Binary media / fonts / audio | Assets | None | N/A | 100% procedural in code |
