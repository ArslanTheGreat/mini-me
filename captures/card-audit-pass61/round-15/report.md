# Pass 61 round 15

- Test: `scripts/test/test_card_pass61_round15.py`
- Fault/Fix: a 12 px drag marks the gesture moved and cooldown covers the release frame. touchDragExceeded checks math.abs dx/dy over 12 px and cooldown covers release.
- TEST ONLY, 0 Studio Play frames.
