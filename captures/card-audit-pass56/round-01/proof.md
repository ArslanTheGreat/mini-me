# Card audit pass 56 round 01 (TEST ONLY)

- Test: `scripts/test/test_card_pass56_round01.py`
- Fault: CardArt header size/window comment matches W=132,H=200 and PICTURE 6,40,84,50.
- Fix: CardArt.luau header comment changed from 72x114/60x56 footer text to current HERO/DATA/PICTURE layout and note tap page uses its own text helper.
- Fail-first: `captures/card-audit-pass56/fail-first.log` on clean base `e65305133`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass56/focused.log`: `Ran 20 tests OK`.
- Commit: `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
