# Pass 60 round 12

- Test: `scripts/test/test_card_pass60_round12.py`
- Fault/Fix: The B key guard allows a reveal toggle but still blocks other overlays. Changed the B guard to overlayOpen() and not revealOverlayOpen() before cardsOn toggles.
- TEST ONLY, 0 Studio Play frames.
