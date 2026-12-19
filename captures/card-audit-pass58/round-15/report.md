# Pass 58 round 15

- Test: `scripts/test/test_card_pass58_round15.py`
- Fault/Fix: An expired pending reveal is dropped and the queue advances. The tap handler logs a timed-out pending reveal, clears it, and promotes the next pendingAfter card.
- TEST ONLY, 0 Studio Play frames.
