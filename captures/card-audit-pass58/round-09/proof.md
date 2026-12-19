# Card audit pass 58 round 09 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round09.py`
- Fault: Scroll helpers reset both axes and clamp finite ends.
- Fix: Added scrollTopForFilter and clampCollectionScroll with NaN and infinity guards and CardArt.scrollClamp.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
