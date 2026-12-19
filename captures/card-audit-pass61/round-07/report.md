# Pass 61 round 07

- Test: `scripts/test/test_card_pass61_round07.py`
- Fault/Fix: the family grid pins its computed column count so the reserved bar height is exact. layoutFilters pins filterLayout.FillDirectionMaxCells = cols before CellSize.
- TEST ONLY, 0 Studio Play frames.
