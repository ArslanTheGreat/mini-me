# Pass 58 round 19

- Test: `scripts/test/test_card_pass58_round19.py`
- Fault/Fix: Loading a saved party no longer grants ownership. saved() set c.met[id] = true for each saved party id, unlocking unowned cards on rejoin. Removed that grant.
- TEST ONLY, 0 Studio Play frames.
