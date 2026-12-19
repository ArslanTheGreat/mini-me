# Pass 59 round 17

- Test: `scripts/test/test_card_pass59_round17.py`
- Fault/Fix: The FindTruth report row prints the girl name and the rank letter. FindTruth.report format now has | rank %s | and prints tostring(f.rank or "?"); the FindTruth label prints name - rank.
- TEST ONLY, 0 Studio Play frames.
