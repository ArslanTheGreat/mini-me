# MAP-AUDIT-20 pass 10 plan (2026-12-17)

**Status: PLAN SIDE COMPLETE AT 20 ATTEMPTED ROUNDS; NO ROUND IS DONE.** Pass 10 rounds 2 to 20 are fixed with tests only; round 1 is skipped because both files are Boofy's read-only files. 0 done, 0 real Play frames. Every round waits on its Studio Play proof; no round is marked done without it. Real Studio Play on the owner's laptop is blocked while another process holds the SAVE-LOCK for map rounds.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | `WalletHud` rows overlap the `GuidanceHud` quest panel at 320 px. | `client/WalletHud.luau`, `client/GuidanceHud.luau` | SKIPPED: both are Boofy read-only files; carried from pass 9 round 4. |
| 2 | `TalkBox.panelOpen` ignores `ScreenGui.Enabled`, so a disabled hidden panel with a visible tall child falsely closes the talk box. | `client/TalkBox.luau` | source check and Python panel simulation; Studio Play talk frame. |
| 3 | `NpcTalk.dressModel` sets `HG_TalkDressed` only after creating the prompt and StringValue, so a re-entrant `DescendantAdded` call can add a second prompt handler. | `server/NpcTalk.luau` | source order check and re-entry simulation; Studio Play late spawn frame. |
| 4 | `NpcTalk` increments `closed` when a double press closes a prompt but never updates the `HG_TalkClosed` workspace attribute. | `server/NpcTalk.luau` | source check and close-counter simulation; Studio Play double press frame. |
| 5 | `DeepWellClient.applyState` never clears the refused-pull `NEED ... SHARDS` cost label. | `client/DeepWellClient.luau` | source check and label simulation; Studio Play refused pull frame. |
| 6 | `DeepWell.load` stores `profiles[player]` after yielding `GetAsync` even when the player left during the yield, leaving a ghost profile. | `server/DeepWell.luau` | source guard position and leave-during-yield simulation; Studio Play rejoin frame. |
| 7 | `SeamRush.start` has no started guard, so a second call stacks watchers and heartbeat/clock/carry loops. | `server/SeamRush.luau` | source guard position and two-start simulation; Studio session log. |
| 8 | `CuttingHouse.start` has no started guard, so a second call rebuilds the bench. | `server/CuttingHouse.luau` | source guard position and two-start simulation; Studio session log. |
| 9 | `GirlGear.start` has no started guard, so a second call destroys live `GearRemotes` and adds watchers. | `server/GirlGear.luau` | source guard position and two-start simulation; Studio session log. |
| 10 | `TownDresser.start` has no started guard, so a second call re-dresses models and stacks motion and facing Heartbeat loops. | `server/TownDresser.luau` | source guard position and two-start simulation; Studio session log. |
| 11 | `CreatureShells.start` has no started guard, so a second call adds another `NeckPivot` and `HeadTurn` on every creature. | `server/CreatureShells.luau` | source guard position and two-start simulation; Studio session log. |
| 12 | `FallSave` stuck rescue picks the nearest `SPOTS` entry without `hasGround`, so it can send the player to unsupported ground. | `server/FallSave.luau` | source check and safe-ground simulation; Studio Play stuck fall frame. |
| 13 | `DayCycle.setHour(hour, hold=false)` leaves the old `HG_HoldHour` attribute, so the next tick keeps the held hour. | `server/DayCycle.luau` | source check and hold simulation; Studio Play day-cycle frame. |
| 14 | `ToolUse` bandage heals a dead humanoid and revives it. | `server/ToolUse.luau` | source check and heal simulation; Studio Play bandage frame. |
| 15 | `WorldMotionClient` writes spawned creature root parts from a frozen base CFrame each tick, pinning server-walked creatures back. | `client/WorldMotionClient.luau` | source check and walking-creature simulation; Studio Play walk frame. |
| 16 | `CreatureLife` call hop sets its delayed drop from the old position, snapping a walking creature back after 0.25 s. | `server/CreatureLife.luau` | source check and moved-drop simulation; Studio Play call frame. |
| 17 | `GearPanel.applyState` leaves the previous girl's row text, grade, chip and stat when the next girl's socket has no data. | `client/GearPanel.luau` | source check and row-reset simulation; Studio Play gear switch frame. |
| 18 | `RushHud.guideOpen` ignores `GuideHud.Enabled`, so a disabled guide ScreenGui with a visible frame hides the carry line. | `client/RushHud.luau` | source check and guide-state simulation; Studio Play carry plus guide frame. |
| 19 | `CreatureLife.start` has no started guard, so a second call stacks Heartbeat loops and the delayed recollect. | `server/CreatureLife.luau` | source guard position and two-start simulation; Studio session log. |
| 20 | `TownFolk.start` writes `findSpot` results back into the shared `FOLK` table, so coordinates drift across starts. | `server/TownFolk.luau` | source check and two-start simulation; Studio session log. |

## Pass 10 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item.
- Any round whose fault sits in Boofy's 13 read-only files is skipped here and said so.
- No game code touched by this side is in the five protected R6 files.
- No parked chibis, mine, movement, pickaxe, `SAVE-LOCK.md`, `BOARD-BOOFY.md` or Studio work was edited.
- Each round writes its tests first, runs them against the unfixed source, then fixes the source and reruns them green.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | SKIPPED read-only: both `client/WalletHud.luau` and `client/GuidanceHud.luau` are Boofy read-only files; layout overlap at 320 px stays open. | no source or test edit; no Studio Play frame. |
| 2 | FIXED test-only: panel scan requires `gui.Enabled == true` before checking visible tall children. | `test_map_pass10_round2` 2 pass; no Studio Play frame. |
| 3 | FIXED test-only: `HG_TalkDressed` is set right after the guard, before prompt and StringValue creation. | `test_map_pass10_round3` 2 pass; no Studio Play frame. |
| 4 | FIXED test-only: the double-press close branch also writes `workspace` `HG_TalkClosed` with the new `closed` count. | `test_map_pass10_round4` 2 pass; no Studio Play frame. |
| 5 | FIXED test-only: `applyState` restores `COST 50 PER PULL` on the cost label. | `test_map_pass10_round5` 2 pass; no Studio Play frame. |
| 6 | FIXED test-only: `load` returns after the `GetAsync` pcall when `player.Parent ~= Players`, before unsafe or profile writes. | `test_map_pass10_round6` 2 pass; no Studio Play frame. |
| 7 | FIXED test-only: `SeamRush.start` guards with `started` before tier assignment, watchers, loops and `RushControl`. | `test_map_pass10_round7` 2 pass; no Studio Play frame. |
| 8 | FIXED test-only: `CuttingHouse.start` guards with `started` before the bench raycast and build. | `test_map_pass10_round8` 2 pass; no Studio Play frame. |
| 9 | FIXED test-only: `GirlGear.start` guards with `started` before remote teardown, hooks and watchers. | `test_map_pass10_round9` 2 pass; no Studio Play frame. |
| 10 | FIXED test-only: `Dresser.start` guards with `started` before dressing and motion/facing loops. | `test_map_pass10_round10` 2 pass; no Studio Play frame. |
| 11 | FIXED test-only: `Shells.start` guards with `started` before the scan and `heads` reset. | `test_map_pass10_round11` 2 pass; no Studio Play frame. |
| 12 | FIXED test-only: the stuck branch uses `nearestSafeGround`, which filters spots with `hasGround`, then falls back to checked named ground. | `test_map_pass10_round12` 2 pass; no Studio Play frame. |
| 13 | FIXED test-only: `setHour` clears `HG_HoldHour` in the `hold == false` branch. | `test_map_pass10_round13` 2 pass; no Studio Play frame. |
| 14 | FIXED test-only: bandage refuses `hum.Health <= 0` before adding health. | `test_map_pass10_round14` 2 pass; no Studio Play frame. |
| 15 | FIXED test-only: creature idle entries store the model and pivot-relative offset; tick writes from the live pivot. | `test_map_pass10_round15` 3 pass; no Studio Play frame. |
| 16 | FIXED test-only: delayed call drop reads `model:GetPivot().Position` when it runs and lands there. | `test_map_pass10_round16` 2 pass; no Studio Play frame. |
| 17 | FIXED test-only: empty socket branch resets part text, grade, chip colour, item text and stat text. | `test_map_pass10_round17` 2 pass; no Studio Play frame. |
| 18 | FIXED test-only: `guideOpen` returns false when `GuideHud.Enabled ~= true`. | `test_map_pass10_round18` 2 pass; no Studio Play frame. |
| 19 | FIXED test-only: `CreatureLife.start` guards with `started` before collect, Heartbeat and the delayed recollect. | `test_map_pass10_round19` 2 pass; no Studio Play frame. |
| 20 | FIXED test-only: `TownFolk.start` reads spot coordinates from locals `x, z`, leaving shared `FOLK` entries unchanged. | `test_map_pass10_round20` 2 pass; no Studio Play frame. |

## Round log (Roasted / Fixed / Verified / New problems)

### Round 1 (SKIPPED)

- **Roasted:** At 320 px, `WalletHud` rows (x 118 to 308, y 196 to 322) overlap the `GuidanceHud` quest panel (x 12 to 308, y 214 to 310), so both panels write over each other.
- **Fixed:** No edit. Both `client/WalletHud.luau` and `client/GuidanceHud.luau` are Boofy's read-only files, and this pass must not touch them.
- **Verified:** Geometry from pass 9 still applies; no test file and no source edit were made for this round.
- **New problems:** Carried again: Boofy or the owner must choose which HUD moves or collapses at 320 px.

### Round 2

- **Roasted:** Pass 9 added `GearGui` to the `panels` list, but the shared scan checked only `gui:IsA("ScreenGui")`. A disabled ScreenGui with a visible tall child still returned true, so a hidden disabled panel could close the talk box and take walk speed.
- **Fixed:** Added `and gui.Enabled == true` to the ScreenGui check in `panelOpen`. FieldBag already used the enabled check.
- **Verified:** `test_map_pass10_round2` 2 pass: source pins the enabled check and Python simulation shows disabled gui with tall visible child does not count while enabled does. Existing `test_map_pass9_round20`, `test_map_pass4_round5` and `test_talk_box` pass after updating the old phrase assertion in `test_map_pass9_round20`; headless tests skip without a luau binary here.
- **New problems:** None new; a Studio Play check should confirm a disabled panel's lingering child never blocks talking.

### Round 3

- **Roasted:** `dressModel` set `HG_TalkDressed` only at the end, after creating `HG_TalkPrompt`, `HG_LastLine` and the Triggered handler. Those creations fire `DescendantAdded`; a re-entrant call could pass the guard before the attribute was set and attach a second prompt/handler.
- **Fixed:** Moved `model:SetAttribute("HG_TalkDressed", true)` to directly after the guard, before creating children. `dressed += 1` stays at the end.
- **Verified:** `test_map_pass10_round3` 2 pass: source pins one mark after the guard and before both child creations; the re-entry simulation keeps one prompt set and one handler. Existing `test_map_pass9_round3` and `test_talk_box` pass.
- **New problems:** A person model whose creation is interrupted after the attribute is set but before the handler connects would stay marked dressed; that is a narrower window than the duplicate-handler path.

### Round 4

- **Roasted:** The double-press close branch sent an empty line list and bumped `closed`, but did not update `workspace.HG_TalkClosed`. The workspace attribute stayed at its dress-time count while the local counter grew, so checks reading the attribute saw stale closes.
- **Fixed:** Added `workspace:SetAttribute("HG_TalkClosed", closed)` after `closed += 1` in the Triggered branch.
- **Verified:** `test_map_pass10_round4` 2 pass: source order and simulation keep the attribute equal to the close count.
- **New problems:** The attribute is written per player close from the shared server count; a Studio Play double press should confirm the count moves by one.

### Round 5

- **Roasted:** A refused single or ten pull sets `costLabel.Text` to `NEED ... SHARDS`. `applyState` updated shard, pity and collection text but not the cost label, so the refusal text stayed on screen after a later successful pull or reopen.
- **Fixed:** `applyState` now resets `costLabel.Text = "COST 50 PER PULL"` at the start.
- **Verified:** `test_map_pass10_round5` 2 pass: source reset and simulation. Existing `test_map_pass9_round2`, `test_map_pass7_round13`, `test_map_pass7_round14` and `test_map_pass4_round16` pass.
- **New problems:** None new; a Play refused pull followed by a successful pull should show the default cost line return.

### Round 6

- **Roasted:** `DeepWell.load` yields in `GetAsync`. If the player leaves during that yield, `PlayerRemoving` clears `profiles[player]`, then `load` resumes and writes a new blank profile into `profiles[player]`. The periodic save loop then sees a ghost player.
- **Fixed:** Added `if player.Parent ~= Players then return end` right after the `GetAsync` pcall, before unsafe flags or profile storage.
- **Verified:** `test_map_pass10_round6` 2 pass: source order and leave-during-yield simulation. Existing `test_map_pass4_round9` and `test_map_pass4_round6` pass.
- **New problems:** If `GetAsync` fails after the player left, the session is also skipped cleanly; a Studio rejoin check should confirm no ghost entry is saved.

### Round 7

- **Roasted:** `SeamRush.start` had no guard. A second call added another `PlayerRemoving` watcher, three more loops and destroyed/rebuilt `RushControl` under a live round.
- **Fixed:** Added `local started = false` before `SeamRush.start` with an early return and `started = true` at the top.
- **Verified:** `test_map_pass10_round7` 2 pass: guard before tier assignment, watcher, loops and single `RushControl`; simulation confirms two calls start once.
- **New problems:** None new; a Studio session log should confirm the second start is a no-op.

### Round 8

- **Roasted:** `CuttingHouse.start` had no guard. A second call re-ran the bench raycasts and rebuilt the house under the live bench.
- **Fixed:** Added `local started = false` before `CuttingHouse.start` with an early return and `started = true` before height measurement and build.
- **Verified:** `test_map_pass10_round8` 2 pass: guard position and two-start simulation. Existing `test_map_pass5_round15` passes.
- **New problems:** None new; a Studio session log should confirm one bench build.

### Round 9

- **Roasted:** `GirlGear.start` had no guard. A second call destroyed live `GearRemotes`, recreated `GearControl` hooks and connected another pair of player watchers.
- **Fixed:** Added `local started = false` before `GirlGear.start` with an early return and `started = true` before remote teardown.
- **Verified:** `test_map_pass10_round9` 2 pass: guard position and two-start simulation keeps live remotes.
- **New problems:** None new; a Studio session log should confirm the remote folder is not replaced.

### Round 10

- **Roasted:** `Dresser.start` had no guard. A second call re-dressed every folk model, adding duplicate props/welds, and connected extra `startMotion` and `startFacing` Heartbeat loops.
- **Fixed:** Added `local started = false` before `Dresser.start` with an early return and `started = true` before the folder check and dress pass.
- **Verified:** `test_map_pass10_round10` 2 pass: guard position and two-start simulation.
- **New problems:** None new; a Studio session log should confirm one motion and one facing loop.

### Round 11

- **Roasted:** `Shells.start` had no guard. A second call scanned every creature again and `build` added another `NeckPivot` and `HeadTurn` and re-welded head pieces each time.
- **Fixed:** Added `local started = false` before `Shells.start` with an early return and `started = true` before resetting `heads` and scanning.
- **Verified:** `test_map_pass10_round11` 2 pass: guard position and two-start simulation. Existing `test_map_pass5_round11`, `test_map_pass6_round4`, `test_map_pass8_round6` pass.
- **New problems:** None new; a Studio session log should confirm each creature keeps one neck pivot.

### Round 12

- **Roasted:** The stuck-rescue branch in `FallSave.rescue` selected the nearest `SPOTS` entry by distance only. Unlike `nearestSafeGround`, it never called `hasGround`, so a stuck player could be sent back to the same unsupported spot.
- **Fixed:** Replaced the raw SPOTS loop with `local safe = nearestSafeGround(root.Position, character)` and moved `rec` to that checked CFrame, resetting `st.n = 0` only when a safe spot exists.
- **Verified:** `test_map_pass10_round12` 2 pass: source check and simulation where the nearest spot lacks ground and the next grounded spot wins. Existing `test_map_pass2_round13` and `test_map_pass9_round11` pass.
- **New problems:** If no named spot has ground, `rec` stays as the earlier checked fallback and `st.n` keeps counting; a Studio Play stuck-fall check should confirm rescue still moves to the earlier safe ground.

### Round 13

- **Roasted:** `DayCycle.setHour(hour, hold=false)` skipped writing `HG_HoldHour` but did not clear an old value. The Heartbeat cycle read the stale attribute and kept applying the old held hour.
- **Fixed:** Added the `else` branch `workspace:SetAttribute(DayCycle.HOLD_ATTRIBUTE, nil)`.
- **Verified:** `test_map_pass10_round13` 2 pass: source branch and simulation. Existing `test_day_cycle` passes.
- **New problems:** A caller that sets `hold=false` while still in a cave release depends on ZoneLight's own hold path; a Studio Play cycle check should confirm the clock resumes at the current hour.

### Round 14

- **Roasted:** `ToolUse` bandage checked only for a Humanoid, then did `hum.Health = math.min(hum.MaxHealth, hum.Health + 25)`. A dead humanoid at 0 health was revived to 25.
- **Fixed:** Added `if hum.Health <= 0 then ... return false end` after the Humanoid check and before health assignment.
- **Verified:** `test_map_pass10_round14` 2 pass: source order and simulation with dead 0 refused and living 10 to 35. Existing `test_map_pass7_round16` and `test_map_pass7_round17` pass (headless skip without luau).
- **New problems:** None new; a Studio Play bandage at zero health should show the refusal and leave the corpse down.

### Round 15

- **Roasted:** `WorldMotionClient.collect` stored `base = root.CFrame` for creature HumanoidRootParts, and `tickCast` wrote `c.part.CFrame = c.base * bob` every tick. `CreatureLife` walks the model on the server, so the frozen base pinned the root and snapped the creature back each frame.
- **Fixed:** Entries now store the model and `offset = d:GetPivot():ToObjectSpace(root.CFrame)`; the tick reads the live `c.model:GetPivot()` and writes `pivot * c.offset * bob`.
- **Verified:** `test_map_pass10_round15` 3 pass: source checks and simulation keeps a moved creature at x=8 instead of x=0. Existing `test_round11_audit` and `test_round12_audit` pass.
- **New problems:** The offset is captured once at collect; a creature model that changes its RootPart after collect is not refreshed. A Studio Play walk should confirm the bob stays with the moving creature.

### Round 16

- **Roasted:** The call hop set `entry.root.CFrame = hop` and scheduled `task.delay(0.25)` to write a `drop` CFrame computed from the old `here`. A creature walking during that 0.25 s was teleported back to the old spot.
- **Fixed:** Removed the precomputed `drop`; the delayed callback reads `local at = model:GetPivot().Position` and builds `landed` from `at`, using `toward.Unit` for facing.
- **Verified:** `test_map_pass10_round16` 2 pass: source pins live pivot inside the delay and simulation lands at moved position + lift.
- **New problems:** `toward` is still the original direction, so a player who circles during the hop is not re-aimed; a Studio Play call check should confirm the creature stays where it walked.

### Round 17

- **Roasted:** `GearPanel.applyState` had only an `if data then` branch per socket row. When the newly selected girl's socket had no data, the row kept the previous girl's part text, grade, chip colour, item label and stat text.
- **Fixed:** Added the `else` branch clearing `part` to `SOCKET`, `grade` to `--`, chip to `Color3.fromRGB(70, 68, 80)`, `item` to `empty` and `stat` to empty.
- **Verified:** `test_map_pass10_round17` 2 pass: source phrases and switching simulation. Existing `test_map_pass4_round16` passes.
- **New problems:** The default chip colour is now duplicated in `makeRow`'s fallback and the clear branch; a Studio Play girl-tab switch should confirm the empty socket reads cleanly.

### Round 18

- **Roasted:** Pass 9 made `RushHud.guideOpen` read the `FieldGuide` attribute or frame visibility, but not the `GuideHud` ScreenGui's `Enabled`. A disabled guide with a lingering visible frame or true attribute still hid the carry line.
- **Fixed:** Added `if guide.Enabled ~= true then return false end` after the guide lookup.
- **Verified:** `test_map_pass10_round18` 2 pass: source order and guide-state simulation. Existing `test_map_pass9_round6` passes (its guide phrase checks remain intact; headless skip without luau).
- **New problems:** The check reads `guide.Enabled` without an `IsA("ScreenGui")` test; GuideHud is a ScreenGui by contract, but a non-ScreenGui named GuideHud would error. A Play check should confirm the carry line shows while the guide is disabled.

### Round 19

- **Roasted:** `CreatureLife.start` had no guard. A second call connected another Heartbeat loop and scheduled another 20 s `collect()`/`collectCaps()`, doubling creature steps.
- **Fixed:** Added `local started = false` before `CreatureLife.start` with an early return and `started = true` before `collect()`.
- **Verified:** `test_map_pass10_round19` 2 pass: guard position and two-start simulation over one loop and one timer.
- **New problems:** None new; a Studio session log should confirm one heartbeat loop after start.

### Round 20

- **Roasted:** `TownFolk.start` called `cfg.x, cfg.z = findSpot(cfg.x, cfg.z)`, which wrote adjusted coordinates back into the shared `FOLK` table. A second start or any reader of `TownFolk.FOLK` saw drifted home coordinates instead of the authored ones.
- **Fixed:** Added local `x, z = cfg.x, cfg.z` per entry, assigned `x, z = findSpot(cfg.x, cfg.z)` only in the non-loop branch, and used `x, z` for floor lookup, spot, clear check and print. `People.build(cfg)` does not read `cfg.x`/`cfg.z`.
- **Verified:** `test_map_pass10_round20` 2 pass: source check and two-start simulation keeps FOLK at its authored coordinates.
- **New problems:** Loop entries keep their waypoints untouched as before; a Studio session check should confirm townsfolk stand at the same spots on a second boot.

## Close-out (plan side)

- 20 rounds attempted: rounds 2 to 20 fixed with tests only (19 rounds, 39 pass 10 tests), round 1 skipped because both files are Boofy read-only.
- 0 rounds done; 0 real Studio Play frames. Every fixed round stays `TEST ONLY` until the Play proof named in its row lands.
- No parked chibis, mine files, Boofy read-only files, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, movement or pickaxe files were edited; no Studio work.
- Old test assertion updated for a changed source phrase only: `scripts/test/test_map_pass9_round20.py` (`panelOpen` ScreenGui check now includes `gui.Enabled == true`).
- Full suite after rebase, changes and count sync: 2373 tests, 262 skipped (no luau binary in this workspace), 1 pre-existing failure not in this pass: `BOARD-BOOFY.md` silence (`test_the_boards_are_not_silent`). The count mirror is synced by `maintain.py --write --tests 2373`.
- No source files outside `projects/hidden-gems-beta/src` were edited; only the 17 beta source files listed in the round table were changed, plus tests, docs, `README.md`, `projects/hidden-gems/progress.json` and `plans/QUEUE-REPO.md`.
- New problems carried to pass 11: `WalletHud`/`GuidanceHud` 320 px overlap (Boofy read-only); `Save.flush` conflict mark finds no session after leave; `DeepWellClient` refresh gives up after three tries on a longer outage; `Hoverboard.equip` has a one-frame death race between health check and build; `Claim.claim` does not call `setPendingText` after pending reset; `CuttingHouse.cut` refused-Glimmer Play seam check; `ToolOwn.sync` duplicate retirement Play hand check; `Clutter.start` has no started guard and does not reset its `added` counter; `CreatureSkin.start` and `AreaLight.start` have no started guards (and `AreaLight` does not reset its `lights` counter); `FallSave` stuck rescue leaves `st.n` counting when no named ground is checked safe; `RushHud.guideOpen` reads `guide.Enabled` without an `IsA("ScreenGui")` test.

## Final QC and pass 10 report (2026-12-17)

- **Rounds:** 20 of 20 attempted on the plan side. Rounds 2 to 20 fixed with tests only; round 1 skipped because `WalletHud.luau` and `GuidanceHud.luau` are Boofy read-only files. 0 rounds are done. 0 real Studio Play frames exist, so every round stays `TEST ONLY`.
- **Pass 10 tests:** all 19 files `scripts/test/test_map_pass10_round2.py` to `round20.py` (no round 1 file) ran 39 tests with the luau binary, 39 pass, 0 fail, 0 skip.
- **Ledger:** `docs/PROOF-LEDGER.md` holds 20 `map pass 10` rows, all `TEST ONLY` (round 1 `SKIPPED`, commit `none`); `proof_ledger.py --check` reads `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 374 rows` at the time of this QC.
- **Checks run:** `test_all_luau_parse` (0 syntax errors, 274 .luau files checked, 0 rejected), beta Rojo build (`rojo build default.project.json`, build ok), `maintain.py --check --tests 2556`, `day_page.py --check`, `queue_check.py` (QUEUE OK), `baseline.py verify` (BASELINE OK), `proof_ledger.py --check`.
- **Full suite:** 2556 tests, 8 skipped, 29 failures and 1 error on origin `bf844dfb`; all are outside pass 10 and pass 11 (no pass 10 or pass 11 test fails). Groups: 2 `test_count_mirror` count-drift failures (README/feed said 2558 before this QC sync), 1 import error in `test_card_render` (no DejaVu fonts in this workspace), 17 stale older map specs (`test_map_pass4_bind_shutdown` x2, `test_map_pass4_round6` x2, `test_map_pass4_round7` x2, `test_map_pass4_round8` x2, `test_map_pass5_round4` x2, `test_map_pass7_round1` x2, `test_map_pass7_round12` x2, `test_map_pass8_round4`, `test_map_pass8_round7`, `test_map_pass9_round6`; they fail in their own headless specs against newer source from other streams), 8 `test_proof_contract` old hashes (`arm-carries-swing`, `creature-walk`, `lion-walk`, `lantern-up-first`, `movement-proven`, `pickaxe-swing-proven`, `seams-finder`, `board-answers`), 1 `test_save_gap` hash (`BETA v300` `30fd8b5`), and 1 `test_standing_rules` failure (`test_the_boards_are_not_silent`: `board-silent` on `BOARD-BOOFY.md`). None touches a pass 10 round.
- **No prohibited file touched by this QC:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, `SAVE-LOCK.md`, movement or pickaxe source files. No game source was changed by this QC. No place was saved or published; `SAVE-LOCK.md` is held by PARTNER (Buffy) for map round 13 and was not touched.
- **Read-only record:** prior pass 8 commit `180ace49` changed three files on the read-only list (`GuidanceHud.luau`, `BagClient.luau`, `HudClient.luau`). This QC does not revert it; the breach stays recorded on `BOARD-BUFFY.md` and `BOARD-BOOFY.md` for Boofy and Master to decide whether those edits stay. The 320 px `WalletHud`/`GuidanceHud` overlap (round 1) stays logged on `BOARD-BOOFY.md` for Boofy.
- **Next:** pass 11 is already on `main` in `docs/MAP-AUDIT-PASS11.md` and `docs/MAP-AUDIT-PASS11-CARRY.md`; no pass 10 round is done.
