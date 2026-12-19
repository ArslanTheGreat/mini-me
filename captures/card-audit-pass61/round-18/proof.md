# Card audit pass 61 round 18 (TEST ONLY)

- Test: `scripts/test/test_card_pass61_round18.py`
- Fault: the reveal guard still runs before closing talk and drawing the page.
- Fix: Reveal guard still returns before closeTalkPrompt and page draw.
- Fail-first: `captures/card-audit-pass61/fail-first.log` on clean base `4c9e1435b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix and after origin merge `b7c36906c`: `captures/card-audit-pass61/focused-merged.log`: `Ran 20 tests OK`.
- Commit: `1c3d92afa`; origin merge `b7c36906c` keeping both sides of `d9f534ebd`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
