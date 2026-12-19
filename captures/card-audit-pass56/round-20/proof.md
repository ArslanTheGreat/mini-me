# Card audit pass 56 round 20 (TEST ONLY)

- Test: `scripts/test/test_card_pass56_round20.py`
- Fault: CardArt header/footer description current.
- Fix: CardArt header description now states HERO/DATA/PICTURE and card-face text helper rule, with no stale footer/r rarity text.
- Fail-first: `captures/card-audit-pass56/fail-first.log` on clean base `e65305133`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass56/focused.log`: `Ran 20 tests OK`.
- Commit: `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
