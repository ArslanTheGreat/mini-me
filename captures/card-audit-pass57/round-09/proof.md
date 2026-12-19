# Card audit pass 57 round 09 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round09.py`
- Fault: Tap keeps pending reveal until girl data loads.
- Fix: A tap on an unknown/unloaded girl cleared pendingGirl and lost the reveal. playReveal returns false for missing girl; chip tap restores pendingGirl and keeps the chip visible.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
