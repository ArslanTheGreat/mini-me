# Card audit pass 59 round 02 (TEST ONLY)

- Test: `scripts/test/test_card_pass59_round02.py`
- Fault: A first find pays 25 Shards through the Wallet once.
- Fix: Added FIRST_FIND_SHARDS = 25 and Wallet.add(player, "shards", FIRST_FIND_SHARDS, source) inside awardFirstFind with source first find <id>.
- Fail-first: `captures/card-audit-pass59/fail-first.log` on clean base `71900b852`: `Ran 20 tests FAILED (failures=16, errors=4)`.
- Focused after fix and after origin merge `aa5f60d32`: `captures/card-audit-pass59/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `d608a117b`; origin merge `aa5f60d32` keeping both sides of `3cf6e494d`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
