# Pickaxe Feel Pass 81 proof notes (TEST ONLY)

- Goal: timing feel between the click, the swing and the hit in the pickaxe carry and juice lane.
- Fix commit: `310aba9d5`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (158916 B, sha256 `13ea046b2a4787cd`) and `PickaxeJuiceClient.luau` (185888 B, sha256 `8bf05def4037275d`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.020s FAILED (failures=17, errors=3)`.
- After fix: `Ran 20 tests in 0.025s OK`; focused pickaxe `Ran 1941 tests in 1.363s OK (skipped=227)`; movement with base `Ran 65 tests in 0.282s OK`; count mirror 9029.
- Logs: `logs/fail-first.log`, `logs/pass81.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
