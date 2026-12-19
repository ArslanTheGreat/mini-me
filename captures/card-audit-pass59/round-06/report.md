# Pass 59 round 06

- Test: `scripts/test/test_card_pass59_round06.py`
- Fault/Fix: The reveal chip ignores hidden repeat or third taps after the reveal opens. Added if not revealChip.Visible then return end at the top of the chip Activated handler so hidden chip taps do nothing.
- TEST ONLY, 0 Studio Play frames.
