# Pickaxe Feel Pass 76 proof notes (TEST ONLY)

- Goal: guard the pass 75 carry blend at state, axis, clearance, grip and shoulder-wake extremes; exact head-up lift so normalising cannot drop Y under 0.86; early swing cancel handback; slash total-life and token guards; release cancels the hit frame tween.
- Fix commit: `07dab79ad` (tests in the same commit). No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.040s FAILED (failures=18, errors=2)`.
- After fix: `Ran 20 tests in 0.036s OK`; focused pickaxe `Ran 1841 tests in 1.565s OK (skipped=227)`; movement with base `Ran 65 tests in 0.421s OK`; count mirror 8749 (final merged tree 8809).
- Logs: `logs/fail-first.log`, `logs/pass76-current.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
