# Pass 61 round 04

- Test: `scripts/test/test_card_pass61_round04.py`
- Fault/Fix: a party edge card also claims one tap and releases after detail. Party edge handler checks drag, cooldown and claimCardTap before PartyFn and releases after openDetail.
- TEST ONLY, 0 Studio Play frames.
