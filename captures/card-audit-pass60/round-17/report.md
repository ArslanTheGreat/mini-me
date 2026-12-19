# Pass 60 round 17

- Test: `scripts/test/test_card_pass60_round17.py`
- Fault/Fix: The party edge skips any id whose girl lookup is not that exact girl. drawEdge requires type(g) == table and g.id == party[i] before inserting the edge card.
- TEST ONLY, 0 Studio Play frames.
