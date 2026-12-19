# Card audit pass 56 round 06 (TEST ONLY)

- Test: `scripts/test/test_card_pass56_round06.py`
- Fault: CardArt ART table comment names runtime CardArtIds override.
- Fix: CardArt.luau ART comment replaced stale end-of-build upload text with CardArtIds runtime override.
- Fail-first: `captures/card-audit-pass56/fail-first.log` on clean base `e65305133`: `Ran 20 tests FAILED (failures=20)`.
- Focused after fix: `captures/card-audit-pass56/focused.log`: `Ran 20 tests OK`.
- Commit: `a7db971a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
