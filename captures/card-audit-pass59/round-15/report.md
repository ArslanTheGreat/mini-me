# Pass 59 round 15

- Test: `scripts/test/test_card_pass59_round15.py`
- Fault/Fix: A legacy saved party keeps only met roster ids and falls back to mica. The exact pass 58 party condition is kept after parseSavedParty maps legacy ids; unowned, unknown and duplicate ids drop and empty falls back to mica.
- TEST ONLY, 0 Studio Play frames.
