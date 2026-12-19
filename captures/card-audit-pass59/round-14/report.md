# Pass 59 round 14

- Test: `scripts/test/test_card_pass59_round14.py`
- Fault/Fix: Saved card maps keep only girls the current roster still has. normalizeSavedFlagList iterates Roster.all and knownCardId requires Roster.byId[mapped], so removed ids such as ghost are dropped.
- TEST ONLY, 0 Studio Play frames.
