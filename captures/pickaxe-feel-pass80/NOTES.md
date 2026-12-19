# Pickaxe Feel Pass 80 proof notes (TEST ONLY)

- Goal: every pickaxe tier in the feel and juice code. Tier ids read from `Shared/PickaxeLadder`: wood, stone, copper, iron, gold, crystal, obsidian, uranium.
- Fix commit: `b66be46fc`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (157608 B, sha256 `2fc08be6afca1b95`) and `PickaxeJuiceClient.luau` (182205 B, sha256 `a6e1f9ea70ff1a66`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.025s FAILED (failures=16, errors=2)`.
- After fix: `Ran 20 tests in 0.019s OK`; focused pickaxe `Ran 1921 tests in 1.181s OK (skipped=227)`; movement with base `Ran 65 tests in 0.266s OK`; count mirror 8989.
- Logs: `logs/fail-first.log`, `logs/pass80.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
