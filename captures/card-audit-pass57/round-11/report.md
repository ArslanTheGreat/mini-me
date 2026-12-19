# Pass 57 round 11

- Test: `scripts/test/test_card_pass57_round11.py`
- Fault/Fix: CharacterAdded clears trail before the respawn wait. CharacterAdded waited 0.6 s before clearing smoothed, letting cards fly across the map. It now captures spawnToken and clears smoothed before task.wait(0.6).
- TEST ONLY, 0 Studio Play frames.
