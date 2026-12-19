# Pass 60 round 02

- Test: `scripts/test/test_card_pass60_round02.py`
- Fault/Fix: Queued second find is promoted before the deferred page refresh draws. endReveal promotes the queued card before pendingPageRefresh calls refreshAllNow.
- TEST ONLY, 0 Studio Play frames.
