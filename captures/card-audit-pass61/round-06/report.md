# Pass 61 round 06

- Test: `scripts/test/test_card_pass61_round06.py`
- Fault/Fix: the tier grid pins its computed column count so narrow widths cannot add a row. layoutFilters pins tierLayout.FillDirectionMaxCells = tierCols before CellSize.
- TEST ONLY, 0 Studio Play frames.
