# Pass 60 round 09

- Test: `scripts/test/test_card_pass60_round09.py`
- Fault/Fix: drawPageNow exposes the visible filtered met and total counts. drawPageNow sets FilteredMet, FilteredTotal, TierFilter and FamilyFilter attributes after the filtered count loop.
- TEST ONLY, 0 Studio Play frames.
