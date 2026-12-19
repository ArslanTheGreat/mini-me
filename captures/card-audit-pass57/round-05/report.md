# Pass 57 round 05

- Test: `scripts/test/test_card_pass57_round05.py`
- Fault/Fix: Collection page refuses to open under the reveal cinema. openPage had no cinema guard, so a find prompt/card open could layer the page under the reveal. openPage returns false while cinema is visible or HG_RevealCardOpen is true.
- TEST ONLY, 0 Studio Play frames.
