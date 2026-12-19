# Pass 60 round 19

- Test: `scripts/test/test_card_pass60_round19.py`
- Fault/Fix: A present detail girl still redraws cleanly after refresh and the cleanup runs first. The cleanup runs before the existing valid-id guard and openDetail(detailGirlId) for present girls.
- TEST ONLY, 0 Studio Play frames.
