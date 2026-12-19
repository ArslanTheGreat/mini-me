# Pickaxe Feel Pass 89 proof notes (TEST ONLY)

- Goal: two-slot seam recycling across more than two seams, bad stage data clamp or fallback, seam cache pruning over a long session, no parts per hit, and reset to INTACT mid-look clearing.
- No server fault found; `PhysicalMining.luau` untouched and BETA/map identical. Server writes `Stage`, `DamageStage`, `StageName` before Impact; client handles missing, wrong type, float, unknown name, jumps and backwards values.
- Fix commit: `4853381b1`. `PickaxeJuice.luau` untouched (sha256 `3a55f902f32f` prefix `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (224284 B, sha256 `45a2d9a54b15dadd`) are byte-identical. 0 Studio Play frames, no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.032s FAILED (failures=10, errors=10)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.031s OK`; focused pickaxe `Ran 2101 tests in 1.887s OK (skipped=227)`; movement `Ran 65 tests in 0.236s OK (skipped=1)`.
- Count mirror 9509 before merge; 9509 final on the merged tree (origin card audit pass 52 and map audit pass 51 kept both sides).
