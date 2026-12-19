# Pass 62 round 04

- Test: `scripts/test/test_card_pass62_round04.py`
- Fault/Fix: refreshTierCounts recomputes ALL 43 and rank counts from Roster.all. Added refreshTierCounts helper reading Roster.all with ALL 43, rank counts and attributes.
- TEST ONLY, 0 Studio Play frames.
