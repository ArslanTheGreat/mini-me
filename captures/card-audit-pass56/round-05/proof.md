# Card audit pass 56 round 05 (TEST ONLY)

- Test: `scripts/test/test_card_pass56_round05.py`
- Fault: CardArt draw art window comment current.
- Fix: CardArt.luau draw art window comment updated from 60x56 at 6,6 to 84x50 at 6,40.
- Fail-first: `captures/card-audit-pass56/fail-first.log` on clean base `e65305133`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass56/focused.log`: `Ran 20 tests OK`.
- Commit: `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
