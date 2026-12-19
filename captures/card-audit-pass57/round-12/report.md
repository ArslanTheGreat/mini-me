# Pass 57 round 12

- Test: `scripts/test/test_card_pass57_round12.py`
- Fault/Fix: Newer respawn blocks stale callback. An older delayed CharacterAdded callback could redraw after a new spawn. The callback returns when token ~= spawnToken before refresh.
- TEST ONLY, 0 Studio Play frames.
