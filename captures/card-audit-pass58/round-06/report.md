# Pass 58 round 06

- Test: `scripts/test/test_card_pass58_round06.py`
- Fault/Fix: Prism tier chip resets the collection scroll to the top. Switching tier chip kept the old deep scroll position. The tier handler now calls scrollTopForFilter before drawPageNow; Prism has 2 cards and 1 row.
- TEST ONLY, 0 Studio Play frames.
