# Pass 61 round 03

- Test: `scripts/test/test_card_pass61_round03.py`
- Fault/Fix: a locked grid card claims one tap and releases after opening detail. Locked grid handler checks drag, cooldown and claimCardTap before openDetail and releases after.
- TEST ONLY, 0 Studio Play frames.
