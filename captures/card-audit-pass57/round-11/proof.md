# Card audit pass 57 round 11 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round11.py`
- Fault: CharacterAdded clears trail before the respawn wait.
- Fix: CharacterAdded waited 0.6 s before clearing smoothed, letting cards fly across the map. It now captures spawnToken and clears smoothed before task.wait(0.6).
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
