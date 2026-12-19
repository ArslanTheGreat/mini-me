# Card audit pass 57 round 01 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round01.py`
- Fault: Two reveals in the same frame keep both cards.
- Fix: GirlCardsClient last-write single pendingGirl slot overwrote the first reveal. Added pendingAfter FIFO queue; announceCard keeps the first pending girl and appends distinct later ids.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
