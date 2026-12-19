# Pass 61 round 05

- Test: `scripts/test/test_card_pass61_round05.py`
- Fault/Fix: the tap lock rejects a second fast tap but always opens for the first. claimCardTap refuses busy, visible detail and same-girl debounce, then sets lock; three handlers claim once and release once.
- TEST ONLY, 0 Studio Play frames.
