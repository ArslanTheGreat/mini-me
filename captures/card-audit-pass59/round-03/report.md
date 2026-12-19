# Pass 59 round 03

- Test: `scripts/test/test_card_pass59_round03.py`
- Fault/Fix: A first find pays 3 Glimmer through the Wallet once. Added FIRST_FIND_GLIMMER = 3 and Wallet.add(player, "glimmer", FIRST_FIND_GLIMMER, source) inside awardFirstFind.
- TEST ONLY, 0 Studio Play frames.
