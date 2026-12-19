# Pass 62 round 08

- Test: `scripts/test/test_card_pass62_round08.py`
- Fault/Fix: rank labels never derive from filtered visible page, only the 43-girl roster. Refresh helper reads only Roster.all, never visible filtered state.
- TEST ONLY, 0 Studio Play frames.
