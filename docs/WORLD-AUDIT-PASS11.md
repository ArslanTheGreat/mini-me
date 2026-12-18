# WORLD-AUDIT-PASS11 - world / walk-around lane, Pass 11

Pass 11 of the world / walk-around lane, starting from the newest fetched main (`da8f3dac`, after pass 10 close-out; pass 11 was the next free number and stayed free at push time). All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in pass 10 scope: HUD, buttons, solid collision, too-bright white lights (spawn and seams), prompts, travel doors, FallSave, settings/bag, guide/cards, talk/photo mode, seam floor and rush, DayCycle, MoodLight, RusticFinish, Landing and AreaLight. Each round writes a failing test first, makes a real fix, runs the focused test to green, syncs the map copy byte-identical, records the round here, adds a `docs/PROOF-LEDGER.md` row, records proof under `captures/world-audit-pass11/round-NN/`, posts a `FROM: BUCK` `claim holds;` heading, and pushes to `main`.
- **New in pass 11 vs passes 1 to 10:** every round names a fresh fault and source line not fixed by passes 1 to 10. The rounds are new type, finite-value, idempotence and early-return guards in world, HUD, UI, collision, lighting, prompt, door and save source; no round repeats a pass 1 to 10 round. Existing pinned clauses from passes 1 to 10 (and active map tests) were preserved.

## Round 1 - SeamWalk.pullOut returns home for a non-finite start point

- **Fault / gap:** The combined finite guard at the top of pullOut caught NaN or infinite x/z and returned x, z, 0 before the later home-point branch, so a non-finite position still came back NaN instead of the body home.
- **Fix:** Added a number type guard and the home-point return before the combined finite guard in pullOut; the combined guard stays for the pinned map pass 20 clause, and non-finite type or position returns hx, hz, clearance. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round01.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 8 round 10 added the combined guard and map pass 20 round 14 pins it, and pass 9 round 12 guarded a non-table seams argument; none returned the body home for a non-finite start point.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - Landing.heightFor rejects non-finite speed

- **Fault / gap:** heightFor passed non-number speed straight to math.abs and turned infinite speed into infinite height, while classify and damage already rejected non-finite speed.
- **Fix:** Added a finite guard before math.abs in heightFor that returns 0 for non-number, NaN or infinite speed. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round02.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 10 round 15 guarded classify, damage and flash and its test slice stopped before heightFor; no pass 1-10 round guarded heightFor.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - PhotoMode command accepts only booleans

- **Fault / gap:** _G.HG_PHOTO used Lua truthiness, so a string, number or table switched photo mode just because it was truthy or falsey instead of only true and false.
- **Fix:** Changed the command to require v == true and v == false for the two toggles; nil still toggles and other values leave photo mode unchanged. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round03.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 8 round 09 pinned the guiConn watch but did not make the public command strict; no pass 1-10 round checked its boolean types.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - RusticFinish marks started after build

- **Fault / gap:** Finish.start set started before the folder, domes, sweep and climb ran, so an error during the build left started true and a retry did nothing.
- **Fix:** Moved started = true to after Finish.climb() and before the done print, keeping added = 0 before the domes so a failed build can retry. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round04.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 10 round 14 added the started flag and added reset but set started before the build; no pass 1-10 round checked retry after a failed pass.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - WalletLogic guards wallet and kind types

- **Fault / gap:** balance, add, spend and held indexed any wallet value and used any kind as a table key, so nil/string wallets errored and table kinds silently missed; roundTrip errored on a non-table wallet.
- **Fix:** Added non-table wallet and non-string kind guards to balance, add, spend and held, and a non-table wallet guard to roundTrip, keeping the pinned amount GUARD in add and spend before math.floor. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round05.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 9 round 13 guarded non-number and non-finite amounts in add and spend; no pass 1-10 round checked the wallet table or kind types.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - HoleGrid normalizes non-boolean walkOnly

- **Fault / gap:** Any truthy value such as a string or table counted as walkOnly, so the grid skipped filling and did not mark started, while any falsey non-nil value also acted like walkOnly.
- **Fix:** Added if walkOnly ~= true then walkOnly = nil at the top of start, keeping the if walkOnly early return before started = true and the map-only HG_Beta_PlaceInfo branch. In BETA and the map copy; all copies byte-identical except HoleGrid and SeamFloor keep their map-only `HG_Beta_PlaceInfo` branches.
- **Test:** `scripts/test/test_world_pass11_round06.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 7 round 5 kept the walkOnly early return before started, and pass 10 round 5 filtered rays; no pass 1-10 round rejected truthy or falsey non-boolean flags.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - SeamFloor keeps existing floor before rebuild

- **Fault / gap:** The early return for an existing floor ran after the old HG_SeamFloor was destroyed and a new empty folder was made, so the seam lost its floor folder and any trim it held.
- **Fix:** Moved the old HG_SeamFloor destroy and new folder creation after the existing-floor early return, keeping the map-only HG_Beta_PlaceInfo branch and the pinned part and ray lines. In BETA and the map copy; all copies byte-identical except HoleGrid and SeamFloor keep their map-only `HG_Beta_PlaceInfo` branches.
- **Test:** `scripts/test/test_world_pass11_round07.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 2 round 16 and pass 7 round 15 pinned the collider and ray contract; no pass 1-10 round checked the order of the existing-floor early return against the folder rebuild.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - SeamRush.paid guards nil or non-instance seam

- **Fault / gap:** SeamRush.paid indexed seam with GetAttribute before any type check, so a nil, string or table seam errored instead of returning.
- **Fix:** Added a not seam or typeof(seam) ~= "Instance" guard at the top of paid before the Rush attribute reads. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round08.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 10 round 12 made SeamRush.start idempotent, pass 8 round 16 guarded publish left, pass 8 round 17 guarded giveHeavyCore root and pass 9 round 9 guarded FIRST_SPOT; none guarded paid seam type.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - TravelDoors portal loop sanitizes dt

- **Fault / gap:** elapsed, the band angle and the slow step all added the raw Heartbeat dt, so a NaN, infinite or negative dt corrupted PortalSeconds, turned bands or stalled the brightness step.
- **Fix:** Added a finite non-negative dt guard at the top of the portal Heartbeat that sets dt = 0 before ticks, elapsed, angle and slow use it. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round09.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 10 round 13 made Doors.start idempotent and pinned its start order; no pass 1-10 round sanitized the portal loop heartbeat dt.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - UltimateCinema guards seconds option type

- **Fault / gap:** opts.seconds went straight to tonumber, so a table, boolean or Instance seconds errored before the playing and character checks instead of falling back to the default span.
- **Fix:** Read rawSeconds from opts.seconds, cleared non-number and non-string values to nil, and used the pinned tonumber(opts.seconds) line only when valid, keeping the existing NaN, infinity, <=0 and >20 clamp. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round10.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 10 round 7 normalized a non-table opts argument and map pass 13 round 18 clamped bad numeric seconds; neither checked the type of opts.seconds before tonumber.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - RusticLook.start is idempotent

- **Fault / gap:** Look.start had no started flag, so a second call repainted, re-lit, rebuilt props and clutter and started a second flicker loop on the same world.
- **Fix:** Added a module started flag, an early return at the top of Look.start, and started = true after Look.flickerStart() before the done print. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round11.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 10 round 19 and pass 1 round 9 pinned the RusticLook palette and light rules; no pass 1-10 round guarded duplicate Look.start work.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Claim.restorePlots guards saved owner and last types

- **Fault / gap:** saved.owner and saved.last went straight to tonumber, so a boolean or table in the saved plot row errored the restore loop instead of being skipped or defaulted.
- **Fix:** Added non-number and non-string type guards that set saved.owner and saved.last to "0" before the pinned tonumber lines, so invalid owner becomes 0 and skipped and invalid last falls back to os.time. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round12.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** Map pass 19 round 16 validated the numeric ranges after tonumber; no world pass 1-10 round or existing test checked non-number, non-string saved owner and last before tonumber.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - GearPanel requires string girl id

- **Fault / gap:** The applyState girl filter accepted any non-nil id, so a table or instance id became a tabs key and could error on tab lookup or build a tab with no matching key.
- **Fix:** Kept the pinned table/id line and nested a type(girl.id) == "string" and girl.id ~= "" check before the existing name and finite stat checks. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round13.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 8 round 5 guarded remote reply tables, pass 9 round 6 checked finite stats and pass 10 round 2 floored status stats; none checked the girl id type.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - DayCycle heartbeat sanitizes dt

- **Fault / gap:** dt = now - t0 went straight into accrued, so a bad clock reading could subtract from the day cycle, stall it forever or poison accrued with NaN.
- **Fix:** Added a finite non-negative dt guard in the Heartbeat after t0 = now that sets dt = 0 before accrued += dt. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round14.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 10 round 1 restored the env fill and drift checks, pass 8 round 12 sanitized non-finite hours and pass 9 round 15 fixed setHour clamp order; none guarded heartbeat dt.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - MoodLight capLight sends negative infinity to zero

- **Fault / gap:** Only NaN was sent to 0 and positive infinity to the cap, so a light with Brightness or Range at -math.huge kept the negative infinite value.
- **Fix:** Changed the Brightness and Range NaN checks to also catch -math.huge and send it to 0, keeping the ~= b and ~= r pinned clauses and the positive infinity cap. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round15.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** Light audit pass 2 round 17 pinned NaN to 0 and positive infinity to the cap, world pass 10 round 18 guarded non-string words and world pass 7 round 18 guarded refresh off; none handled negative infinity.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - PhotoHelper restores prior camera type

- **Fault / gap:** holdCamera forced Scriptable without saving the prior CameraType, and release always set Custom, so a camera that was Follow or Orbital lost its type after a proof shot.
- **Fix:** holdCamera stores the prior CameraType in _G.HG_CAM_TYPE before forcing Scriptable, and releaseCamera clears and restores it when it is not nil or Scriptable, falling back to the pinned Custom line. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round16.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 2 round 7 sanitized shoot inputs, pass 2 round 9 and pass 10 round 9 made rays ignore water, and the round 19 audit only checked release to Custom; none saved and restored the prior type.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - QualityClient setLow requires boolean true

- **Fault / gap:** setLow compared low == on and branched on any truthy value, so setLow(1) or setLow("low") enabled LOW, and setLow(nil) while low was false enabled HIGH instead of no-op.
- **Fix:** Normalized on = on == true at the top of setLow before the low == on check and the LOW branch. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round17.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 9 round 1 pinned panelWidth before placePanel, pass 8 round 3 pinned the ROW declaration, and pass 2 round 5 and pass 7 rounds 7-8 covered low-light math; none normalized the on argument.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - SprintBar guards stamina attribute types

- **Fault / gap:** HG_Stamina and HG_StaminaSeconds went straight to tonumber, so a boolean, table or Instance attribute errored the render-step update before the HUD could fall back.
- **Fix:** Added number or string checks on HG_Stamina and HG_StaminaSeconds before the pinned local value and local seconds finiteNumber(tonumber(...)) calls, with value = 1 and seconds = value * MAX_SECONDS fallbacks, keeping the clamps inside update. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round18.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 8 round 14 guarded a non-BasePart root and pass 1 round 6 added finiteNumber; neither checked the attribute types before tonumber.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - WorldPaint.start is idempotent

- **Fault / gap:** Paint.start had no started flag, so a second call reset its counters and repainted, swept and audited the whole world again.
- **Fix:** Added a module started flag, an early return at the top of Paint.start, and started = true after the audit and total print at the end. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round19.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 10 round 19 and pass 1 round 9 pinned the WorldPaint palette and glass rules; no pass 1-10 round guarded duplicate Paint.start work.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - HudClient panel guards title and lines

- **Fault / gap:** The public HG_panel entry concatenated title and table.concat(lines) without type checks, so a nil/number title or nil/string lines errored or produced a bad panel name.
- **Fix:** Added type(title) ~= "string" -> "Panel" and type(lines) ~= "table" -> {} guards at the top of panel before the name concatenation and table.concat. In BETA and the map copy; both copies byte-identical.
- **Test:** `scripts/test/test_world_pass11_round20.py` failed first (1 failure), then passed (OK).
- **New vs passes 1-10:** World pass 9 round 5 guarded read and compact finite values; no pass 1-10 round checked the public panel title and lines arguments.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out - 20 of 20 pass 11 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing test first (`scripts/test/test_world_pass11_roundNN.py`), a BETA fix synced to the map copy (byte-identical for all SAME files; HoleGrid and SeamFloor keep their map-only branches), a focused test to green, a `world pass 11` ledger row with the real commit hash, proof under `captures/world-audit-pass11/round-NN/` (report.md, evidence.json, checks.log), and a `claim holds;` heading. All TEST ONLY, 0 Studio Play frames, no save or publish. Round hashes: R1 `0c3642d9`, R2 `1bf34f2c`, R3 `b35f1528`, R4 `4bcedf16`, R5 `879b4edd`, R6 `5999225e`, R7 `32817776`, R8 `045fdd0f`, R9 `531d73b6`, R10 `365685a0`, R11 `2a2c3494`, R12 `538bf361`, R13 `e0f6a9c9`, R14 `92408ba6`, R15 `8c0dbb14`, R16 `6b75b55c`, R17 `d203a91b`, R18 `ce272323`, R19 `3ef5c38e`, R20 `1df90792`. Started from newest fetched main `da8f3dac`; after rebases onto newest main each round hash above is the current main hash.
- **Scope and new vs passes 1 to 10:** each round section above names its own new fault. Rounds cover position and type guards (SeamWalk pullOut, Landing heightFor, WalletLogic wallet/kind, SeamRush paid seam, UltimateCinema seconds, Claim restore owner/last, GearPanel girl id, SprintBar stamina attributes, HudClient panel title/lines), strict boolean or flag normalization (PhotoMode HG_PHOTO, HoleGrid walkOnly, QualityClient setLow), idempotence and retry (RusticFinish build retry, RusticLook.start, WorldPaint.start), floor and loop ordering (SeamFloor existing-floor early return, TravelDoors portal dt, DayCycle heartbeat dt), and lighting/camera fixes (MoodLight negative infinity, PhotoHelper prior CameraType). No two rounds share a fault and none repeats a pass 1 to 10 round.
- **Checks:** focused pass 11 rounds R1-R20: 20 tests OK. Pinned focused checks for the touched files (world pass 1/2/7/8/9/10 and map pass 13/19/20, test_stamina, test_round19_audit and test_light_pass2_round17): all OK. `python3 scripts/queue_check.py`: `QUEUE OK (4 queues)`. `python3 scripts/proof_ledger.py --check`: `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2476 rows`. Full suite via `python3 scripts/maintain.py --check`: 5501 tests in 103.364 s, 8 failures, skipped 1836, exit 1. `python3 scripts/maintain.py --write` was NOT run because the full suite is not green.
- **Remaining failures (not pass 11):** none of the 20 `scripts/test/test_world_pass11_roundNN.py` tests fail and no pinned test touched by these fixes fails. The 8 failures are `test_world_pass6_round11` (`Guidance.luau` board pad line owned by another lane), three NPC door clearance tests (`test_npc_pass4_round10`, `test_npc_pass5_round11`, `test_npc_pass9_round11`), `test_r6_audit_round18` closing speed restore, two `test_count_mirror` README/progress count rows, and `test_world_pass3_round19` TalkBox viewport.
- **Next steps:** the Guidance/NPC/R6/TalkBox lanes must fix their own failures; the owner or count-mirror lane runs `python3 scripts/maintain.py --write` and `python3 scripts/maintain.py --check` once the full suite is green; the owner runs the Studio Play checklist on TahaLaptop.
- **Studio Play checklist (owed on TahaLaptop, TEST ONLY):**
  - [ ] Walk a seam and jump from a non-finite/odd start: SeamWalk returns home, SeamFloor keeps an existing floor, HoleGrid fills the route and the floor has no gap.
  - [ ] Trigger photo mode and proof shots: HG_PHOTO responds only to true/false, the camera restores its prior type, and photo mode hides and restores billboards.
  - [ ] Switch quality with G and change settings: LOW reads only a real boolean, panel title and lines do not error, and the HUD reads sane values.
  - [ ] Use a travel door, open a seam rush and run the rustic finish: doors/rush/finish build once only, no duplicate loops and no paid seam errors.
  - [ ] Check DayCycle, MoodLight and landing: no negative infinite light values, heartbeat steps stay finite, and landing height reads 0 for bad speed.
