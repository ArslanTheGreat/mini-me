# Pass 58 round 09

- Test: `scripts/test/test_card_pass58_round09.py`
- Fault/Fix: Scroll helpers reset both axes and clamp finite ends. Added scrollTopForFilter and clampCollectionScroll with NaN and infinity guards and CardArt.scrollClamp.
- TEST ONLY, 0 Studio Play frames.
