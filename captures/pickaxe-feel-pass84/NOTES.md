# Pickaxe Feel Pass 84 proof notes (TEST ONLY)

- Goal: hit number value per tier and swing, stacking and cleanup, feedback strength per swing, and hit number sizing and placement on phone and desktop.
- Fix commit: `da1a99813`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (162475 B, sha256 `e0e403c4e56705da`). BETA and map copies of `PickaxeJuiceClient.luau` (200436 B, sha256 `5341e55afe41b158`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.060s FAILED (failures=14, errors=6)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 2001 tests in 1.880s OK (skipped=227)`; movement with base `Ran 65 tests in 0.314s OK`.
- Count mirror 9249 before merge; 9249 final on the merged tree (origin map audit pass 48 and card audit pass 49 kept both sides).
- 24 source SVG mockups with `frame.svg` and `note.md` each, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play.
