# Pass 60 round 13

- Test: `scripts/test/test_card_pass60_round13.py`
- Fault/Fix: B during a reveal flips cardsOn while overlayOpen keeps cards hidden under the reveal. cardsOn toggles during reveal and cardsVisible/applyCardVisibility still use cardsOn and not overlayOpen().
- TEST ONLY, 0 Studio Play frames.
