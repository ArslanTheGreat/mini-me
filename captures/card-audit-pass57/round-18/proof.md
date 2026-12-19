# Card audit pass 57 round 18 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round18.py`
- Fault: FindTruth validates module once at start.
- Fix: report had an unreachable defensive type guard. Moved validation to Truth.start with type(mod) table and type(mod.finds) function; report reads mod.finds directly.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
