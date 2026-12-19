# Pass 57 round 15

- Test: `scripts/test/test_card_pass57_round15.py`
- Fault/Fix: Cold boot verifies remote classes. waitForRemotes checked child names only. It now requires State/SetParty RemoteFunction and Changed/Reveal RemoteEvent via functionOk/eventOk before returning the folder.
- TEST ONLY, 0 Studio Play frames.
