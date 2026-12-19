# Pickaxe Feel Pass 85 proof notes (TEST ONLY)

- Goal: harden pass 84 panel wrappers, number cleanup, spread placement and hitNumberPoints against real server rules.
- Fix commit: `157a7775b`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (204896 B, sha256 `67a617527a997e75`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.028s FAILED (failures=13, errors=7)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.030s OK`; focused pickaxe `Ran 2021 tests in 1.652s OK (skipped=227)`; movement with base `Ran 65 tests in 0.356s OK`.
- Count mirror 9289 before merge; 9289 final on the merged tree (origin NPC audit pass 49 and pass 49 docs kept both sides).
- Stale pass 84 tests refreshed for the stricter wrapper and safe-zone pins (`round08`, `round19`, and `captures/pickaxe-feel-pass84/gen_tests.py`).
