# Pass 61 round 13

- Test: `scripts/test/test_card_pass61_round13.py`
- Fault/Fix: touch end records the drag time and clears the tracked input cleanly. InputEnded stamps touchDragEndedAt when moved, then clears touchDragStart and touchDragInput.
- TEST ONLY, 0 Studio Play frames.
