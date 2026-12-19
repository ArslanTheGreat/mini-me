# Pass 60 round 07

- Test: `scripts/test/test_card_pass60_round07.py`
- Fault/Fix: openPage reapplies the chosen filter styles before drawing. openPage calls refreshFilterStyles after page.Visible and before drawPageNow.
- TEST ONLY, 0 Studio Play frames.
