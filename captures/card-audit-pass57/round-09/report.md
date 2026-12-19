# Pass 57 round 09

- Test: `scripts/test/test_card_pass57_round09.py`
- Fault/Fix: Tap keeps pending reveal until girl data loads. A tap on an unknown/unloaded girl cleared pendingGirl and lost the reveal. playReveal returns false for missing girl; chip tap restores pendingGirl and keeps the chip visible.
- TEST ONLY, 0 Studio Play frames.
