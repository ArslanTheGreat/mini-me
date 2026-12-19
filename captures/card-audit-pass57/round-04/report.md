# Pass 57 round 04

- Test: `scripts/test/test_card_pass57_round04.py`
- Fault/Fix: Chip visibility follows cinema and page. Chip visibility had separate assignments. Added syncRevealChip() that hides the chip under cinema or collection page; endReveal and announceCard call it.
- TEST ONLY, 0 Studio Play frames.
