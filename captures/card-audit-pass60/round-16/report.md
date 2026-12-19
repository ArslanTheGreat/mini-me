# Pass 60 round 16

- Test: `scripts/test/test_card_pass60_round16.py`
- Fault/Fix: Companion party state drops ids whose girl is not in the fresh state. sanitizeState builds known from fresh girls and inserts a party id only when known[id] is true.
- TEST ONLY, 0 Studio Play frames.
