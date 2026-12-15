# WHERE WE ARE - 2026-12-15

Day page with the detail: `docs/day/2026-12-15.md`.
Numbers source: `docs/ECONOMY-FINDING.md`.
Suite number: 1269 tests in this repo is the real one.
A green suite in another clone may not match; run `python3 -m unittest discover -s scripts/test` on current `main`.

**Our four built-but-unpushed items (wind sides, core chance, footsteps, stamina) were built after v678 and must be pushed on top of v678, not on top of v669, or we would write over Boofy's newer map work.**

## Live in the place at v678

- **v678 is live and published**, published by Boofy's side at 2026-12-15 17:11 UTC and checked in the published download: boot fix, working HUD panels, and three dead map items removed (25,930 -> 25,847 parts; enabled lights 509 -> 502).
- Boofy's v672 fixed the `UltimateBar` overlap; v674 gave all 28 placeholder girls real card art.
- Walk.
- Sprint.
- Walk backward with the walk clip played in reverse.
- Sidestep left and right.
- Foot dust on steps and landings.
- Swing the pickaxe at real seams.
- Break seams bare-handed: 4 hits, 5 Shards.
- The lean at v651 (walk 5, sprint 26) and mid-turn bank 7.6; the correction pass moves the lean to the clip's forward, gradual numbers.
- Sprint burst at speed 29 (burst 0.53).
- Heavier sprint wind: 32 streaks, speed 42-58, life 0.42-0.58 s, +4° FOV push that eases back.
- New landing mark: 5.34-stud indentation ring plus 16 pooled Slate chunks, 8 thrown per landing, all anchored, non-colliding, no query, faded to zero.
- Sprint arm overlay: extra 23-26° of shoulder swing, walk near baseline.
- Double jump: `HG_Jumps == 2`; v660 adds the 6-frame 65° hip tuck.
- Landing crater at v651: pool of 4 parts, never a hole; a 20-stud drop made crater 2, a normal hop made none. The correction pass must make it visible from the chase camera on the dark floor.
- Stair step lift of 0.18 studs. It hides foot clipping on steps; it does not read as a foot plant.
- Shop reads the pickaxe ladder: Stone Pickaxe 250 Shards + 20 Glimmer, cap 8; a real purchase took tier 1 to 2.
- Boofy's v650 HUD restored into nine scripts (`HudLayout`, `Shop`, `Outfitters`, `HudNotices`, `FieldBag`, `BagClient`, `HudClient`, `HudButtons`, `VillageSnipeHud`), each byte-identical to the v650 copy; no ours-after-v650 change, nothing to merge.
- maybe: ores pay fragments.

## Saved at v678

- v678 is the latest saved and published version (17:11 UTC, Boofy's side). Earlier v669 was a Studio autosave after our bridge went silent; it held the v650 HUD restore in nine scripts.
- The map sweep is Boofy's; his three v678 removals are recorded in `plans/MAP-SWEEP-BETA.md` and our verdicts are on `BOARD-BOOFY.md`.
- `Guidance` and `Config` on v669 were probable Master live edits, held un-synced pending his word.

## Open at v678

- Our bridge is still blocked: the bridge is up on Master's side, but the tunnel address changed; our side cannot reach Studio until Master gives the new address. Nothing is pushed, saved or play-proven until then.
- The repo/place check read 133 of 135 scripts at v669; no newer check here.
- Open question to Boofy on `BOARD-BOOFY.md`: are the two BETA doors (`Door_HollowLanterns`, `Door_LostMeridian`) present in v678, and did the door re-push survive his removals?

## Built, waiting for the place

- Wind sides, core chance (one core in three breaks; average 59.83 -> 23.28 Shards a seam), footsteps, and stamina were built after v678 and must be pushed on top of v678, not v669. They are not pushed or saved yet.

## Specs ready for the next pass

The order is in `plans/STATE-2026-12-14.md` under `Tomorrow`.

1. Restore v650 (`plans/RESTORE-V650.md`) - done in v669; kept in v678.
2. Wind sides (`plans/WIND-SIDES.md`) - built, not saved; must go on top of v678.
3. Core chance, one in three (`plans/CORE-CHANCE.md`) - ours now.
4. Footsteps (`plans/FOOTSTEPS.md`) - ours now.
5. Stamina (`plans/STAMINA.md`) - ours now.
6. Pickaxe three-hit combo and the pick label clamp (`plans/PICKAXE-VFX-BUILD.md`) - ours now.
7. First 30 seconds and first reward (`plans/FIRST-30-SECONDS.md`, `plans/FIRST-REWARD.md`) - ours now.
8. First minute (`plans/FIRST-MINUTE.md`) - ours now.
9. Parkour vault (`plans/PARKOUR-WIRING.md`) - ours now.
10. Climbing (`plans/CLIMB-CROUCH.md`) - ours now.
11. Crouch and prone (`plans/CLIMB-CROUCH.md`) - ours now.
12. Ultimates, Verdant first (`plans/ULTIMATES.md`) - ours now.
13. Geometry sweep, BETA only (`plans/GEOMETRY-SWEEP.md`, `plans/MAP-SWEEP-BETA.md`) - Boofy owns the list and removals; Master's word already given (Boofy 18:02 note); no deletes by us.
14. The ranked list below - unchanged; items 3-5 need Master's publish for a real save test.

## Known reds and skips (expected)

- **Backward-walk skip** (`test_backward_walk.BackwardWalk.test_the_real_code_handles_a_backward_vector`): `baseline/movement-v635` holds 0 of 6 files, so the test says the snapshot is missing and skips the v635 comparison.
- **Core-chance red** (`test_core_chance.CoreChanceGuard.test_the_real_tree_reads_core_chance_and_guaranteed_core`): `PhysicalMining.popCore` still drops a core on every break and never reads `Config.coreChance` or `guaranteedCore`; commit `b89cefd` must land in the repo. The test pins the real Config at one in three. The place needs the same check.

## Decided

- Master said "do what u think" on the economy: core chance switches to 1/3 (Fix A); step 1 pays 250 Shards + 20 Glimmer; daily base is 70 Shards plus a +10/day streak bonus capped +40.

## Waiting on Master

- Unpark chibis, card art or the mine, or send the new card images.
- Send the draw-call and triangle numbers from one minute with the phone performance overlay.
- Say publish, publish a test place, then say go for the rejoin save proof.
