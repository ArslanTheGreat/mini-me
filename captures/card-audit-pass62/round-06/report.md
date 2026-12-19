# Pass 62 round 06

- Test: `scripts/test/test_card_pass62_round06.py`
- Fault/Fix: refreshTierCounts runs on page reopen and every drawPageNow. Called refreshTierCounts in refreshFilterStyles and drawPageNow.
- TEST ONLY, 0 Studio Play frames.
