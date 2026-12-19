# Pass 61 round 02

- Test: `scripts/test/test_card_pass61_round02.py`
- Fault/Fix: a met grid card claims one tap before party invoke and opens one detail. Met grid handler checks drag, then cooldown, then claimCardTap before PartyFn and releases after openDetail.
- TEST ONLY, 0 Studio Play frames.
