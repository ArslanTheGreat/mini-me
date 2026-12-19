# Card audit pass 58 round 08 (TEST ONLY)

- Test: `scripts/test/test_card_pass58_round08.py`
- Fault: Draw page clamps the scroll to the new content ends.
- Fix: After rebuilding Prism or Rough content, drawPageNow calls clampCollectionScroll so Prism is top and Rough bottom stays inside the canvas.
- Fail-first: `captures/card-audit-pass58/fail-first.log` on clean base `d5ae7c61b`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass58/focused.log`: `Ran 20 tests OK`.
- Commit: `40b77dee4`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
