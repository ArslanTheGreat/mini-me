# Pass 57 round 02

- Test: `scripts/test/test_card_pass57_round02.py`
- Fault/Fix: Duplicate pending reveal is ignored once. A repeated Reveal for an already queued girl appended duplicates. Queue insertion checks table.find and same-front reveals refresh the existing chip only.
- TEST ONLY, 0 Studio Play frames.
