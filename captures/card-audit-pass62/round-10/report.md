# Pass 62 round 10

- Test: `scripts/test/test_card_pass62_round10.py`
- Fault/Fix: B clears stale smoothed trail when turning cards back on. B handler clears smoothed when cardsOn becomes true so returned companion snaps to slot.
- TEST ONLY, 0 Studio Play frames.
