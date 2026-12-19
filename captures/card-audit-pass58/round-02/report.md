# Pass 58 round 02

- Test: `scripts/test/test_card_pass58_round02.py`
- Fault/Fix: Duplicate, unknown and malformed state rows cannot add or remove page cards. State rows were trusted as-is. Canonical overlay uses byId[row.id] and g.met == true, drops unknown ids and ignores duplicates and malformed rows.
- TEST ONLY, 0 Studio Play frames.
