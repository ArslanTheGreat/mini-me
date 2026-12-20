# Pickaxe Feel Pass 105 notes (TEST ONLY)

Fix commit `970a3d6a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

- Target 1: proof in `docs/PICKAXE-FEEL-PASS105.md`; all five borrowed meshes missing at once report each of eight tier keys once (8 total), repeat adds 0, one carry state and visible part fallback, no ghost pickaxe and no drop, swap back to real is quiet. Protected `Pickaxe.build` per-build `[Pick]` line reported only.
- Target 2: report only; exact live ladder step rises for Shards, exp, gap, swings/sec, speed column, pick level 1..8 and TOOL power flag; plain numbers say top jumps crystal -> obsidian +12000 and obsidian -> uranium +27000 Shards, price 2.29x-2.60x vs break speed 1.03x-1.04x, TOOL flag jumps once at wood -> stone. No ladder edit.
- Target 3: proof only; protected `PickaxeClip` pattern down, left, right and Juice direction rows stage 1/2/3 stay intact on the fallback tier key; arc weight still applies; Juice has no `MeshPart` word.
- Target 4: local Juice adds `tierArcFor` and inverts `tierPitchFor` from live ladder `trailWidth`; all eight pitches 1.08000 to 0.96000 differ by 0.01714 per step, arc weights 1.00000 to 1.20000 differ by 0.02857 per step; top tiers lower pitch and bigger arc; no neighbouring tiers sound the same.
- Checks: fail-first 20 failures; after fix 20 OK; focused pickaxe 2421 tests 195 failures 56 errors skipped 227 (2401 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 failures all outside-lane PhysicalMining parity; parser 3 skipped; full count 10555.
- 20 source SVG mockups under `frames/`, `LOOK-CHECK.md`, `logs/`, `fix.patch`. Source mockups, not live Studio Play.
