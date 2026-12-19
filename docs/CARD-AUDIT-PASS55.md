# Card audit pass 55 - 20 fresh fail-first find plinth, ground slab and unlock marker rounds (TEST ONLY)

Pass 55 follows card audit pass 54 (`24eb0380c`) and keeps earlier passes intact. Main was checked at `24eb0380c`; no pass 55 artifacts existed. Twenty fresh fail-first rounds check the find plinth builder in `GirlCards.luau`, the shared `FindTruth.luau` and `FindGround.luau` builders, all 23 ground spots and six Great Tree stops, the 14-stud unlock glow and the Cutting row at z=758. Fix/tests commit `d59e43b3f`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Faults found and fixed

1. **Find ground slabs rose 0.1 above the floor and overlapped the plinth base.** In `GirlCards.makeFind` the 8 x 1.4 x 8 slab was centered at `pos.y - 0.6`, so its top sat at `pos.y + 0.1` while the plinth bottom was at `pos.y`. Fix in both BETA and map `GirlCards.luau`: `FIND_GROUND_SIZE = 2.8`, `FIND_GROUND_LIFT = 0.7`, slab top flush at `pos.y`. The plinth uses named `FIND_PLINTH_SIZE = 2.6`, `FIND_PLINTH_LIFT = 0.2`, `FIND_PLINTH_HEIGHT = 0.4` and stays bottom at `pos.y`, top `pos.y + 0.4`.
2. **The 8 x 8 ground slab collided with PortalPillar at Pippa and Tove.** The `PortalPillar` at `(4140, 9, 753)` is `3.6 x 20 x 3.6` and reached into the Pippa `(4136, 0, 758)` and Tove `(4141, 0, 758)` 8-stud slabs. Fix: trim the slab to 2.8 studs. The slab now clears all non-floor, non-patch map solids at all 23 ground spots and no longer overlaps adjacent slabs on 5-stud spacing.
3. **Crest glow stopped at 7 studs while unlock happens at 14.** `MEET_RADIUS = 14` in `GirlCards.luau`, but the crest `PointLight.Range` was 7, giving only 6.58 studs horizontal on the floor at the crest height 2.4. Fix: `FIND_LIGHT_RANGE = math.sqrt(MEET_RADIUS^2 + FIND_CREST_LIFT^2)` (14.204), so the floor glow reaches 14.0 studs. Crest offset is named `FIND_CREST_LIFT = 2.4` (world y `pos.y + 2.4`) and label offset `FIND_LABEL_LIFT = 3.4`.
4. **FindTruth duplicated the old ground and glow.** In both `FindTruth.luau` copies: `Truth step` was 7.5 wide centered at `pos.y - 0.5` (top `pos.y + 0.2`, would hit PortalPillar), the crest light was 7, and step/plinth/gem lacked explicit `CanTouch = false`. Fix: 2.8 step flush at `pos.y`, shared plinth/crest constants, light range matching 14, `CanTouch = false` on all three parts, and an idempotent `started` guard. The dead `table.insert(folder:GetChildren(), gem)` line was removed.
5. **FindGround step and lips sat 0.2 above the base.** In both `FindGround.luau` copies: `Find step` center moved to `p.y - 0.7` (1.4 high, top `p.y`) and `Find lip` center to `p.y - 0.5` (1.0 high, top `p.y`). It still runs before `GirlCards` and adds 0 parts when there are no `Find ` parts at boot.
6. **Cutting row clearance confirmed.** At z=758 the five Cutting spots are 5.9 studs from the bench center line; the 2.8 slab leaves 2.9 studs clear of the bench plinth (`4148,764`, half 2.6 x 1.7). From the bench approach `(4148, 3, 760)` all five girls are inside the 14-stud meet radius (12.53 for Pippa to 8.77 for June), and the slabs clear the bench and PortalPillar.

## Spots and marker checked

- **All 23 ground spots** in `Roster.placed()`: street 11, plaza 7, Cutting 5. The plinth bottom and ground slab top both sit at each spot's real `pos.y` (map floor 0.00 to 0.03), so there is no 0.1 or larger float or sink; the rim is 0.1 around the 2.6 plinth. All slabs clear map solids after the trim.
- **Six Great Tree route stops** at y=23.0, 23.0, 23.0, 33.8, 33.6, 40.4 use the same named plinth/crest offsets on their valid route surfaces from pass 54.
- **Unlock marker:** plinth center `pos.y + 0.2`, crest `pos.y + 2.4`, label above the crest at +3.4, PointLight range 14.204 giving a 14-stud floor radius. No separate walkable ring part exists in the card builder; the crest glow is the world marker.

## Owner notes

- **Mine data owner note:** the 14 mine spots were not read or changed. The card data itself cannot confirm their floor height or reachability inside the mine: 8 `cave` spots ysolde, corin, rook, fen, nan, tobit, wren, bree at y=12.5, and 6 `deep` spots sable, ines, tamsin, odile, elska, lyn at y=-18. These need a Studio Play check.
- **Read-only HUD range mismatch:** `HudNotices.luau` (map place copy) and `HudLayout.CrestRange` use 16 studs for the find label toast, while the server unlocks at 14. Both are Boofy read-only files and were not touched; owner should confirm whether the toast should stay at 16 or align to 14.
- **Great Tree bridge rail proximity:** the brannoc stop at `(4132.5, 23.0, 786)` on the 2.6-wide bridge sits close to the `GreatTreeRoute` rail posts (clear width 2.38), unchanged by pass 55; check visually in Studio Play.
- **Unverified in Play:** UI/showing of the glow and labels was not viewed; all checks are TEST ONLY, 0 Studio Play frames.

## Checks

- Clean base `24eb0380c`: `Ran 20 tests` `FAILED (failures=20)` (`captures/card-audit-pass55/fail-first.log`, final helper re-run saved).
- Focused pass 55 after fix: `Ran 20 tests in 0.313s` `OK` (`captures/card-audit-pass55/focused.log`).
- Card suite after fix: `Ran 1238 tests in 1.719s` `OK (skipped=34)` (`captures/card-audit-pass55/card-suite.log`).
- Count mirror: `9669` Python tests before origin merge (9649 before pass 55 + 20 new); final `9729` Python tests on the merged tree (origin/main `85a3cb4d9` merged keeping both sides in `62b96024e`); README and progress mirror updated; `test_count_mirror.py` passes.
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- BETA/map `GirlCards.luau`, `FindTruth.luau` and `FindGround.luau` pairs byte-identical; card style rules, card art, `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.
- 0 Studio Play frames, no Studio writes, no save, no publish.
- Merged tree `62b96024e` kept both sides of origin/main `85a3cb4d9` (map audit pass 54, NPC audit pass 52, pickaxe feel pass 92): focused pass 55 20 OK, card suite 1238 OK (skipped=34), proof ledger clean, `QUEUE OK`.

## Owner Studio Play checks on TahaLaptop

1. Walk to a street or plaza find plinth: the stone ground slab should sit flush on the paving with no raised 0.1 lip and no 8-stud square; the plinth should sit on it with a small rim.
2. Walk to Pippa and Tove at Cutting: their plinths and ground slabs should be clear of the PortalPillar and the bench; all five Cutting girls (Pippa, Tove, Mica, Tavi, June) should unlock from the bench approach without stepping on the bench.
3. Check the crest glow around a find plinth: the light should reach about the 14-stud unlock distance on the floor, and the crest should float above the new base at the right height, not at the old y.
4. Check a Great Tree route stop, including brannoc on the bridge, for plinth/rail clearance and marker height.
5. Confirm the 14 mine spots (8 mine mouth, 6 bottom of the mine) still sit on their mine floor and unlock within 14 studs; mine interior geometry was not read this pass. Also confirm whether the HUD hint toast range 16 should stay or match the server 14.
