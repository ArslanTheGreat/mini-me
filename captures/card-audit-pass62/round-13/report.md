# Pass 62 round 13

- Test: `scripts/test/test_card_pass62_round13.py`
- Fault/Fix: B during a reveal toggles cardsOn but stays hidden until reveal closes. B during reveal toggles cardsOn, hides under overlay, RenderStepped enables after reveal.
- TEST ONLY, 0 Studio Play frames.
