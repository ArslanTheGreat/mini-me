# Card audit pass 58 round 18 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round18.py`
- Fault: Ending the reveal flushes the deferred refresh.
- Fix: endReveal clears the cinema, runs sync and then flushes pendingPageRefresh through refreshAllNow; ChangedEv still stores the fresh party state first.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
