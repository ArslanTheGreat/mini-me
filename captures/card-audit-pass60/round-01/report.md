# Pass 60 round 01

- Test: `scripts/test/test_card_pass60_round01.py`
- Fault/Fix: Ending a reveal promotes a second find queued behind the first. Added the pendingAfter promotion block in endReveal before the deferred page refresh flush.
- TEST ONLY, 0 Studio Play frames.
