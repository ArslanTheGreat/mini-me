# WHERE WE ARE - 2026-12-15

Day page with the detail: `docs/day/2026-12-15.md`.
Numbers source: `docs/ECONOMY-FINDING.md`.
Suite number: 1255 tests in this repo is the real one.
A green suite in another clone may not match; run `python3 -m unittest discover -s scripts/test` on current `main`.

## Live in the place at v651

- Walk.
- Sprint.
- Walk backward with the walk clip played in reverse.
- Sidestep left and right.
- Foot dust on steps and landings.
- Swing the pickaxe at real seams.
- Break seams bare-handed: 4 hits, 5 Shards.
- The lean at v651 (walk 5, sprint 26) and mid-turn bank 7.6; the correction pass moves the lean to the clip's forward, gradual numbers.
- Sprint burst at speed 29 (burst 0.53).
- Double jump: `HG_Jumps == 2`.
- Landing crater at v651: pool of 4 parts, never a hole; a 20-stud drop made crater 2, a normal hop made none. The correction pass must make it visible from the chase camera on the dark floor.
- Stair step lift of 0.18 studs. It hides foot clipping on steps; it does not read as a foot plant.
- Shop reads the pickaxe ladder: Stone Pickaxe 250 Shards + 20 Glimmer, cap 8; a real purchase took tier 1 to 2.
- maybe: ores pay fragments.

## Running now

- **v651 correction pass (Master waiting):** camera steady (no per-frame roll/pitch), lean forward and gradual at the clip's numbers (walk 3°, sprint 8°; ease in 0.30 s, out 0.35 s), crater visible from the chase camera on the dark floor. Not saved yet.

## Built, waiting for the place

- Core-chance fix (commit `b89cefd`): one core in three breaks; average 59.83 → 23.28 Shards a seam. Not saved yet; needs the next save window.

## Specs ready for the next pass

- Double-jump move (`plans/DOUBLE-JUMP-MOVE.md`): 6-frame 65° hip tuck over the air-jump, cancels on landing, no camera write; proof frame at the peak with `HG_Jumps == 2` and normal pose after landing.
- Sprint wind (`plans/SPRINT-WIND.md`): 10 side streaks from 2 emitters (2 draw calls) + one whoosh on the sprint rising edge, gone under 0.5 s; proof frame at ~0.1 s with `HG_StreakCount == 10` and 0 live particles at 0.6 s.

## Known reds (expected)

- **Core-chance red** (`test_core_chance.CoreChanceGuard.test_the_real_tree_reads_core_chance_and_guaranteed_core`): needs commit `b89cefd` saved and in the repo; stays red until the core drop path reads `coreChance` and `guaranteedCore`.

## Decided

- Master said "do what u think" on the economy: core chance switches to 1/3 (Fix A); step 1 pays 50 Shards + 20 Glimmer; daily base is 70 Shards plus a +10/day streak bonus capped +40.

## Waiting on Master

- Unpark chibis, card art or the mine, or send the new card images.
- Send the draw-call and triangle numbers from one minute with the phone performance overlay.
- Say publish, publish a test place, then say go for the rejoin save proof.
