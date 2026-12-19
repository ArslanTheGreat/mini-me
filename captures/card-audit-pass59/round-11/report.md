# Pass 59 round 11

- Test: `scripts/test/test_card_pass59_round11.py`
- Fault/Fix: An old comma party string is parsed and mapped to roster ids. saved captures string c.party and parseSavedParty splits it on commas, trims each piece and maps legacy ids through knownCardId.
- TEST ONLY, 0 Studio Play frames.
