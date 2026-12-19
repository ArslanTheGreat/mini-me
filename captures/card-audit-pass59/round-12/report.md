# Pass 59 round 12

- Test: `scripts/test/test_card_pass59_round12.py`
- Fault/Fix: An old flat numeric bond applies to the starter and stays clamped. saved maps a numeric c.bond to rawBond = { [STARTER] = finiteNumber(c.bond, 0) } before the clamp loop over Roster.all.
- TEST ONLY, 0 Studio Play frames.
