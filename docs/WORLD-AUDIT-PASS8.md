# WORLD-AUDIT-PASS8 - world / walk-around lane, Pass 8

Pass 8 of the world / walk-around lane, starting from current main after pass 7 close-out. All passes stay TEST ONLY; the Studio Play checklist stays owed on TahaLaptop.

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and other lanes' files untouched.
- **Baseline:** v794, R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15.
- **Method:** 20 fresh rounds in scope: HUD, buttons, solid collision, too-bright white lights (spawn and seams), prompts, travel doors and FallSave. Each round writes a failing test first, makes a real fix, runs the focused test to green, syncs the map copy byte-identical, records the round here, adds a `docs/PROOF-LEDGER.md` row, records proof under `captures/world-audit-pass8/round-NN/`, posts a `FROM: BUCK` `claim holds;` heading, and pushes to `main`.

## Round 1 - UltimateBar finished outcome returns to the bar

- **Fault / gap:** After an ultimate cinematic finished, the done callback wrote the outcome straight into the bar label, while `draw()` still cached the old bar text in `lastText`. Every later 0.2 s tick found `text == lastText` and never repainted, so the final bar stayed stuck on the outcome string instead of returning to `FINAL n%`.
- **Fix:** Added a 3.0 s `OUTCOME_HOLD` with `outcomeText`/`outcomeUntil`; `draw()` now shows the outcome while the hold is live and clears it after, and the done callback sets the outcome, clears `lastText` and calls `draw()` in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round01.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - UltimateBar tap is refused while the ultimate cinema plays

- **Fault / gap:** The V key checked `not Cinema.playing()`, but the bar's `Press` button called `fire()` directly. Tapping the bar during a running cinematic asked the server to fire again.
- **Fix:** Added the `if Cinema.playing() then return end` guard at the top of `fire()` before the remote lookup, keeping the V key guard, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round02.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - QualityClient setLow sees the real ROW and paintRow

- **Fault / gap:** `ROW` and `paintRow` were declared after `setLow`, so the closure read different (global) names. Pressing G while the settings panel was open toggled quality without repainting the QUALITY/HIGH/LOW row.
- **Fix:** Declared `local ROW = nil` and `local paintRow` before `setLow`, assigned `paintRow = function()` later and removed the duplicate `local ROW` declaration in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round03.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - BagClient survives a missing camera and rebinds the viewport

- **Fault / gap:** `BagClient` read `workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize")` directly at load, which errors when no camera exists yet and never follows a camera swap; `fitWidth` also passed a NaN or infinite viewport width straight into `math.max`/`HudLayout.bagWidth`.
- **Fix:** Added `finiteNumber` for viewport and panel widths, and a `bindCamera` that guards a nil camera, disconnects the old viewport connection and follows `CurrentCamera` changes in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round04.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - GearPanel guards non-table remote replies

- **Fault / gap:** The FIT, EQUIP BEST and TAKE ALL OFF buttons read `fresh.line` whenever `InvokeServer` succeeded. A nil or non-table reply made the button handler error instead of leaving the status line alone.
- **Fix:** Guarded all three reply paths with `type(fresh) == "table"` before `applyState` and the `.line` status read in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round05.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - GuidePanel rebinds its viewport listener on camera swap

- **Fault / gap:** `GuidePanel` connected its `ViewportSize` listener only to the camera present when the script loaded. A camera appearing later or swapping stopped the guidebook panel and GUIDE button from re-fitting on resize.
- **Fix:** Added `bindCamera` with a `guideViewportConn` that disconnects the old listener and follows `CurrentCamera`, then runs `fit()` and `placeButton()`, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round06.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - GuidePanel guards malformed state fields

- **Fault / gap:** A Guide reply with a non-table `state.pages`, `chips` or `owned`, a non-finite `shards`, or a non-string `line` could error in `pageState`, `draw` or `buyFloor` (ipairs, subtraction, `%d`, Color3.fromRGB or the status assignment).
- **Fix:** Guarded pages and entry shape, clamped bad shards to 0, validated chip RGB channels before Color3, guarded owned, and stringified the reply line in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round07.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - TalkBox.hide survives a missing box

- **Fault / gap:** Every escape path calls `TalkBox.hide()`; it guarded its box writes but then read `box:SetAttribute(...)` unconditionally, so a call before the box existed errored.
- **Fix:** Added an early `if not box then return end` at the top of `TalkBox.hide()` in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round08.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - PhotoModeClient tracks the PlayerGui watcher separately

- **Fault / gap:** Photo mode only connected `PlayerGui.ChildAdded` inside `if #watchConns == 0`. If the first `hide()` ran before PlayerGui existed, the workspace watcher filled the list and a later hide never watched new ScreenGuis.
- **Fix:** Added a separate `guiConn` that connects the PlayerGui watcher whenever the gui is present and not already bound, and disconnects and clears it in `show()` in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round09.py` failed first (1 failure), then passed (OK).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - SeamWalk rejects non-finite positions and steps

- **Fault / gap:** Restored the skipped pass 14 safety guards: `clearance(NaN, z)` returned `math.huge` (reads clear of every seam), `next` with a NaN or infinite step returned NaN coordinates instead of hold, and `pullOut` from a non-finite position walked NaN rings instead of returning the home point.
- **Fix:** Added the non-finite early returns in `SeamWalk.clearance` (0), `SeamWalk.next` (hold at start) and `SeamWalk.pullOut` (home point with its clearance) in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round10.py` failed first (1 failure), then passed (OK); existing seam walk test OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - AreaLight rig check excludes its own parts from the floor ray

- **Fault / gap:** `Light.check()` cast a bare downward ray from each rig light. Any rig part or mist slab under it counted as a floor, so the check could pass a floating light; water and non-colliding hits were also included.
- **Fix:** Built one `RaycastParams` excluding `folder`, with `RespectCanCollide` and `IgnoreWater`, and passed it to the floor ray in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round11.py` failed first (1 failure), then passed (OK); pass 1 light cap test OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - DayCycle guards non-finite hours

- **Fault / gap:** `DayCycle.preset(NaN)` returned a NaN-hour preset (NaN sky and ambient values), `setHour(NaN)` stored NaN and `start()` with a NaN or infinite HOLD attribute began the clock at NaN. Light constants and palette were left untouched.
- **Fix:** Added finite fallbacks: preset to 0, setHour to 12 and start HOLD to 8.0 in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round12.py` failed first (1 failure), then passed (OK); pass 1 DayCycle test and day cycle suite OK (skipped=7).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - FindGround.start is idempotent and leaves retry open

- **Fault / gap:** Restored the skipped pass 12/15 guard: a second `Ground.start()` destroyed and rebuilt `HG_FindGround` again (duplicate steps and lips if called twice).
- **Fix:** Added `local started = false`, an early return at the top of `Ground.start()` and `started = true` after `_ = IN`, so a throw during the build leaves the guard open for retry, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round13.py` failed first (1 failure), then passed (OK); pass 7 FindGround tests OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - SprintBar rejects a non-BasePart root before Adornee

- **Fault / gap:** `SprintBar.update` assigned `billboard.Adornee = root` when a child named `HumanoidRootPart` was not a BasePart, which errors each rendered frame on a malformed character.
- **Fix:** Added an `IsA("BasePart")` check that nils a bad root before the Adornee write and the early return, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round14.py` failed first (1 failure), then passed (OK); pass 1 SprintBar, round 4 audit and UI contract tests OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - UltimateCinema requires a BasePart root and finite positive Health

- **Fault / gap:** `Cinema.play` read `root.Position` and camera state after checking only that `HumanoidRootPart` existed, and accepted a NaN Health because `NaN <= 0` is false.
- **Fix:** Added an `IsA("BasePart")` root check and a typed finite positive `Humanoid.Health` guard before any camera or state write, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round15.py` failed first (1 failure), then passed (OK); pass 7 duration guard and pass 8 UltimateBar tests OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - SeamRush.publish sanitizes a non-finite left

- **Fault / gap:** `publish` passed `left` straight into `math.floor` and `Rush_Left`, so a NaN or infinite timer wrote a broken Rush_Left attribute (or errored) to every player.
- **Fix:** Added `shownLeft` with a finite number fallback of 0 before the player loop and used it for the Rush_Left attribute in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round16.py` failed first (1 failure), then passed (OK); pass 2 beacon glare test OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - SeamRush.giveHeavyCore requires a BasePart root

- **Fault / gap:** `giveHeavyCore` checked only for a child named `HumanoidRootPart`. A non-BasePart root reached the CFrame multiply and weld Part0 and errored.
- **Fix:** Added `root:IsA("BasePart")` to the early return before the core is built, in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round17.py` failed first (1 failure), then passed (OK); round 16 and pass 2 SeamRush tests OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TravelDoors.joinSource rejects non-finite source ids

- **Fault / gap:** Restored the skipped pass 15 guard: `joinSource` accepted `tonumber(tele.from)` and `tonumber(SourcePlaceId)` values of NaN or infinity and stored them as BETA_ArrivalFrom instead of treating them as an unknown source.
- **Fix:** Added the finite guard after each parse and reset a bad value to 0 in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round18.py` failed first (1 failure), then passed (OK); pass 7 travel tests OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - VillageReveal clamps the parsed core tier

- **Fault / gap:** `show()` took the digits from the toast straight into `string.format("tier %d of %d", tier, ...)` and pair lookups; a huge digit string parsed to infinity or an out-of-range tier and could error or index nil.
- **Fix:** Added a finite guard falling back to 1 and clamped `math.floor(tier)` to the smaller of `#TIER_COLORS` and `#Config.tierWeights` before formatting, colour lookup and odds in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round19.py` failed first (1 failure), then passed (OK); pass 2, pass 6 and pass 7 VillageReveal tests OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - GearPanel sanitizes socket row fields

- **Fault / gap:** Gear rows passed remote socket fields straight into `string.upper`, `Text`, `Color3` background and `%d` formatting; a malformed `part`, `stat`, `grade`, `label`, `colour`, `value` or `carried` could error or blank a row.
- **Fix:** Added typed defaults for strings, `Color3` fallback for colour, and finite integer sanitizing for value and carried before building or updating the row in BETA and the map copy.
- **Test:** `scripts/test/test_world_pass8_round20.py` failed first (1 failure), then passed (OK); round 5 and UI contract tests OK.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out - 20 of 20 pass 8 rounds fixed

- **Status:** 20 of 20 rounds done, each with a failing test first, a BETA fix synced byte-identical to the map copy, a focused test to green, a `world pass 8` ledger row with the real commit hash, proof under `captures/world-audit-pass8/round-NN/`, and a `claim holds;` heading. All TEST ONLY, 0 Studio Play frames, no save or publish.
- **Scope:** HUD, buttons, prompts, camera rebinds, solid collision/ground helpers, spawn and seam lighting guards, travel doors and FallSave-adjacent safety. Rounds 10, 13 and 18 restored skipped pass 12/14/15 safety guards as fresh pass 8 fixes; no palette or light constants were changed.
- **Checks:** focused pass 8 rounds R1-R20: 20 tests OK. `python3 scripts/queue_check.py`: QUEUE OK (4 queues). `python3 scripts/proof_ledger.py --check`: OK (0 PLAY FRAME rows, 2016 TEST ONLY rows). Full suite: 5020 tests in 86.776s, 0 failures, skipped 1836. `python3 scripts/maintain.py --check`: OK (5020 tests; progress feed, docs and links consistent; Pillow is an optional missing library note). `python3 scripts/maintain.py --write`: ran because the full suite is green; mirrored 5020 tests and left progress feed, docs and links consistent.
- **Studio Play checklist (owed on TahaLaptop, TEST ONLY):**
  - [ ] Open SETTINGS and press G: QUALITY/HIGH/LOW row repaints; open the bag at a narrow width: bag stays inside the panel rule and follows camera changes.
  - [ ] Open GUIDE and a girl card: resize/rotate screen with a camera swap, open/close the guidebook and card without Output errors; FIT, EQUIP BEST and TAKE ALL OFF status lines stay clean.
  - [ ] Press E at a villager: talk box opens and hides on Escape/outside tap with no Output error; press P twice: billboards, prompts and HUD return; new ScreenGui during photo mode hides.
  - [ ] Walk the seam floor and pay out a seam rush: creatures stay clear of seams, the rush timer reads a number, and the heavy core follows behind the character.
  - [ ] Take a travel door out and back: arrival is in front of the doors with a real source id in BETA_ArrivalFrom; the seam floor and bright lights are re-checked on TahaLaptop.
  - [ ] Re-check all items in Studio Play on TahaLaptop; 0 Play frames recorded here.
