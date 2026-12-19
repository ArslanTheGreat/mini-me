# Pass 57 round 19

- Test: `scripts/test/test_card_pass57_round19.py`
- Fault/Fix: FindGround seam recheck ignores own ledge. The seam recheck passed {} so the newly added ledge was always found and the still nothing label unreachable. Recheck now ignores { folder } so both labels can occur.
- TEST ONLY, 0 Studio Play frames.
