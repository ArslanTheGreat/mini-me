# Pass 59 round 05

- Test: `scripts/test/test_card_pass59_round05.py`
- Fault/Fix: The first-find award is guarded and cannot block the unlock. awardFirstFind wraps the Wallet require and each Wallet.add in pcall, logs a skip if Wallet is missing, and returns okShards and okGlimmer.
- TEST ONLY, 0 Studio Play frames.
