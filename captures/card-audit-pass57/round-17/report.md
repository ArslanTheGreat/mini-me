# Pass 57 round 17

- Test: `scripts/test/test_card_pass57_round17.py`
- Fault/Fix: FindTruth counts missing plinths as disagreeing. report set which = part missing without wrong += 1, so missing forms reported 0 disagree. Missing parts now increment wrong.
- TEST ONLY, 0 Studio Play frames.
