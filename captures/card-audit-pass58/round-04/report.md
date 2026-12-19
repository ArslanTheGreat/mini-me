# Pass 58 round 04

- Test: `scripts/test/test_card_pass58_round04.py`
- Fault/Fix: Found counter always uses the real roster total of 43. Met and total counts now run over the canonical roster list, so partial load still converts to x / 43 met.
- TEST ONLY, 0 Studio Play frames.
