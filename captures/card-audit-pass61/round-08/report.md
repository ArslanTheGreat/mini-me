# Pass 61 round 08

- Test: `scripts/test/test_card_pass61_round08.py`
- Fault/Fix: each rank cell keeps the 69 px label minimum and 44 px thumb height. Added FILTER_LABEL_MIN_W = 69 and the minimum tierCellW guard before tierRows.
- TEST ONLY, 0 Studio Play frames.
