# Pass 57 round 13

- Test: `scripts/test/test_card_pass57_round13.py`
- Fault/Fix: Changed card swap redraw is guarded and visibility applied. GirlCompanions changedEvent called redraw unprotected. It now pcalls redraw, prints a safe skip line, and always calls applyCardVisibility after a card swap.
- TEST ONLY, 0 Studio Play frames.
