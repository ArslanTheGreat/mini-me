# Card audit pass 58 round 14 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round14.py`
- Fault: Tap clears the timer on a real start or expires an old pending card.
- Fix: Chip tap now clears pendingSince on a successful playReveal and runs pendingExpired after restoring a false start.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
