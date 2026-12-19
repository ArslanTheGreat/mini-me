# Pass 58 round 14

- Test: `scripts/test/test_card_pass58_round14.py`
- Fault/Fix: Tap clears the timer on a real start or expires an old pending card. Chip tap now clears pendingSince on a successful playReveal and runs pendingExpired after restoring a false start.
- TEST ONLY, 0 Studio Play frames.
