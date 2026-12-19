# Pass 59 round 07

- Test: `scripts/test/test_card_pass59_round07.py`
- Fault/Fix: A cold-boot find waits for a real profile and never reads cards from a non-table profile. saved checks type(profile) ~= "table" and returns nil, Save after Save.profile and before profile.cards is read.
- TEST ONLY, 0 Studio Play frames.
