# Pass 57 round 20

- Test: `scripts/test/test_card_pass57_round20.py`
- Fault/Fix: FindGround dead non-table ignore branch removed. solidGroundAt had an unreachable type(ignore) ~= table branch because every caller passes a table. Removed the branch and assign ignore directly.
- TEST ONLY, 0 Studio Play frames.
