# SAVE ACK - every save the repo records

One row per place save. `scripts/day_page.py` reads this table, and the day page must name the
newest version here or `scripts/test/test_day_page.py` fails and names both numbers. A pass that
saves a place adds its row in the same push, then runs `python3 scripts/day_page.py --write`.

A save with no repo hash keeps `-` in the commit cell, and the row says in words where the record
came from. Never invent a hash to fill the cell.

| date | place | version | commit | gate | what changed |
| --- | --- | --- | --- | --- | --- |
| 2026-12-15 | BETA | v683 | - | saved under lock by PARTNER (Buffy); save confirmed 21:38 UTC; not published | four `HG_Cast` townsfolk restored from the v674 backup that v678 had removed: Sela Rook, Bram Oakes, Mira Vell and Tarn Ash, each 8 parts, original orientation, exact v674 TalkPrompt and name tag, feet on the ground. Fresh Play proof: both runtime doors built in `Workspace.HG_TravelDoors` at `(4022, 0.6, 802)` -> `107283362385679` and `(4022, 0.6, 816)` -> `86033568702773`, both Travel prompts enabled, 0 script errors in 292 console lines. Saved at 21:01 UTC, confirmed 21:38 UTC; Roblox reports latest saved version 683 and `isPublished: false`; published stays 681. Proof frames in `captures/cast-restore-*.png` |
| 2026-12-15 | BETA | v678 | - | published by Boofy's side at 17:11 UTC; checked in the published download | boot fix, working HUD panels, and three dead map items removed: old Workspace.Props, one orphan giant crown, and two stray figurines. Parts 25,930 -> 25,847; enabled lights 509 -> 502. Before/after pictures and numbers are in Boofy's audit report. Also includes v672 UltimateBar overlap fix and v674 real card art for all 28 placeholder girls. Version fact: the open cloud BETA window reports PlaceVersion 674; Boofy's board says v678 went live. Master says treat the open window as the latest and add to it without removing anything. Our four built-but-unpushed items (wind sides, core chance, footsteps, stamina) go on top of the open window as separate scripts that do not overlap Boofy's files |
| 2026-12-15 | BETA | v669 | - | Studio autosave after the bridge went silent; not a build-chat save; no save gate | Boofy's v650 HUD restored into nine scripts (HudLayout, Shop, Outfitters, HudNotices, FieldBag, BagClient, HudClient, HudButtons, VillageSnipeHud), each byte-identical to the v650 copy. There was no ours-after-v650 change in those files, so there was nothing to merge. Guidance and Config were not written by the build chat: probable Master live edits, held un-synced pending his word. No Play proof for the restored HUD yet |
| 2026-12-15 | BETA | v668 | - | Studio autosave after the bridge went silent; not a build-chat save; no save gate | Studio autosave in the restore window; no separate content note. The v650 HUD restore is recorded in the earlier autosave row |
| 2026-12-15 | BETA | v667 | - | Studio autosave after the bridge went silent; not a build-chat save; no save gate | Studio autosave in the restore window; no separate content note. The v650 HUD restore is recorded in the earlier autosave row |
| 2026-12-15 | BETA | v666 | - | saved in the build chat | the heavier sprint wind (32 streaks, speed 42-58, life 0.42-0.58 s, +4° field-of-view push that eases back), the new landing mark (5.34-stud indentation ring plus 16 pooled Slate chunks, 8 thrown per landing, all anchored, non-colliding, no query, faded to zero) and the sprint arm overlay (extra 23-26° of shoulder swing, walk near baseline). Proof numbers: 32 streaks, speed 42-58, life 0.42-0.58 s, +4° FOV, 5.34-stud ring, 16 chunks, 8 per landing, 23-26° extra swing. Build-chat commit `9695ad5`. **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-15 | BETA | v662 | - | saved in the build chat | the first sprint wind: 10 side streaks and one whoosh on the sprint rising edge, gone under 0.5 s, 0 live particles at 0.6 s. Proof numbers: `HG_StreakCount == 10`, `HG_WindBursts == 1`, `HG_MoveWalkSpeed == 26`. Build-chat commit `9695ad5`. **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-15 | BETA | v660 | - | saved in the build chat | the double-jump tuck: a 6-frame 65° hip tuck over the air-jump, cancels on landing, no camera write. Proof numbers: `HG_Jumps == 2` at the tuck peak and the normal pose after landing. Build-chat commit `9695ad5`. **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-15 | BETA | v651 | - | SAVE ACK | the lean and sprint burst, the mid-turn bank, the double jump, the landing crater (pool of 4, never a hole), the step lift, bare-hand mining, and the shop reading the ladder. Proof numbers: walk lean 5, sprint lean 26, burst speed 29 with burst 0.53, turn bank 7.6, `HG_Jumps == 2`, a 20-stud drop made crater 2 with 4 parts, a normal hop made none, a bare-hand break paid 255 Shards and 20 Glimmer, and a real purchase at 250 Shards + 20 Glimmer took tier 1 to 2. Gate `SAVE ACK`, diff `SAFE`, 25,930 parts before and after. It was saved in the build chat, not on GitHub - no repo hash exists |
| 2026-12-15 | BETA | v638 | - | saved in the build chat | pick-hit pooling: the mining hit parts now come from a fixed pool, so a hit reuses parts instead of making and destroying 9 parts (4 to 5 chips and 4 dust motes; old path at `PhysicalMining.luau` 199-260). **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-15 | BETA | v635 | - | saved in the build chat; `SAVE ACK - nothing removed` | the backward-walk fix in `client/MovePoseRunner.luau`: the turn now measures input against camera forward, and `walkReverse` plays `WalkAnim` at -1.24 on backward input. Diff all zeros (`added 0 removed 0 moved 0 resized 0`). **Master confirmed movement as the locked baseline** (`docs/BASELINE-MOVEMENT.md`, build-chat commit `d76e238`; turn commit `4f8732d`). **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-14 | BETA | v634 | - | saved in the build chat; `SAVE ACK - nothing removed` | the turn fix: `client/MovePoseRunner.luau:518` sets `turnAlign.RigidityEnabled = true`. Cause recorded: the soft constraint reached about 23% of the turn it was asked for, so the body lagged up to 180° and then reversed. After: 360° in 2.02 s, 0 reversals. Diff read `added 0 removed 0 moved 0 resized 0`. **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-14 | BETA | v633 | - | saved in the build chat; `SAVE ACK - nothing removed` | foot dust (`client/FootDust.luau`, one pooled emitter, step puffs 2/s walk and 3/s sprint, landing cloud sized by fall height and capped at 8 studs, grass step sound) plus the two lint fixes to `Locomotion` and `DebugProbe`. Diff read `added 0 removed 0 moved 0 resized 0`. **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-14 | BETA | v627 | - | saved in the build chat after the clean-up; the guard is 6 of 6 | `HGReadout` retired and its readout column is gone. **Local build chat, not on GitHub:** the save is in `5649fd3`, which this repo does not hold, so no repo hash exists and the row keeps `-` |
| 2026-12-14 | BETA | v618 | - | not recorded | the owner's order names this save and **this repo holds no note of what it changed**, so the row does not say. **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-14 | BETA | v610 | - | saved in the build chat after the clean-up | the two stale copies of `MovePoseRunner` and `Locomotion` are gone, so the walk animation plays again. **Local build chat, not on GitHub** - no repo hash exists |
| 2026-12-13 | BETA | v442 | `e5e010f` | saved, nothing removed | the blocky body is in the place and proven on the spawn deck; four p171 pictures in `captures/p161` |
| 2026-12-13 | BETA | v439 | - | 123 of 123 at v435 | the studio chat's save after the gate; the owner's word is the record and no repo hash holds this save |
| 2026-12-13 | BETA | v435 | `a0c95b3` | 123 of 123 | the first save after the full deploy gate: the air and 37 crowns are in the place |
| 2026-12-13 | Hollow Lanterns W02 | v41 | `e685df8` | pass 153 | six ore nodes reachable, the same 4-stud creature rule |
| 2026-12-13 | Lost Meridian W03 | v42 | `e685df8` | pass 153 | the same ore reach and the same 4-stud rule, proved in Play |

## Earlier autosave: two scripts the build chat did not write

- `Guidance`: probable Master live edit, held un-synced pending his word; sets the first-minute guide steps, reward and seam marker.
- `Config`: probable Master live edit, held un-synced pending his word; holds the shared balance numbers and settings.

## v666 against the standing rules

- **Crater rule:** holds on the record. The landing mark is a ring and chunks, not a hole; all anchored, non-colliding, no query; the record names no floor part moved or destroyed.
- **Feel-pass limits:** holds. Walk 18 and sprint 26 stay; burst and turn are not named as changed; the +4° FOV push is not camera roll.

## Waiting, not saved

- **Core-chance fix** (commit `b89cefd`): one core in three breaks; average 59.83 → 23.28 Shards a seam. Not in the place yet; needs the next save window.
- **Four built-but-unpushed items:** wind sides, core chance, footsteps and stamina go on top of the open cloud BETA window as separate scripts that do not overlap Boofy's files.
