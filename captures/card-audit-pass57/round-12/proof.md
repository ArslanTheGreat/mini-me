# Card audit pass 57 round 12 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round12.py`
- Fault: Newer respawn blocks stale callback.
- Fix: An older delayed CharacterAdded callback could redraw after a new spawn. The callback returns when token ~= spawnToken before refresh.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
