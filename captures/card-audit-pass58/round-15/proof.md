# Card audit pass 58 round 15 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round15.py`
- Fault: An expired pending reveal is dropped and the queue advances.
- Fix: The tap handler logs a timed-out pending reveal, clears it, and promotes the next pendingAfter card.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
