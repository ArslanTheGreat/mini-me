# Card audit pass 58 round 13 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round13.py`
- Fault: Pending reveals carry a finite TTL stamp.
- Fix: A pending reveal for a girl whose data never loads could stay at the front forever. Added PENDING_TTL = 8, pendingSince and pendingExpired; announceCard stamps pendingSince.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
