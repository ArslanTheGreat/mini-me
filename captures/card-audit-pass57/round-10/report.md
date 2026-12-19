# Pass 57 round 10

- Test: `scripts/test/test_card_pass57_round10.py`
- Fault/Fix: CharacterRemoving clears trail and cancels stale respawn. CharacterRemoving hid cards only. It now increments spawnToken and clears smoothed so old card CFrames cannot trail from the previous character.
- TEST ONLY, 0 Studio Play frames.
