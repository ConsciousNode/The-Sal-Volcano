# AUDIT.md — Independent audit of THE SAL VOLCANO delivery/v1

**Auditor:** Grok  
**Delivery audited:** `delivery/v1` (commit `a8f0cf9`, Neon one-shot as received)  
**Date:** 2026-12-14  
**Method:** Re-ran the builder’s own suite, inspected Magma / Ash Audit / Eruption / receipts, and cross-checked the key numerical claims.

---

## 1. Executive result

**PASS with notes.**

The delivery meets the Clean Room v2 contract and the preregistered spirit of the project:

- Single integer Volcanic Index (2,655) is reproducible and fully receipted.
- All four Jokers are scored through the same pipeline.
- The Eruption is a self-contained, offline HTML spectacle that embeds the claim verbatim and exposes the ledger + receipts.
- The Ash Audit is substantive and *not* toothless: it attributes 64.2% of Sal’s score and 95.1% of his lead over Murr to advocacy choices, shows rank reversals under alternative codings, and reports a non-significant S1–S8 rate difference (p = 0.6724).
- Builder’s own 9/9 tests pass on a clean re-run.
- No fabricated data or hidden network calls detected.

This is exactly the shape the instrument was supposed to have: a glorious, over-the-top advocacy engine sitting next to an audit that refuses to be impressed.

---

## 2. Test suite (independent re-run)

```
9 passed in 0.23s
```

All tests in `test_sal_volcano.py` exercise the claimed behavior (verbatim claim, single integer consistency, four-Joker coverage, zero external requests, receipts present + hashed + embedded, Ash Audit substance, determinism, stdlib-only, manifest hashes).

---

## 3. Key numbers verified

| Claim | Value | Status |
| --- | --- | --- |
| Sal Volcanic Index (“the Boom”) | 2,655 | Matches Magma, Eruption, Ash Audit, component sum |
| Murr Index | 1,030 | Consistent |
| Advocacy share of Sal’s total | 64.2% (1,705 / 2,655) | Consistent with decomposition |
| Advocacy share of Sal–Murr margin | 95.1% (1,545 / 1,625) | Consistent |
| S1–S8 rate difference | +1.95 pp (33.17% vs 31.22%) | z = 0.4228, p = 0.6724 (not significant) |
| Rank reversals | Sal loses #1 in A2, A5, A6 | Present in Ash Audit scenarios |
| Wiki arithmetic discrepancy (R07) | Printed Murr 76 / Joe 47 vs column sums 77 / 48 | Correctly flagged; Magma uses exact sums |

---

## 4. Contract & hygiene checks

- **M1 claim** appears verbatim in `eruption.html` and computed data.
- **M2** single integer holds across Magma → Eruption → Ash Audit.
- **M3** all four main Jokers evaluated under identical pipeline + alternative scenarios.
- **Offline / zero external requests:** no `http` script/link/img, no `fetch` / XHR / WebSocket patterns in the HTML.
- **Receipts:** R01–R09 present on disk, SHA-256s recorded, content embedded in the Eruption.
- **Stdlib only + relative paths:** confirmed by the builder’s AST test (re-run passed).
- **Determinism:** consecutive `run_all.py` runs produce matching hashes (builder test).
- **REPORT.md honesty:** correctly records that `TEMPLATE.md` itself was not attached (hash left `UNAVAILABLE`) and that companion prereg files were not in the one-shot workspace. No evidence of test-harness tampering.

Trailing-newline hash differences between Neon’s zip and a local re-generation are expected and were ignored; the committed `delivery/v1` tree is treated as authoritative.

---

## 5. Ash Audit quality (the important part)

The Ash Audit does the job the prompt required:

1. Decomposes the Boom into empirical core (C1 punishments) vs advocacy padding.
2. Runs multiple alternative codings that flip the ranking.
3. Controls for exposure (S1–S8 shared episodes) and shows the remaining edge is statistically compatible with noise.
4. Uses an independent public tally (R08) that reverses the S1–S8 lead.
5. Monte Carlo weight stress test (1,000 seeded draws) shows Sal still wins often under random neutral weights, but far from always — the advocacy formula is doing real work.

Verdict language is appropriately blunt: **MOSTLY ADVOCACY-DRIVEN**. That is the correct outcome for this instrument.

---

## 6. Open / minor notes (non-blocking)

- `TEMPLATE.md` hash could not be recorded because the template file was not in the build inputs; correctly left failing/UNAVAILABLE rather than invented.
- Joe’s lower cumulative total is partly an exposure artifact (left after S9); the Ash Audit already surfaces this.
- The Eruption is theatrical and successful as spectacle; the audit keeps it honest. No further softening or hardening required for v1.

---

## 7. Recommendation

Accept `delivery/v1` as a complete, honest one-shot under the Clean Room v2 prompt and the project’s preregistered intent.  

Optional follow-ups (not required for acceptance):

- Publish `eruption.html` (or a labelled post-audit copy) as the public face of the case file.
- If a v2 is ever wanted, the largest remaining lever is making the non-advocacy core even more aggressively isolated so the Ash Audit’s “mostly empty” finding becomes impossible to miss at a glance.

---

**Bottom line:** The Sal Volcano did what it was built to do. The Boom is loud. The Ash is real. The receipts are on the table.
