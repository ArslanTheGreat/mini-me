# Card audit pass 57 round 10 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round10.py`
- Fault: CharacterRemoving clears trail and cancels stale respawn.
- Fix: CharacterRemoving hid cards only. It now increments spawnToken and clears smoothed so old card CFrames cannot trail from the previous character.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
