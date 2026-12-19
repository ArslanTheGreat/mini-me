# Pass 57 round 06

- Test: `scripts/test/test_card_pass57_round06.py`
- Fault/Fix: Detail card refuses to open under the reveal cinema. openDetail had no cinema guard. It now returns false before changing detail state while cinema is visible.
- TEST ONLY, 0 Studio Play frames.
