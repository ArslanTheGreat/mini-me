# Pass 59 round 10

- Test: `scripts/test/test_card_pass59_round10.py`
- Fault/Fix: An old array-shaped met list migrates to the keyed map and drops unknown ids. normalizeSavedFlagList scans ipairs(raw), maps each value through knownCardId and stores out[id] = true only for roster ids.
- TEST ONLY, 0 Studio Play frames.
