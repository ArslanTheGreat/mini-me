# Pass 59 round 08

- Test: `scripts/test/test_card_pass59_round08.py`
- Fault/Fix: The saved card data is normalized before the roster copy is built. saved calls normalizeSavedFlagList on rawMet and rawRevealed and parseSavedParty on rawParty before the Roster.all copy loop.
- TEST ONLY, 0 Studio Play frames.
