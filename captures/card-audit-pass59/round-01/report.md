# Pass 59 round 01

- Test: `scripts/test/test_card_pass59_round01.py`
- Fault/Fix: A duplicate find returns before the award and keeps one persist per real find. The duplicate guard stayed first in Cards.meet; awardFirstFind now runs once after the guard and before push/persist.
- TEST ONLY, 0 Studio Play frames.
