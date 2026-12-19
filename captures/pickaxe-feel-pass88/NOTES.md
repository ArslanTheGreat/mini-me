# Pickaxe Feel Pass 88 proof notes (TEST ONLY)

- Goal: seam stage cues track Stage, DamageStage and StageName; collapse/reset/respawn clear old stage cues; two seam faces keep separate state; one sound per click.
- Server order read only from `PhysicalMining.luau`: `STAGES = { "INTACT", "CRACKED", "CHIPPED", "BROKEN" }`; `seam:SetAttribute("Stage", stage)`, `DamageStage`, then `StageName` are written before `Impact`. Stage 0 is fresh, 1 CRACKED, 2 CHIPPED, 3 BROKEN. No server fault found; server untouched.
- Fix commit: `eb216702c`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (219463 B, sha256 `30f7492d10bf0821`) are byte-identical. Server `PhysicalMining.luau` untouched and BETA/map identical. 0 Studio Play frames, no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.029s FAILED (failures=17, errors=3)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.034s OK`; focused pickaxe `Ran 2081 tests in 2.884s OK (skipped=227)`; movement `Ran 65 tests in 0.365s OK (skipped=1)`.
- Count mirror 9449 before merge; 9449 final on the merged tree (origin NPC audit pass 50 kept both sides).
