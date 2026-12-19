# Pickaxe Feel Pass 87 proof notes (TEST ONLY)

- Goal: one click draws one hit look in the right order for plain, breaking, ore and break-with-drop hits, including same-frame and reordered delivery.
- Event map read from `projects/hidden-gems-beta/src/server/PhysicalMining.luau` and `PickaxeJuiceClient.luau` (read only, server not changed):
  (a) plain seam hit: server writes `MineStr`, `LastHitPoints`, `Stage`, `DamageStage`, `StageName`, then fires `MineLifeRemotes.Impact(face, tier, trail, false)` once.
  (b) breaking hit: the same `Impact(..., false)` fires first; then `collapse`, `breakSound`, `popCore` and `Impact(..., true)` fire for the same click.
  (c) ore hit: one `Impact(face, "ore", hitColour, false)`; no break event.
  (d) break with ore drop: `Impact(..., false)`, then `CorePop` for the banner, then `Impact(..., true)` for the same click; `CorePop` carries no hit look.
- Fix commit: `0b1ac7e8b`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (209818 B, sha256 `e23dc37a2af357bf`) are byte-identical. Server `PhysicalMining.luau` untouched and BETA/map identical. 0 Studio Play frames, no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.038s FAILED (failures=16, errors=4)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.040s OK`; focused pickaxe `Ran 2061 tests in 1.950s OK (skipped=227)`; movement `Ran 65 tests in 0.215s OK (skipped=1)`.
- Count mirror 9409 before merge; 9409 final on the merged tree (origin card audit pass 51 and map audit pass 50 kept both sides).
