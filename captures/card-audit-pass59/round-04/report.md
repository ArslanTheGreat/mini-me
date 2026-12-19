# Pass 59 round 04

- Test: `scripts/test/test_card_pass59_round04.py`
- Fault/Fix: A repeat find pays no Shards and no Glimmer. Cards.meet returns true at the duplicate guard before setting met, printing, awarding, pushing or persisting, so a repeat find pays nothing.
- TEST ONLY, 0 Studio Play frames.
