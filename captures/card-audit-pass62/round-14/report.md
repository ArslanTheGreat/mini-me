# Pass 62 round 14

- Test: `scripts/test/test_card_pass62_round14.py`
- Fault/Fix: closePage mid reveal clears EdgeMenu but keeps reveal and returns one companion. closePage clears EdgeMenu without ending reveal; B return shows one companion after reveal.
- TEST ONLY, 0 Studio Play frames.
