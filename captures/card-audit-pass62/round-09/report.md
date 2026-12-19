# Pass 62 round 09

- Test: `scripts/test/test_card_pass62_round09.py`
- Fault/Fix: enforceSingleCards keeps one companion per id and slot and destroys orphans. Added enforceSingleCards dedupe and orphan BasePart cleanup in rebuildCards/redraw.
- TEST ONLY, 0 Studio Play frames.
