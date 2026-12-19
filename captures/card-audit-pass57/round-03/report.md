# Pass 57 round 03

- Test: `scripts/test/test_card_pass57_round03.py`
- Fault/Fix: Chip tap advances through queued reveals. After tapping the front card, pendingAfter[1] was never promoted. The chip handler now removes the first queued id and calls announceCard(nextId).
- TEST ONLY, 0 Studio Play frames.
