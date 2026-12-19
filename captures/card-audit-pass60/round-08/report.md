# Pass 60 round 08

- Test: `scripts/test/test_card_pass60_round08.py`
- Fault/Fix: openPage always resets the collection scroll to the top before drawing. openPage calls scrollTopForFilter before layoutFilters and drawPageNow.
- TEST ONLY, 0 Studio Play frames.
