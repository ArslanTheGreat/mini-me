# WORLD-AUDIT-PASS10 - world / walk-around lane, Pass 10

Pass 10 of the world / walk-around lane, starting from the newest fetched main (`92b7ad88`, after pass 9 close-out; pass 10 stayed free at push time). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: HUD, buttons, solid collision, too-bright white lights (spawn and seams), prompts, travel doors, FallSave, settings/bag, guide/cards, talk/photo mode, seam floor and rush. Each round writes a failing test first, makes a real fix, runs the focused test to green, syncs the map copy byte-identical, records the round here, adds a `docs/PROOF-LEDGER.md` row, records proof under `captures/world-audit-pass10/round-NN/`, posts a `FROM: BUCK` `claim holds;` heading, and pushes to `main`.
- **New in pass 10 vs passes 1 to 9:** every round names a fresh fault and source line not fixed by passes 1 to 9. Two rounds restore light look values from Light audit pass 2 that were overwritten on main by later map commits (DayCycle fill and sun arc, WorldMotion anchors and emitters, WorldPaint/RusticLook glass), and the rest are new guards and idempotent/dedupe faults in files passes 1 to 9 did not fix.

## Round 1 - DayCycle apply restores dim spawn fill and low sun arc

- **Fault / gap:** `DayCycle.apply` wrote `EnvironmentDiffuseScale 0.35`, `EnvironmentSpecularScale 0.30` and `GeographicLatitude 24` again (the Light audit pass 2 values were 0.20, 0.14 and 52), so the town sat brighter and bluer at spawn and noon. The drift check did not watch those three values, so another writer could pull them back without a rewrite.
- **Fix:** Restored `0.20`, `0.14` and `52` in apply and added the three drift checks, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round01.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: pass 8 round 12 only sanitized non-finite hours and pass 9 round 15 only fixed setHour clamp order; neither touched the env fill, the sun arc or their drift lines.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - GearPanel status line floors fractional girl stats

- **Fault / gap:** `applyState` checked health, charge and dustPerHit were finite numbers but passed them straight to `string.format("%d", ...)`, while the socket rows already floored their values. A fractional or huge server stat read wrong in the status line under the GIRL GEAR header.
- **Fix:** Added `healthInt`, `chargeInt` and `dustInt` with `math.floor` before the status format line, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round02.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: pass 8 round 20 sanitized socket row fields and pass 9 round 6 checked girl stats for finiteness, but neither floored the four-argument status line.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - ToolInput disconnects the old character connections on respawn

- **Fault / gap:** `watchCharacter` connected `ChildAdded` and `ChildRemoved` on every new character and never disconnected the previous character's connections, so each respawn stacked listeners and old character child events kept running `sync` and `watchTool`.
- **Fix:** Added `charConns` and `disconnectChar()`, called before binding the new character's two child signals which are stored in `charConns`, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round03.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: ToolInput watchCharacter connection leak on respawn; pass 9 round 2 only fixed cooldownOf finiteness.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - FallSave.step requires a BasePart HumanoidRootPart

- **Fault / gap:** `FallSave.step` accepted any child named `HumanoidRootPart`. A Folder or other non-BasePart root reached `root.Position` every frame and errored the fall save; `rescue` would also write `AssemblyLinearVelocity` and `CFrame` on it.
- **Fix:** `step` now requires `root:IsA("BasePart")` before the health check and position read, in BETA and map FallSave while keeping the map-only Hollow and Lost Meridian spots.
- **Test:** `scripts/test/test_world_pass10_round04.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: FallSave root type guard; pass 7 round 4 only guarded non-finite positions and pass 5 round 16 only guarded connection leaks.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - HoleGrid excludes its own new slabs from the ground ray

- **Fault / gap:** `GRID_RAY` had no exclude filter. Once `slabAt` placed the first 12 x 12 slab its top sat 4 studs under the next grid ray, so `hit.Distance < 10` skipped every neighbouring hole and the grid left most of the surface route unfilled.
- **Fix:** `floorParams` sets `FilterType = Exclude`; `start` excludes the new `HG_HoleGrid` folder and `slabAt` excludes its parent folder before the ray, in BETA and map HoleGrid while keeping the map-key early return.
- **Test:** `scripts/test/test_world_pass10_round05.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: HoleGrid own-slab ray block; pass 7 round 5 only fixed walkOnly setting started.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - AreaLight Light.check covers persisted street pool hosts

- **Fault / gap:** `point()` parents street pool lights onto existing Lantern parts, outside `HG_AreaLight`, but `Light.check` walked `folder:GetChildren()`. Those pools were never floor-checked, so a floating street lantern pool passed the rig check.
- **Fix:** Added a `hosts` list filled in `spot()` and `point()`, reset at `start()`, and `Light.check` now walks `hosts` instead of the folder children, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round06.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: street pool hosts missing from the floor check; pass 8 round 16 only guarded the folder existence in check.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - UltimateCinema Cinema.play guards a non-table opts

- **Fault / gap:** `play` did `opts = opts or {}` then read `opts.seconds`, so `Cinema.play(5)` or a string errored before the playing and root checks instead of running with the default cinematic values.
- **Fix:** Normalized `opts` to `{}` when `type(opts) ~= "table"` before reading `opts.seconds`, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round07.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: non-table opts guard; pass 8 round 7 only fixed the seconds clamp and pass 9 round 11 only fixed the playing flag reset.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - CloseButton.make rejects a non-string or empty name

- **Fault / gap:** `b.Name = name or "Close"` accepted a number, table or empty string from any panel caller, which errored or replaced the close button name.
- **Fix:** `CloseButton.make` now normalizes `name` to `"Close"` when `type(name) ~= "string" or name == ""` before assigning `b.Name`, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round08.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: CloseButton name type guard; passes 1-9 never touched shared/CloseButton.luau.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - PhotoHelper head-room and sight rays ignore water

- **Fault / gap:** `floorUnder` set `IgnoreWater`, but the head-room and sight-line rays in `shoot` used fresh `RaycastParams` with only `RespectCanCollide`, so a water part could read as blocked sight or as the head-room object in a proof shot.
- **Fix:** The `shoot` ray params now set `IgnoreWater = true` before both the head-room and sight-line rays, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round09.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: water in shoot's head-room/sight rays; pass 8 round 19 only fixed the floor ray water.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - VillageSnipeHud Count attribute sanitizes non-finite values

- **Fault / gap:** The Soon and Count attribute handlers read `tonumber(attribute) or 0` straight into `math.floor` and `tostring`, so an infinite Count printed "inf" on the bottom-row button and marked the icon hidden.
- **Fix:** Added `countOf(btn)` that returns 0 for NaN and plus/minus infinite and floors only finite values; both attribute handlers now use it, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round10.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: non-finite Count on the bottom-row village buttons; no pass touched VillageSnipeHud before.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - TreeDepthClient tick requires a BasePart root

- **Fault / gap:** tick accepted any child named `HumanoidRootPart` and read `root.Position` every frame, so a Folder or other non-BasePart root errored the canopy walk check and leaf burst.
- **Fix:** tick sets `root = nil` unless the child is a `BasePart` before the camera/root check, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round11.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: TreeDepthClient root type guard; passes 1-9 never touched TreeDepthClient.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - SeamRush.start is idempotent

- **Fault / gap:** Every `SeamRush.start` call added another `PlayerRemoving` handler and another set of three `task.spawn` loops, so a restart doubled publish, carry checks and rush openings.
- **Fix:** Added a module `started` flag checked at the top of `SeamRush.start` before any handler or loop is made, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round12.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: duplicate start guard; pass 8 round 11 only fixed report format and pass 7 round 14 only guarded freeSpot.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TravelDoors Doors.start is idempotent

- **Fault / gap:** A second `Doors.start` added another `TeleportInitFailed` listener, another `PlayerAdded` arrival hook and another `startPortalLoop`, duplicating retry handling and arrival teleports.
- **Fix:** Added a module `started` flag; a repeat call returns the existing door folder before building doors, listeners or the portal loop, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass10_round13.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: duplicate start guard; passes 1-9 only fixed prompts, arrival positions and place ids.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - RusticFinish Finish.start is idempotent and resets its part counter

- **Fault / gap:** A second `Finish.start` rebuilt every dome cap, plant plate and climb brace on top of the first pass and reported the running total of new parts instead of that pass's count.
- **Fix:** Added a module `started` flag checked at the top of `Finish.start` and `added = 0` before the dome, sweep and climb passes, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round14.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: duplicate finish pass and cumulative `added`; passes 1-9 never touched RusticFinish.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Landing classify, damage and flash reject non-finite speed and health

- **Fault / gap:** classify or damage with an infinite speed read as a heavy landing and dealt capped damage, a NaN health pair reached `math.clamp` in flash, and non-number values errored `math.abs`.
- **Fix:** Added a shared `finite(value)` helper; `classify` returns `"none"` and `damage` returns 0 for non-finite speed, and `flash` returns nil for non-finite before/after health, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round15.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: Landing rules discarded bad readings; passes 1-9 never touched Landing.luau.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - FloorPatch hasGround excludes its own patch folder from the ray

- **Fault / gap:** The overlap check excluded the patch folder, but `hasGround` reused shared `rayParams` with no instances, so a patch slab laid earlier in the same pass counted as ground and stopped neighbouring patches.
- **Fix:** `hasGround` sets `rayParams.FilterDescendantsInstances = { ignore }` before the ground ray, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round16.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: FloorPatch own-slab ray block; pass 8 round 16 only guarded folder lookups and pass 7 round 9 only fixed the slab helper.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - WorldMotionClient registers each part once before the delayed collect

- **Fault / gap:** `DescendantAdded` called `addPart` as soon as a part appeared, and the delayed `collect()` walked the whole workspace and called `addPart` on the same parts again, so moving and cast entries were duplicated and double-ticked each frame.
- **Fix:** Added a weak-key `registered` set in `addPart`; a part already seen returns before classification, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round17.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: duplicate part registration between DescendantAdded and collect; passes 1-9 never touched WorldMotionClient.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - MoodLight.words rejects a non-string name

- **Fault / gap:** `words(name)` did `string.gsub(name or "", ...)`, so a number or table name from a caller errored the allowlist check and broke the whole mood scan.
- **Fix:** `MoodLight.words` uses `""` unless `type(name) == "string"` before the camel-case split, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round18.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: non-string name in MoodLight words; Light pass 2 round 14 guarded non-instance entries and tone() only.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - WorldPaint and RusticLook restore the dimmed window glass palette

- **Fault / gap:** Light pass 2 round 8 dimmed window, pane and glass parts from 132,168,156 (luma 0.63, above the 0.60 world-part cap) to 112,142,132 (luma 0.53) in WorldPaint and RusticLook, but main had the bright glass back, so every town window was a hot pane again.
- **Fix:** Restored `Color3.fromRGB(112, 142, 132)` for the glass rule in both files and the WorldPaint `PALETTE_LIST` entry, in BETA and the map copies; all copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round19.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: regression check restoring Light pass 2 round 8 palette on main; world passes 1-9 never checked glass luma.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - WorldMotion restores muted anchor, spray and smoke colours

- **Fault / gap:** Light pass 2 round 12 muted WorldMotion's invisible spray, sound and smoke anchor parts from 255,255,255 (luma 1.00) to 70,78,86 and the Spray / Smoke emitters to 150,166,176 and 170,170,176, but main had the white anchors and bright emitters back, so water mist and chimney smoke glowed white at the seams.
- **Fix:** Restored `Color3.fromRGB(70, 78, 86)` on the three anchor parts and `150, 166, 176` / `170, 170, 176` on the Spray and Smoke emitters, in BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass10_round20.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-9:** New: regression check restoring Light pass 2 round 12 effects palette on main; world passes 1-9 never checked effect anchor luma.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out - 20 of 20 pass 10 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing test first (`scripts/test/test_world_pass10_roundNN.py`), a BETA fix synced to the map copy (byte-identical for all SAME files; FallSave and HoleGrid keep their map-only branches), a focused test to green, a `world pass 10` ledger row with the real commit hash, proof under `captures/world-audit-pass10/round-NN/` (report.md, evidence.json, checks.log), and a `claim holds;` heading. All TEST ONLY, 0 Studio Play frames, no save or publish. Round hashes: R1 `172de376`, R2 `48dcd5d8`, R3 `b25c07cd`, R4 `f37a7eb6`, R5 `cffb0465`, R6 `54f09ee2`, R7 `dc04ba2b`, R8 `af299ae5`, R9 `7a663326`, R10 `ce824a8f`, R11 `87cda3da`, R12 `08f7dded`, R13 `99f9beb7`, R14 `981fe66a`, R15 `95ecb44d`, R16 `8708d994`, R17 `b4e82598`, R18 `2a5d1874`, R19 `600a54f0`, R20 `2d0fb380`. Started from newest fetched main `92b7ad88`; after the final rebase onto pickaxe pass 33 commits the round hashes above are the current main hashes.
- **Scope and new vs passes 1 to 9:** each round section above names its own new fault. Rounds cover HUD/UI text guards (GearPanel status floors, UltimateCinema opts table, CloseButton name, VillageSnipeHud Count, MoodLight words), tool/root/connection guards (ToolInput respawn connections, TreeDepthClient root, WorldMotionClient dedupe, Landing readings), collision/floor/save guards (FallSave root, HoleGrid own slabs, FloorPatch own slabs), prompt/door/rush loops (SeamRush, TravelDoors and RusticFinish start guards), photo mode water (PhotoHelper), AreaLight street pool hosts, and Light pass 2 restores (DayCycle fill/sun arc, WorldPaint/RusticLook glass, WorldMotion anchors and emitters). No two rounds share a fault and none repeats a pass 1 to 9 round.
- **Checks:** focused pass 10 rounds R1-R20: 20 tests OK. `python3 scripts/queue_check.py`: QUEUE OK (4 queues). `python3 scripts/proof_ledger.py --check`: OK (0 PLAY FRAME rows, 4 PC ONLY rows, 2267 TEST ONLY rows). Full suite: 5281 tests in about 95 s, 103 failures, 1 error, skipped 1836. `python3 scripts/maintain.py --check`: exit 1 (same full-suite failures). `python3 scripts/maintain.py --write` was NOT run because the full suite is not green.
- **Remaining failures (not pass 10):** none of the 20 `scripts/test/test_world_pass10_roundNN.py` tests fail. The 103 failures + 1 error are grouped as 89 card tests, 9 pickaxe tests, 3 world pass 1/8 tests, 1 map pass 3 test and 2 count-mirror tests. The card failures come from CRLF/older BETA HUD restores owned by the card/map lane; the world pass 1/8 failures are UltimateBar and UltimateCinema map/BETA parity, files owned by other lanes; the pickaxe failures are 8 pass-close doc parity tests and `test_pickaxe_pass8_round11`; the 2 count-mirror failures are README/progress feed saying a different test count than the suite.
- **Next steps:** card/map lane must restore BETA/map parity for its HUD/card files (GemkinPanel, GuidePanel, UltimateBar, UltimateCinema and cards); pickaxe lane must align `test_pickaxe_pass8_round11` and its doc-parity close tests; once the full suite is green, run `python3 scripts/maintain.py --write` and `python3 scripts/maintain.py --check` to mirror the real test count.
- **Studio Play checklist (owed on TahaLaptop, TEST ONLY):**
  - [ ] Open GIRL GEAR, a cinematic, the snipe HUD and a close button: health/charge/tool numbers read whole numbers, close button sits top right, Count never shows inf.
  - [ ] Respawn and walk under trees: no stacked tool listeners; canopy effects stay on the new character.
  - [ ] Check spawn and town seams: DayCycle fill and sun arc are dim, window glass is soft grey-green, water mist and chimney smoke are muted, no white anchors.
  - [ ] Fall off a seam, land hard and walk a floor patch: fall save catches, landing damage/flash read sane, floor patches join without gaps and HoleGrid fills the route.
  - [ ] Use a travel door, start a seam rush and run the rustic finish: doors/rush/finish build once only, no duplicate loops or prompts.
  - [ ] Take a photo near water, check AreaLight street pools, and re-check all items in Studio Play on TahaLaptop; 0 Play frames recorded here.
