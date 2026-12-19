# Pass 57 round 14

- Test: `scripts/test/test_card_pass57_round14.py`
- Fault/Fix: GirlCardRemotes folder parented after all five remotes. GirlCards.start parented the folder before creating remotes, so a cold client could see a partial folder. folder.Parent now runs after Changed exists.
- TEST ONLY, 0 Studio Play frames.
