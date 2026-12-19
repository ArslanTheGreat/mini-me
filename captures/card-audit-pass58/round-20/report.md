# Pass 58 round 20

- Test: `scripts/test/test_card_pass58_round20.py`
- Fault/Fix: A saved party keeps only owned ids and falls back to starter. saved() now keeps only ids where Roster.byId[id] and c.met[id] == true; all-unowned saved parties fall back to mica through cleanPartyList.
- TEST ONLY, 0 Studio Play frames.
