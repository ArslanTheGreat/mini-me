# Pass 60 round 14

- Test: `scripts/test/test_card_pass60_round14.py`
- Fault/Fix: B during a reveal does not replay or end the reveal. The B handler never calls playReveal, RevealEv, endReveal or writes HG_RevealCardOpen.
- TEST ONLY, 0 Studio Play frames.
