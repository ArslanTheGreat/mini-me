# Card audit pass 58 round 01 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round01.py`
- Fault: The collection page builds from the canonical 43-girl roster.
- Fix: drawPageNow counted and displayed state.girls directly, so a partial or missing state list had the wrong total. It now overlays state by id on Roster.all into a canonical 43-row list.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
