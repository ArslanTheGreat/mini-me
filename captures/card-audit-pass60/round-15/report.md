# Pass 60 round 15

- Test: `scripts/test/test_card_pass60_round15.py`
- Fault/Fix: Talk box and other non-reveal overlays still block the B toggle. revealOverlayOpen ignores talkFlagOpen/EdgeMenu, so talk boxes still return before cardsOn toggles.
- TEST ONLY, 0 Studio Play frames.
