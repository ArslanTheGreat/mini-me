# Pass 61 round 14

- Test: `scripts/test/test_card_pass61_round14.py`
- Fault/Fix: all three card tap handlers block both active drags and release cooldown. All three card handlers check touchDragMoved then touchDragCooldown before any tap path.
- TEST ONLY, 0 Studio Play frames.
