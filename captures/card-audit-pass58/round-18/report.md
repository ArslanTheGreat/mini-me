# Pass 58 round 18

- Test: `scripts/test/test_card_pass58_round18.py`
- Fault/Fix: Ending the reveal flushes the deferred refresh. endReveal clears the cinema, runs sync and then flushes pendingPageRefresh through refreshAllNow; ChangedEv still stores the fresh party state first.
- TEST ONLY, 0 Studio Play frames.
