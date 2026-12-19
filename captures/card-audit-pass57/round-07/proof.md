# Card audit pass 57 round 07 (TEST ONLY)

- Test: `scripts/test/test_card_pass57_round07.py`
- Fault: Pending chip hides under page and returns on close.
- Fix: Chip could sit over the collection page at Z39. syncRevealChip runs after page.Visible true/false in openPage and closePage so the chip waits under the page.
- Fail-first: `captures/card-audit-pass57/fail-first.log` on clean base `0ee7be9ea`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass57/focused.log`: `Ran 20 tests OK`.
- Commit: `714310680`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
