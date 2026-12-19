# Pass 58 round 16

- Test: `scripts/test/test_card_pass58_round16.py`
- Fault/Fix: A new reveal clears an expired pending front first. announceCard clears an expired pending girl and stamp before claiming the chip, so a fresh reveal is not stuck behind dead data.
- TEST ONLY, 0 Studio Play frames.
