# Card audit pass 58 round 17 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round17.py`
- Fault: Party swap during an open reveal defers the page refresh.
- Fix: refreshAllNow now returns early under a visible cinema and sets pendingPageRefresh instead of rebuilding the hidden page.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
