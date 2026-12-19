# Card audit pass 57 round 04 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round04.py`
- Fault: Chip visibility follows cinema and page.
- Fix: Chip visibility had separate assignments. Added syncRevealChip() that hides the chip under cinema or collection page; endReveal and announceCard call it.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
