# Pass 58 round 17

- Test: `scripts/test/test_card_pass58_round17.py`
- Fault/Fix: Party swap during an open reveal defers the page refresh. refreshAllNow now returns early under a visible cinema and sets pendingPageRefresh instead of rebuilding the hidden page.
- TEST ONLY, 0 Studio Play frames.
