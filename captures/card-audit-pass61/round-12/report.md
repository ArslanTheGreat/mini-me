# Pass 61 round 12

- Test: `scripts/test/test_card_pass61_round12.py`
- Fault/Fix: a second finger during a drag cannot reset the drag start or moved flag. InputBegan only starts tracking when touchDragStart is nil, so a second finger cannot reset the drag.
- TEST ONLY, 0 Studio Play frames.
