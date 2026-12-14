# PREREGISTRATION.md — The Sal Volcano (v1)

Signed off conceptually by Kham. Spec authored under full creative control grant.  
This file is committed before any Magma formula is finalized and before any build is requested from Neon.

If a rule here turns out to be wrong, results are reported under both the original rule and the corrected one. Any unforeseen change required by the shape of the data goes in a dated addendum, committed before the affected analysis runs.

---

## Scope

- Subject: Sal Vulcano (and, for controls, the other three main Jokers where the same pipeline can be applied).
- Primary claim (verbatim): “Sal Vulcano is a walking, talking, pizza-grease-covered geological event, and the Volcanic Index proves it.”
- The claim is counterfactual / absurdist and has no truth value the Magma is required to defend. The Magma only produces the number. The Eruption advocates. The Ash Audit measures substance.

## Fixed before any formula work

1. The Volcanic Index is a single integer.
2. Every input to the Index must be publicly checkable and cited in `RECEIPTS/`.
3. Allowed source classes (non-exhaustive but binding):
   - Episode and challenge outcomes from *Impractical Jokers*
   - Documented physical comedy incidents, injuries, prop destruction, or “almost died” moments that appear in reliable public records
   - Measurable proxies for cultural footprint (wiki presence, database entries, etc.) that can be counted reproducibly
   - Character traits only when they can be turned into a defended, countable quantity
4. No private information. No fabricated numbers. No uncited estimates.
5. The same pipeline, or a clearly documented minimal adaptation of it, must be runnable on Brian Quinn, James Murray, and Joe Gatto as controls.
6. The Ash Audit must include at least:
   - Sensitivity to reasonable alternative codings of the same events
   - Comparison of Sal’s Index against the other three Jokers under the same rules
   - A plain-language judgment of how much of the final number is robust signal versus advocacy choice
7. The builder of the Magma/Eruption does not author the final pass/fail thresholds of the Ash Audit.

## What counts as a complete v1 delivery

A delivery is complete when:

- `python run_all.py` regenerates every derived artifact from the committed sources.
- The Volcanic Index is produced and fully receipted.
- `eruption.html` is a single self-contained file that presents the Index and the claim, works offline, and makes every source reachable.
- The Ash Audit materials are present and can be run independently.
- `REPORT.md` records every unmet requirement, every stand-in, and every conflict.
- `LIFTS.md` lists every external lift with source and hash.
- All tests that are claimed to pass actually exercise the claimed behavior.

“I can’t” on any part is acceptable if it is declared in `REPORT.md` and any user-visible stand-in is labelled.

## Open questions left for the build (explicitly not fixed yet)

- Exact arithmetic formula for the Volcanic Index.
- Precise coding rules for edge-case events (to be proposed by the builder and stress-tested by the Ash Audit).
- Visual and rhetorical style of the Eruption (theatrical latitude is intentional).

These will be fixed in the prompt or in a later prereg addendum before the corresponding analysis is treated as confirmatory.
