# PLACE-CONTRACT

The numbers the place and the repo must agree on, in one place.

`scripts/test/test_place_contract.py` reads this file and checks each row against the code.
If the code drifts, the test names the row and the two numbers.

## How to read a row

- **agreed** — the number the place must show, in studs.
- **code** — the file that builds it, from the repo root, and the line to read first.
- **measured as** — how the test gets the number out of the code.
- **state** — `locked` means the fix is in `src` and the test fails on any other number.
  `open` means the fix is agreed but not in `src` yet: the test prints `DRIFT` and lets the
  suite pass. When an `open` row starts to match the agreed number, the test fails until the
  row is changed to `locked`, so a landed fix cannot leave a stale row behind.

## Rows

| id | agreed | code | line | measured as | state |
| --- | --- | --- | --- | --- | --- |
| door-clear | 8.00 | projects/hidden-gems-beta/src/server/TravelDoors.luau | 72 | `Cfg.height` minus `Cfg.lintel` minus the top of `Sill` | locked |
| well-lip | 0.30 | projects/hidden-gems-beta/src/server/DeepWell.luau | 323 | top of `Portal step` above the street: its centre plus half its height | locked |
| mouth-headroom | 7.50 | projects/hidden-gems-beta/src/server/VillageCavern.luau | 802 | top of `Landing` up to the underside of the lowest thing over the walk (`Mouth lamp`, `Chipped lintel`, `Lintel chip`) | locked |
| door-adopt | adopted | projects/hidden-gems-beta/src/server/TravelDoors.luau | 182 | `buildDoor` must find `Door_<key>`, set `TravelPlaceId` on it, and `Doors.start` must count it as adopted | locked |
| rift-blades | 2 | projects/hidden-gems-beta/src/server/TravelDoors.luau | 84 | `Cfg.portal.blades`: two blades 180 degrees apart, no swirl; the old three bands are set aside hidden, not deleted | locked |
| bare-hands-mine | bare hand refused; pickaxe required | projects/hidden-gems-beta/src/server/PhysicalMining.luau | 873 | `PhysicalMining.strike` refuses a bare hand (no `Tool` with `ToolId == "pickaxe"`) before cooldown or any effect with `a bare hand cannot cut a seam; hold a pickaxe`; with a pickaxe in hand it still refuses before effects only when the seam's `Pick` is above `BETA_Pick`, with `This seam needs a <pick>.` | locked |
| ultimate-cap | 100 | projects/hidden-gems-beta/src/shared/Ultimate.luau | 22 | `Ultimate.CHARGE.cap`: a full charge. A cut pays 12, a fight 8, and `Ultimate.add` stops at the cap | locked |
| ultimate-cooldown | 45 | projects/hidden-gems-beta/src/shared/Ultimate.luau | 24 | `Ultimate.COOLDOWN`, in seconds, from a fire to the next charge counting again | locked |
| ultimate-cinematic | 3.50 | projects/hidden-gems-beta/src/shared/Ultimate.luau | 25 | `Ultimate.CINEMATIC`, in seconds; `UltimateCinema.SECONDS` must agree | locked |
| ultimate-bar | 296 | projects/hidden-gems-beta/src/shared/Ultimate.luau | 27 | `Ultimate.SHOW.width` in px, with height 44 and text 12: the UI contract's panel width at 320 and its touch floor | locked |
| ultimate-wired | 6 | projects/hidden-gems-beta/src/shared/Ultimate.luau | 156 | the families with `wired = true`: Ember, Tide, Umbra, Verdant, Gale and Radiant | locked |
| locomotion-clips | 5 | projects/hidden-gems-beta/src/shared/LocomotionSet.luau | 44 | `LocomotionSet.ORDER`: idle, walk, run, jump and fall, five R15 clips from one pack | locked |
| spawn-freeze | no player is a creature | projects/hidden-gems-beta/src/server/CreatureLife.luau | 99 | `belongsToPlayer` is tested in `collect` and again in `prepareRig`, so a player's own rig is never frozen | locked |
| pickaxe-model | 90558398660798 | projects/hidden-gems-beta/src/shared/PickaxeTiers.luau | 28 | `PickaxeTiers.mesh.asset`, the imported grab3d model every tier draws | locked |
| pickaxe-grip | HGGrip | projects/hidden-gems-beta/src/shared/Pickaxe.luau | 136 | the joint that holds the tool is one `Motor6D` named `HGGrip`, RightHand to Handle | locked |
| pickaxe-contact-frame | 7 | projects/hidden-gems-beta/src/shared/PickaxeClip.luau | 42 | `PickaxeClip.CONTACT_FRAME`: 4 wind-up plus 3 strike frames at 30 fps out of 20, so 0.2333 s (35% of the swing, the owner's spec) | locked |
| ore-nodes-per-map | 6 | projects/hidden-gems-beta/src/server/OreNodes.luau | 21 | `OreNodes.SIX`: the nodes adopted in each `HG_Ore_<map>` folder, one roman letter a node | locked |
| creature-kinds | 6 | projects/hidden-gems-beta/src/server/CreatureLife.luau | 40 | the rows in `KINDS`: the owner's four kinds, plus the bat and the lion, all on one loop | locked |

**R6-only player note (2026-12-16 02:53 UTC):** the owner's Play proof on the
PC copy reads R6 on spawn and two respawns, seven parts, no R15 model in a 20 ms monitor, look
matched each time and zero errors. The beta place build ships a real stock R6 `StarterCharacter`
(`src/world/StarterCharacter.rbxmx`, seven parts, linked R6 `Motor6D` joints, Humanoid RigType R6)
and sets `StarterPlayer.LoadCharacterAppearance = false`, so the first frame is already R6.
`BlockyBody` is the watcher/fallback: it starts early, hooks every spawn and respawn, copies the
player's look (shirt, pants, skin, torso, accessories) onto the R6 body with
`Humanoid:ApplyDescription`, and swaps any loaded non-R6 body for stock R6 with
`CreateHumanoidModelFromDescription`; no branch leaves a non-R6 body in place. The mashup dressing
(`HG_Collar`, `HG_Hair`, fixed colours) is not in this repo copy. The R15 player paths in the
pickaxe grip, `PickaxeMotorChain`, `PickaxeIK`, `RigPart`, `MovePoseRunner`, `MineLife`,
`PickaxeSwing`, `PickaxeClip`, `StancePoseRunner` and `StancePose` are removed. The four owner-Play
faults recorded at 02:48 UTC are fixed in the repo as of 03:16 UTC: no BlockyBody dressing,
`MovePoseRunner`/`MovePose` write no limb joint, no yellow trail or aura, and the combo clock is
declared before `startStrike` so every left click plays the 3-hit R6 right-arm swing. The PC chat
does the Play check; no Studio or Play proof exists in this workspace. The 10 real-play checks for the R6 milestone are in `docs/R6-ACCEPTANCE.md` and
`docs/MAP-AUDIT-20.md`; no row is marked passed here. The `locomotion-clips` row still names five clips from the
Ninja pack; they are animation ids, not R15 joint code, unchanged by this R6-only pass, so the row
stays locked until a Play check shows how they read on R6.

**Dated note (2026-12-17, `d27cc07a`):** the line above that `BlockyBody` copies the player's look (shirt, pants, skin, torso, accessories) onto the R6 body is superseded. It applies a clean stock R6 description with stock scale, no accessories and only the checked `BlockyLook` Shirt and Pants ids, and swaps a non-R6 body from that same clean description; the player's own look is never copied. The earlier note stays as history.

**R6 blocky look note (2026-12-16, `2420d4c`):** the stock R6 body now wears the flat public Roblox catalog pair on every spawn and respawn: Shirt `122826810369690` (Basic Black Jacket with White T-Shirt, classic Shirt type 11) and Pants `8844410314` (Black Pants White Shoes, classic Pants type 12), both in `src/shared/BlockyLook.luau` and replacing `4047884046` and `398633812` (`b1c3e115`); `BlockyBody` checks each ID with `MarketplaceService:GetProductInfo` and keeps the player's own clothes for a slot that fails, applies the look through the player's own `HumanoidDescription`, and never resizes, repaints or welds a part. `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md` explains it. Landed in code and bike-shed-free; still NOT Play-verified for the look, and `captures/blocky-look/` is not in this repo or origin yet. A script sync does not install the Studio R6 `StarterCharacter` or set `StarterPlayer.LoadCharacterAppearance = false` (known Studio trap and exact steps in `docs/BLOCKY-BODY.md`); real Play proof of the re-applied R6 rig goes to `captures/r6-reapply/`.

**Dated note (2026-12-17, `d27cc07a`):** the `2420d4c` note above is superseded. `BlockyBody` no longer applies the look through the player's own `HumanoidDescription` and no longer keeps the player's own clothes for a failed slot. Every spawn and respawn applies a clean stock R6 description with stock scale, no accessories and only the checked `BlockyLook` Shirt and Pants ids; a failed id leaves that slot blank. The player's own avatar is never read. The `2420d4c` note stays as history.

**R6 rebuild audit rounds 1-20 note (2026-12-16, `849d4d4`, `3398d9b`, `0dc7489`, `977be23`, `e2ba773`, `329f2c7`, `0c107c6`, `4dc0e64`, `9516ca8`, `b532360`, `f52a938`, `ae6dc65`, `58a4cea`, `c0b5389`, `549f006`, `7c29585`, `0e00785`, `accd749`, `792184c`, `c71c615`):** round 20 re-reads the live humanoid fields before restoring so a stance change made during a swing keeps its WalkSpeed; round 19 eases the published heading and heading angle over 0.12 s along the short arc so a sharp reversal cannot snap; round 18 makes `TalkBox` close on a body change and clear the saved walk speed on `CharacterRemoving` so talk buttons never carry a saved walk speed across a respawn; round 1 adds the stale-character guard in `BlockyBody` and the immediate `HG_Stance`/`HG_Climb` clear in `PlayerMoves.CharacterAdded`; round 2 cleans `MovePoseRunner` turn objects, makes `FootIK` R6-only and retires `HGFootIK` with no joint write; round 3 guards pickaxe tool activation, fixes swing release/forget/stop and makes the pickaxe client detach stale-safe; round 4 puts stock R6 C0/C1 rotations and stock outer hip offsets on the six `Motor6D` joints in `StarterCharacter.rbxmx`; round 5 cleans `FootIK` on death and during fade-out and orders `StancePoseRunner` at Character + 11 with stand published after death restore; round 6 publishes the R6 hand grip offset in build, fit and grip and refreshes an equipped `HGGrip`, makes `ToolOwn` delayed grip stale-respawn safe and removes the dead `Locomotion` Animator loop; the PC Play swing fix `970bd20` drives the R6 swing from `Right Shoulder.C0` with identity `Transform` (row 7 is PASS in the second Play proof); round 7 refuses grip unless the tool is parented and clears `HGGrip` on unequip; round 8 pins `Neck` on every stance including prone; round 9 casts `FootIK` straight down under the foot from hip height; round 10 feeds all eight `Config.economy.toolSwingGap` entries into `Pickaxe.build`, `Pickaxe.cooldown` and `PhysicalMining.TOOL` and clamps `MineLifeClient` to `PickaxeTiers.MAX_TIER`; round 11 puts the fallback pickaxe head at the far -X end away from the R6 fist; round 12 latches a planted `FootIK` foot and never plants while airborne or dead; round 13 makes the `Parkour.step` input speed stamina-aware so forced walk 18 does not report sprint speed 26; round 14 makes `ToolOwn.retireExtra` ungrip a retired pickaxe and makes `Pickaxe.ungrip` clear `GripKind`; round 15 makes `PickaxeSwing.attach` keep the first rest anchor and `playR6` restore the equip rest shoulder C0 before capture so a re-trigger or re-equip starts from rest; round 16 keeps a stance requested during the respawn settle and ignores a stale settle callback (and fixes the two stale test files); round 17 lifts the FootIK ray start to `to.Y + FootIK.STEP_UP` for a lowered crouch/prone root so the next stair tread is sampled. These are in the repo; the locked contract rows are unchanged and no acceptance row is passed here.

## Evidence - the place version each row was read in

One line per row that a finished job closed. **version** is the place version the number was read
in Play, not the version of a build. Where no capture file records the number, the line says so
instead of naming one.

| row | closed by | place version | capture |
| --- | --- | --- | --- |
| door-clear | `cda8b36`, the source the place has run since pass 132, written back in pass 136 | **v332** first (board, 18:52: clear height 2.95 to 8.00), **v339** held it (feed, pass 136) | `captures/p141/RIFT.md` - read in Play: "clear height 8.00 under the lintel, 5.60 wide: unchanged" |
| well-lip | the same commit | **v332** (board, 18:52: `Portal step` 0.80 to 0.30) | none - no capture records the 0.30; the number rests on the board and the locked test |
| mouth-headroom | the same commit, under the lamp that hangs over the walk | **v339** (feed, pass 136: "7.50 of headroom under the lamp") | none - no capture records the 7.50 |
| door-adopt | the same commit | **v332 / v335** (board, 18:52 and 20:03) | none - the check reads the code, not a place |
| rift-blades | `0506748` (pass 145) | **v390** (board, 23:10) | none - Play read: both doors have 10 visible parts, 2 blades, no swirl on screen, 36.0 degrees in 2.01 s |
| bare-hands-mine | pass 313, 15 Dec 2026 | not saved in the place yet | none - code-only pass, waits on the bridge |
| locomotion-clips | pass 154: the five clips are Roblox's Ninja pack, not the stock R15 defaults | **v401** (play, 13 Dec 2026) | `captures/p154/PICKAXE-RUN-PLAY.md` - Play read: `HG_MoveClips` 5, run 5.379 studs a loop against 5.30 (1.49%); the walk read counts whole loops and is not clean |
| ultimate-cap | pass 148, `Ultimate.luau` | **v400** (board, pass 148) | none - no capture file exists; Play read the bar at 100% after 9 seam breaks, 12 a break |
| ultimate-cooldown | pass 148 | **v400** | none - Play read: 24 s after an Ember fire the bar label said COOLING DOWN FOR 24 S |
| ultimate-cinematic | pass 148 | **v400** | none - Play read: `HG_CinemaSeconds` 3.50 (Ember), 3.50 (Tide), 3.54 (Umbra), `HG_CinemaEnd` done, camera Custom before and after |
| ultimate-bar | pass 148 | **v400** | none - Play read: `HG_UltBar` 296 x 44, Label TextSize 12 |
| ultimate-wired | pass 148 | **v400** | none - Play read: Ember left 2 seams at `MineStr` = `Hits` 3, Tide lifted the nearest core from Grade 1 to 2, Umbra set `HG_Revealed` on 3 seams |

**The pass 145 capture record is in the repo.** The original note was never pushed; on
2026-12-15 `captures/p145/FLICKER-ARCHITRAVES-SHOPFRONT.md` was rebuilt from commit `533763f`, the
board headings at 00:38 and 01:19, and the pass 146 capture, and it says so. Pass 145: 9 flicker
pairs lifted and the test then found 3, the shopfront parts restored to their pre-144 faces, the
4 cutting-house seams nudged 0.02 in **Edit only** (the 00:38 board line said Play; the 01:19
heading corrected it to Edit only), and the 10 W03 architraves refused at 26.6 to 42.0 above any
support. Pass 146 superseded the architrave reading - all 10 sit on columns with 0.018 to 0.104
contact - and closed the last 3 flicker pairs, so the pass-145 architrave number stays as history,
not as a reading.

## Why these rows

Boofy, 14:55 entry: both travel doors gave 2.9 studs clear where 7.4 is needed, the
0.8-stud `Portal step` stopped a walking player at z 795.8, and the mine mouth he measured
at 3.0 had 7.35 of headroom. Master agreed 8.00 clear, 0.30 lip and 7.35 at the mouth. The mouth landed at 7.50 -
the lamp that hangs over the walk - so that row holds the number the place now has.

`door-adopt` has no number: `Doors.start()` skipped a door that already exists by name, so a
door baked into the place was never given its travel attributes. The fix is that the existing
door is adopted.

`pickaxe-required` was the owner's second report, 12.12: a bare click broke a seam, so pass 137
locked a pickaxe-in-hand refusal. Master reversed that gate: bare hands must cut first, because
mining has to work before any pickaxe look or upgrade work. Pass 313 replaces the row with
`bare-hands-mine`: `PhysicalMining.strike` lands one point with no tool, no pickaxe juice and no
tier bonus, and refuses only when the seam's `Pick` attribute is above the player's `BETA_Pick`,
with `This seam needs a <pick>.`.

## When a row turns `locked`

Change `open` to `locked` in the table on the same commit that lands the fix. The test then
holds the number, and a rebuild from `origin/main` cannot put the old one back without a red
suite.

The four place rows turned `locked` in pass 136, when the source the place has run since pass 132
was written back into `src`. The mouth row moved from 7.35 to **7.50**: the lamp that hangs
over the walk left 7.50 studs of headroom, and the lintel chip above it leaves 8.50.

## Mining that ships openly wrong (pass 149)

Three faults the studio found in real Play, and the rule each one is now held by.

| fault | what it did | the rule now |
| --- | --- | --- |
| the grade was lost on the drop | a player broke a `IV` node and the core it dropped wore a random letter | the core's letter comes from the node: `popCore` reads `Grade` (number or letter) and `GradeNumber`, and `spawnCore` writes `Config.gradeNames[row.grade]` itself, so a broken or old `Mining.gradeName` cannot leave the random letter behind |
| a missing sibling hung the server | the first breaking swing waited for ever on eight `WaitForChild` calls and the place answered HTTP 524 | `PhysicalMining.sibling(name)` waits at most **2 s**, caches the answer, and returns nil when the sibling is absent. A missing `MiningService` still breaks the seam (`Spent` is set here), a missing `DeepWell` skips banking, and a missing `Wallet` or `CuttingHouse` gives a plain line. Nothing waits for ever |
| `OreNodes` overwrote what a place says | its boot wrote `SeamTier = "seam"` on every node | the boot writes a tier **only when the attribute is missing**. A place that says `stone` keeps `stone` |

`TravelDoors` already waits for `Save` with a timeout of 5 s and carries `Save = nil`, so a map place without
`Save` still opens its doors. `scripts/test/test_ore_grades.py` holds all four rules.

Play, BETA **v403** (pass 149, the saved place): `VillageOutcrop_1` set to letter `IV` broke in 3 swings with the
pickaxe in the hand and its `GemCore`, 3.3 studs away, read `GradeName` **IV** and `Grade` **4**. The three
swings returned inside one server call, so no wait hung. Picture: `captures/p149b/node-front.jpg`.

## The ultimate contract (pass 148)

Every one of the 43 girls feeds the same module: `Shared/Ultimate`. The card already holds her family, and
the family decides the final, so a new girl needs no new code. Colour means race: the six families are the
six colours of `Roster.familyColour`.

| what | rule | number |
| --- | --- | --- |
| charge from a cut | one seam that breaks (`Spent` turns true on a seam model) | **12** |
| charge from a fight | one creature driven off (`HG_Fled` on its model rises) | **8** |
| cap | a full charge, and the bar reads READY | **100** |
| how it is earned | the two events above, read from the world; no shop row, no coin, no price path, and no bond bar in the way | - |
| the moment it fires | the player taps the bar or presses V, the charge is full, and the cooldown has run out | - |
| what it does | seam families change seam attributes; Verdant sets two timers on locked critters and calls `MineLife.playerHit`; Gale sets a wind window and jump credit; Radiant sets a ring window, cut grade bonus and fall catch. No part is built or moved on the server | - |
| Ember (Ines Marrow) | Cinder Break: the nearest 3 seams inside 18 studs are left one swing from breaking (`MineStr` = `Hits`) | 3 seams |
| Tide (Wrenna Pike) | Salt Sweep: the nearest seam's core pays one letter higher (`Grade` I..V) | +1 letter |
| Umbra (Sable Vane) | Nightglass: seams inside 30 studs are shown for 20 s (`HG_Revealed`), and the nearest is left one swing short | 30 studs / 20 s |
| Verdant (Root Answer) | up to 3 live critters inside 18 studs and ±6 studs vertical are held 3.0 s, take 15 damage at 0, 1 and 2 s, then move at 60% speed for 2.0 s; 5.0 s total | 3 targets |
| Gale (Long Wind) | 6.0 s of full sprint wind and one extra air jump; walk 18 and sprint 26 stay | 6.0 s / 1 jump |
| Radiant (Dawn Hold) | 8.0 s warm ring; next core cut pays one grade higher and the next fall is caught once | 8.0 s / +1 grade |
| cooldown | from the fire to the next charge counting again | **45 s** |
| the cinematic | one shared driver, `UltimateCinema`, any girl can play | **3.5 s** |
| the HUD | one bar, 296 x 44, BuilderSansBold 12 px, the family's colour; it reads the server's attributes only | 296 px |
| a phone | the cinematic makes no part and no screen effect: it writes the camera once a frame | 0 parts |

The cinematic keeps the player's own character in frame: the camera looks at the character for the whole
move, from 13 studs in to 9. It is Scriptable for those 3.5 s and then set back to the type the player had,
so third person is kept and first person is never locked. Any tap skips it. A death, a respawn or leaving
stops it, and a watchdog puts the camera back 0.3 s after the move should have ended.

Rows `ultimate-cap`, `ultimate-cooldown`, `ultimate-cinematic`, `ultimate-bar` and `ultimate-wired` are in
the table above, so a balance pass changes the data in `Ultimate.luau` and the contract test fails if the
agreed number and the code part.

## The W03 north wall: what was cut, what was rebuilt, and what is uncertain

`WallN` closes the vault's north wall on W03 and it is also what seals the deeper levels from the
avenue: four stacked slabs, **190 x 122 x 18** each, at x -93..97, z -252.9 .. -255.1, with bottoms
-53, -31, -9 and 13. They cross the three zig-zag ramps (`Flight1`, `Flight2`, `Flight3`, 25.4
degrees, z -231 .. -308) between z -244.5 and z -262.5, so a character stops at **z -243.9, y -29.6**.

| what | number | how it was got |
| --- | --- | --- |
| the doorway | **sealed, no cut** | the owner's word of 13 Dec 2026: the deep shaft stays sealed, and nothing was cut |
| first cut attempt | the filter matched the wrong bands | nothing was left changed |
| second cut attempt | two far wall slabs cut by name | rebuilt, see below |
| `WallN` x4 | (2, 8, -253.5), (2, 30, -255.1), (2, 52, -252.87), (2, 74, -253.6), each 190 x 122 x 18 | measured before the cut, exact |
| `WallN` at z -795 | x -12..750, y -250..-70, **depth 10** as saved | x and y from its own pieces; depth from the run |
| `WallN` at z -1295 | x -240..12, y -250..-70, **depth 10** as saved | x and y from its own pieces; depth from the run |
| colour and material | 148, 138, 122 Sandstone on the four local bands; 150, 130, 102 on the two far slabs | matched to `WallN1` / `WallN2` and `WallN_E` at their own z |

**The depth is 10, and it is decided.** The two far slabs stay at the depth of their own run:
`WallN_E`, `WallN_W` and `WallN_Header` at z -795 and z -1295 all measure **10**. The owner said 18,
the run measured 10, and **the measurement wins**: at 18 each slab would push 4 studs through both
faces of its own wall. Decided 13 Dec 2026, and this line is the record.

**W03 is saved: v39.** The four rebuilt bands and the two far slabs are in the place, and all 13
`WallN*` parts read as the table above in Play on the same day: 6 `WallN` parts in the workspace, the
four local bands at x -93..97, z -252.9..-255.1, bottoms -53 / -31 / -9 / 13, depth 18. A player walks
north on `AlcoveFloor`, stops at **z -243.5, y -29.4** with the wall face **0.44** in front, **0 of 75**
rays across x -60..60 at +1 / +2.5 / +4 studs pass through, and the 10 down-rays that find no floor
behind the wall at z -246 are the sealed shaft, which the player cannot reach.

### Checked and deliberate

These are not faults and they are not work. Do not re-open them.

- **W02: the 19 parts that float 40 to 120 studs above their nearest surface.** The owner's word,
  13 Dec 2026: they are layout, not faults. Each has a nearest surface under it and none is on a
  walk route.
- **W02: the 13 rods seated on sloped `Terrain` are rock.** The owner's word, 13 Dec 2026: a rod
  seated on a slope reads as part of the rock, and it is not a floating part a player cares about.
  They are closed as rock and are not counted as faults again.
- **W03: the 10 effect parts in the 3 to 40 stud band are deliberate.** Five `WallWash` at y -150,
  three `ShaftSource` at y 6 and one `DustVolume` at y -2 are volumes and light sources, not props.
  They stay where they are; a seating pass must not move a part whose name holds `Volume`, `Source`,
  `Wash`, `Anchor` or `Light`.
- **W03: the two architraves do not cut the roof.** `Architrave_W_7` and `Architrave_E_3` (top 16.48)
  have **no roof within 40 studs** above them: a ray 40 studs up and a 0.1 box above the top both find
  only the next architrave course, and each still sits on its column at contact 0.08 / 0.10. The
  earlier note that they cut `RoofSlab` and `RoofPortal` by 1.34 and 1.48 was wrong and is withdrawn.

Pass 149 saved the wall in **Edit only** (no Play session ran); the Play reads above are
pass 150. The v35 build from pass 148 was never saved and does not stand.

## What a map place must hold for the four scripts (pass 147)

The studio chat pushes `OreNodes`, `PhysicalMining`, `GradeLabel` and `CreatureLife` into W02 and W03. Those
four scripts adopt what the place already has. Nothing in them builds, moves or deletes a part, so the maps
must hold exactly this:

| what | where | must be true |
| --- | --- | --- |
| the ore folder | `workspace.HG_Ore_W02` on Hollow Lanterns, `workspace.HG_Ore_W03` on Lost Meridian | a `Folder` with that exact name. The name after `HG_Ore_` is the map label the report prints |
| the six nodes | six `Model`s inside that folder | each has a `PrimaryPart` or a part to pivot on. Six is the number the owner agreed; the module says `six=false` if it is not six |
| the letter | attribute `Grade` on each node `Model` | a string, `I` `II` `III` `IV` `V` only, roman numerals, one letter a node. A node with no letter, or with any other value, is given the next letter in order, so it still reads I to V - but the studio should set them and not leave it to the script |
| the strike values | written by `OreNodes` | `GradeNumber` (1 to 5), `Hits` = `Config.seamHits` (3), `SeamTier` = `"seam"`, `DamageStage` 0. Do not hand-set these; the script writes them at boot |
| the creature folder | wherever the four creature models stand | each model's exact name does not matter. What matters is attribute `Kind` = `moth`, `crab`, `skitter`, `grub` or `beetle` (lower case), or a model name that ends with one of those words. `HG_Creature_W02_02_moth` works by name; a name like `Fred` needs `Kind` |
| the creature body | each creature `Model` | anchored parts, or a `HumanoidRootPart` for a rig; a `Humanoid` makes it a rig and the loop pins the root. No seam part may sit within 4 studs of where a creature starts, or it will walk away from that spot |
| the scripts themselves | `ServerScriptService.BetaServer` | `OreNodes`, `PhysicalMining`, `CreatureLife`, `SeamWalk` are ModuleScripts there. `GradeLabel` is a ModuleScript in `ReplicatedStorage.Shared`. `OreNodes.start()` and `CreatureLife.start()` must be called once by that place's own server script |

### The sand skitter: what a real model must satisfy

One line, so nobody has to ask: **a `GlowMoth`-sized ground rig, about 4.5 x 1.5 x 3.0 studs, part `Body`
plus six legs, `Humanoid` with `HumanoidRootPart`, attribute `Kind = "skitter"`, dropped on a floor at least
4 studs from any seam inside `HG_Creature_W02` or `HG_Creature_W03`.** Until it exists, the loop runs the
`SandSkitter` row on a placeholder body cloned in Play only, which is never saved.

## The ore in W02 and W03, wired in pass 152

Both maps had their six nodes and no script. Pass 152 added exactly three scripts and one tool, and
saved both places.

| what | where | what it is |
|---|---|---|
| `PhysicalMining` | `ServerScriptService.BetaServer` | a copy of `src/server/PhysicalMining.luau`, byte for byte; the swing rule is the `bare-hands-mine` row |
| `Mining` | `ReplicatedStorage.Shared` | a copy of `src/shared/Mining.luau`, the core maths |
| `GradeLabel` | `ReplicatedStorage.Shared` | a copy of `src/shared/GradeLabel.luau` |
| the six nodes | `workspace.BETA_Nodes` | moved whole from `Workspace.HG_Ore_W0N`; names unchanged; `Cavern` set true on each |
| `Pickaxe` | `StarterPack` | one `Handle`, `ToolId` = `pickaxe`; the strike is refused without it |

**The eight placeholders.** `PhysicalMining` calls `MiningService`, `GirlGear`, `DeepWell`,
`VillageCavern`, `Guidance`, `SeamRush`, `CuttingHouse` and `Wallet` with `WaitForChild` and no
timeout. A map that lacks one waits for ever on the last swing and never drops its core. `BetaServer`
holds those eight names as `ModuleScript`s that return `{}` and say on their first line that they are
placeholders. **They are not the game.** The Shards, the dust, the guidance and the wallet do nothing
in a map place, and the cut prompt answers "no Config rate for this core".

**The grade on a drop.** `popCore` reads `seam:GetAttribute("Grade")` and passes it on only when it
is a **number**. The nodes carry a **letter** (`plans/w02-w03-grades.md`), so a dropped core takes a
random letter and the node's own numeral is lost on the drop. The node reads its letter, the core does
not. One line in `src/server/PhysicalMining.luau` would fix it and that file is the build side's.

Play, pass 152: one node mined on each map in three swings to `BROKEN`, a `GemCore` dropped **2.8**
studs from it with `Cut core` and `Take core` on it, and the console line
`[Mining] core pops out for Mundane_Lion, cut prompt E, take prompt Q, GemCore`. Numbers in
`captures/p152/W02-W03-ORE-PLAY.md`.

## Pass 153: the maps run the current `src`, the creatures walk, and the nodes are in their own folder

**The copies are refreshed.** The pass-152 script copies were older than `src`: the current
`PhysicalMining` reads a seam in `BETA_Nodes` **or** in any `HG_Ore_<map>` folder and accepts a node
with a string `Grade`, and `GradeLabel` has `number` and `letter`. Pass 153 copied `PhysicalMining`,
`Mining`, `GradeLabel`, `OreNodes`, `SeamWalk` and `CreatureLife` from `src` byte for byte, so the two
maps now run the same files as the game.

**The six nodes stand in the map's own folder.** `workspace.HG_Ore_W02` and `workspace.HG_Ore_W03`,
which is the folder this contract's table names. `workspace.BETA_Nodes` was removed from W02 in the
same pass. Each node keeps its letter, `GradeNumber`, `Hits 3` and `SeamTier stone`, and sinks 0.5 into
its floor.

**`OreNodes` is installed and not started.** `ServerScriptService.HG_BetaServerStart` starts
`CreatureLife` only. `OreNodes.dress` writes `Hits = 3` and `SeamTier = "seam"` at boot, and the owner's
word keeps these nodes at `SeamTier stone`; starting it would rewrite them. The contract row that says
`OreNodes.start()` must be called once therefore **does not stand** for W02 and W03 until the owner
rules on `SeamTier`.

**A neighbour within 2.5 studs is support.** The owner's word, 13 Dec 2026: a part resting against
another part at 2.5 studs or less is a deliberate build, not a fault. The only faults are a part that
touches nothing and a part that overlaps another part's space. The seating rule now skips the neighbour
class and refuses anything with a part in its landing box.

Play, pass 153: all six nodes in both maps can be reached from a 4-stud stand (4.6 to 5.3 studs to the
pivot, inside the 13-stud reach); the closest creature to a seam was **6.35** studs in W02 and **4.17**
in W03, never under 4.00. Numbers in `captures/p153/W02-W03-NODES-CREATURES-BAND.md`.

## The cave light, locked by the owner in pass 139

These are rules, not numbers in the table above, and they are not ours to change:

- A cave is dark **on the screen of the player who is in it**. One player in a cave must not darken
  anyone else.
- The areas have **names**: `LightZone_Mine`, `LightZone_Vault`, `LightZone_DeepHall`. An area is a
  box measured from the built parts. **Smallest area wins.** A height is never an area.
- Every change of area **fades over 0.4 s** (`CaveLight.FADE`).
- The **town keeps its own day cycle**. `DayCycle` is the only server writer of the surface, and it
  takes the light back when the last player leaves the workings.
- `src/client/UndergroundLight.luau` is the **only client file allowed to write Lighting**.
  `scripts/test/test_lighting_writers.py` fails on a second one.
- One lamp value per seam cluster, from the tier row: timber 2.2/20, dark 2.6/22, vault 2.6/22.
  A seam may never be lit at a different number from its cluster. No light may sit inside rock:
  `Cavern.clearBuriedLanterns` takes the host out.
