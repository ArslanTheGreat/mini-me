# Pass 60 round 03

- Test: `scripts/test/test_card_pass60_round03.py`
- Fault/Fix: A second find tapped during a reveal keeps the first girl and is queued once. announceCard keeps the first pending girl, dedupes the queue and the hidden chip tap stays guarded.
- TEST ONLY, 0 Studio Play frames.
