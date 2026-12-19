# Pickaxe Feel Pass 86 proof notes (TEST ONLY)

- Goal: check the ScreenGui layers the juice draws on, their order against Boofy layers, quiet behavior when hidden or disabled, and pool reuse across respawns and a long session.
- Fix commit: `c6f5bb8f6`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (207583 B, sha256 `126193fc01a3a254`) are byte-identical. 0 Studio Play frames, no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.031s FAILED (failures=11, errors=9)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.026s OK`; focused pickaxe `Ran 2041 tests in 1.569s OK (skipped=227)`; movement `Ran 65 tests in 0.274s OK (skipped=1)`.
- Count mirror 9349 before merge; 9349 final on the merged tree (origin NPC pass 49, card pass 50 and map pass 49 kept both sides).
