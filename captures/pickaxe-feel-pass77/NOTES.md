# Pickaxe Feel Pass 77 proof notes (TEST ONLY)

- Goal: swing arc direction, start and end alignment with the pick head, full fade with no gray ghost, faster repeated swings and token under overlap; impact bar and flash timing on seam and ore hits, break cue stronger; carry unequip and re-equip, mid-jump add, spawn and respawn with tool in hand; cancel and edge cases (release click, stun, unequip, respawn from idle and while moving; rapid click spam; bare hand or empty swing).
- Fix commit: `4cb291eea`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`). BETA and map copies of `PickaxeCarry.luau` (152710 B, sha256 `75bdad9efafb44ae`) and `PickaxeJuiceClient.luau` (176014 B, sha256 `ec48a33afff5e71c`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.019s FAILED (failures=18, errors=2)`.
- After fix: `Ran 20 tests in 0.018s OK`; focused pickaxe `Ran 1861 tests in 1.056s OK (skipped=227)`; movement with base `Ran 65 tests in 0.252s OK`; count mirror 8849 (final merged tree 8889).
- Logs: `logs/fail-first.log`, `logs/pass77.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
