# Pass 57 round 16

- Test: `scripts/test/test_card_pass57_round16.py`
- Fault/Fix: Same party swap is a no-op. Cards.setParty pushed and saved even when the cleaned party equalled the current party. It normalizes s.party, compares order and count, and returns true with no push/persist when identical.
- TEST ONLY, 0 Studio Play frames.
