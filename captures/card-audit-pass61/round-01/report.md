# Pass 61 round 01

- Test: `scripts/test/test_card_pass61_round01.py`
- Fault/Fix: one card tap at a time with a debounce and an in-flight lock. Added claimCardTap, releaseCardTap, CARD_TAP_DEBOUNCE, busy lock, debounce and token timeout.
- TEST ONLY, 0 Studio Play frames.
