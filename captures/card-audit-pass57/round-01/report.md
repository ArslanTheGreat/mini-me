# Pass 57 round 01

- Test: `scripts/test/test_card_pass57_round01.py`
- Fault/Fix: Two reveals in the same frame keep both cards. GirlCardsClient last-write single pendingGirl slot overwrote the first reveal. Added pendingAfter FIFO queue; announceCard keeps the first pending girl and appends distinct later ids.
- TEST ONLY, 0 Studio Play frames.
