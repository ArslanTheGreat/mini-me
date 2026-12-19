# Pass 59 round 02

- Test: `scripts/test/test_card_pass59_round02.py`
- Fault/Fix: A first find pays 25 Shards through the Wallet once. Added FIRST_FIND_SHARDS = 25 and Wallet.add(player, "shards", FIRST_FIND_SHARDS, source) inside awardFirstFind with source first find <id>.
- TEST ONLY, 0 Studio Play frames.
