# MAP-AUDIT-20 pass 11 plan (2026-12-17)

**Status: CLOSED ON PLAN SIDE; NO ROUND IS DONE.** 20 fresh rounds against passes 6 to 10; all 20 fixed with tests only, 60 pass 11 tests pass. 0 done, 0 real Play frames. Every round waits on its Studio Play proof; no round is marked done without it.

Pass 10 was already opened and pushed on `main` by a parallel map stream (`docs/MAP-AUDIT-PASS10.md`, rounds 2 to 20 fixed, round 1 skipped read-only) while these rounds were being fixed; this plan keeps both, drops the two rounds that duplicated pass 10 guard fixes (`GirlGear.start`, `TownDresser.start`), and carries the rest as fresh pass 11 rounds with two new faults.

| round | one-line fault | owner file | how it is proven |
| --- | --- | --- | --- |
| 1 | `DayCycle.apply` drift test omitted `FogEnd`, `EnvironmentDiffuseScale`, `EnvironmentSpecularScale`, `GlobalShadows`, `ShadowSoftness` and `GeographicLatitude`, so an outside write to them was never restored. | `server/DayCycle.luau` | source check and headless Lighting stub: drift on each field forces apply to rewrite; Studio Play lighting frame. |
| 2 | `ZoneLight.start` set `workspace.HG_ZoneLight = true` before `CaveLight.measure()` and wiring, so a throw left the guard set and every retry returned early with no boxes, sync or loop. | `server/ZoneLight.luau` | source check pins the guard set last; headless failed start leaves guard unset and retry wires once; Studio session log. |
| 3 | `AreaLight.start` never reset the module `lights` counter, so a second start reported the cumulative total (48 instead of 24). | `server/AreaLight.luau` | headless two starts report the same total and folder size; source check pins `lights = 0` first; Studio session log. |
| 4 | `UndergroundLight` passed a nil `freshAreas()` result (10 s backoff or outage) to `CaveLight.pick`, which read as surface and left the cave while the player was still underground. | `client/UndergroundLight.luau` | headless backoff run keeps the cave area and zone, and leaving still works after; source check pins early return; Studio Play cave frame. |
| 5 | `CreatureSkin.start` had no started guard, so a second call connected a second `DescendantAdded` watcher and a second Heartbeat crest loop. | `server/CreatureSkin.luau` | source check pins one watcher and one loop after the guard; second-start simulation adds none; Studio session log. |
| 6 | `TownFolk.start` had no started guard and destroyed/rebuilds the live `TownFolk` folder on a second call, wiping the built rigs. | `server/TownFolk.luau` | source check pins the live-folder guard before build; second-start simulation keeps the same folder; Studio session log. |
| 7 | `People` skipped destroyed models with `continue` but never removed their `tracked` entries, so each TownFolk rebuild left nine dead entries in the loop. | `server/People.luau` | source check pins reverse prune before tick loop and no `continue` skip; prune simulation keeps only live models; Studio session log. |
| 8 | `GirlGear.fit` passed an unvalidated socket to `bestIn`, which ran `ipairs` on a nil bag list, so an unknown socket threw instead of refusing cleanly. | `server/GirlGear.luau` | source check pins socket validation before `bestIn` and `or {}` fallback; headless unknown socket refuses and normal `hands` fit still works; Studio Play gear frame. |
| 9 | `GearPanel` always created new `GearOpen` and `DeepWellOpen` BindableEvents, leaving old events in ReplicatedStorage so listeners on the old event stopped receiving fires after reload. | `client/GearPanel.luau` | source checks pin reuse of existing BindableEvent children; headless pre-seeded events still open the panel; Studio Play gear/Deep Well frame. |
| 10 | `GirlCardsClient` Changed, Reveal and `applyParty` pushes invoked the State remote again via `refreshAllNow`, adding a second server round trip and risking an older reply overwriting pushed state. | `client/GirlCardsClient.luau` | source check pins redraw helper on all three push paths; headless counts StateFn calls and sees one per push; Studio Play card frame. |
| 11 | `WorldMotionClient.addPart` had no seen guard, so a part added after load and before the 3 s `collect()` was added twice to `moving`, double-animating it and consuming caps twice. | `client/WorldMotionClient.luau` | source check pins weak-keyed seen map in `addPart` and `add`; both paths share the guard; Studio Play motion frame. |
| 12 | `TreeDepthClient.lastPos` was not tied to a root, so the first tick after a respawn measured the teleport gap as speed and could fire a false walk rustle and leaf burst. | `client/TreeDepthClient.luau` | source check pins `lastRoot` reset and `CharacterRemoving` clear; respawn-gap simulation sees no walking speed; Studio Play respawn frame. |
| 13 | `VillageReveal` listened only to `BETA_Toast`, so two identical drop toasts in a row left the attribute unchanged and the second card never opened. | `client/VillageReveal.luau` | source check pins `BETA_ToastAt` watch and dedupe of the paired Toast/ToastAt; headless repeat opens twice and one drop opens once; Studio Play drop frame. |
| 14 | `MineLifeClient.publishPattern` never cleared the last swing's attributes on idle/reset, leaving stale `HG_SwingId`, `HG_ComboName`, `HG_ContactFrame` and timing values. | `client/MineLifeClient.luau` | source check pins idle `else` branch clearing swing attributes while keeping pattern ones; Studio Play swing frame. |
| 15 | `Landing.start` never cleared `watched[player]` or disconnected its signals on `PlayerRemoving`, and the `CharacterAdded` connection was not stored. | `shared/Landing.luau` | source check pins stored `addedConnection` and one `PlayerRemoving` handler; headless leave closes all four connections and keeps others; Studio session log. |
| 16 | `MineLife.resetVitals` cleared health and `lastHit` on respawn but not `swingAt`, so the first swing after respawn could be refused by the old life's cooldown clock. | `server/MineLife.luau` | source check pins `swingAt[player] = nil` in resetVitals; headless new-life swing is not blocked by old clock; Studio Play respawn swing frame. |
| 17 | `RusticFinish.domes` capped already-hidden domes again on a second start (duplicate roof bands), and `Finish.start` never reset `added`, so a restart reported cumulative parts. | `server/RusticFinish.luau` | source check pins the transparency guard and `added = 0` before domes; headless second start reports the same part count; Studio session log. |
| 18 | `Clutter.start` destroyed and rebuilt `HG_Clutter` but never reset `added`, so the reported total was cumulative on a second start. | `server/Clutter.luau` | source check pins `added = 0` before plans; headless second start reports the same total; Studio session log. |
| 19 | `CastRigs.start` never reset module `made`, so a second start reported the cumulative part total instead of this build's count. | `server/CastRigs.luau` | source check pins `made = 0` before the old folder lookup and the per-part bump; second-start simulation reports the same total; Studio session log. |
| 20 | `GirlCompanions`' Changed push assigned fresh state then called `refresh()`, which invoked the State remote again and let an older reply overwrite the pushed state. | `client/GirlCompanions.luau` | source check pins `redraw()` for pushes and one State call in `refresh`; push simulation keeps fresh state with no extra State call; Studio Play companion frame. |

## Pass 11 rules

- Status: no round is done; a fixed round stays test-only until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item; each round is fresh against passes 6 to 10.
- No round is skipped; no Boofy read-only file is edited.
- No game code touched by this side is in the five protected R6 files.
- No parked chibis, mine, movement, pickaxe, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish work was edited.
- Each round writes 3 tests first and shows them failing on the old source before the fix; the tests are `scripts/test/test_map_pass11_roundN.py`.
- Pass 8 commit `180ace49` (read-only `GuidanceHud`, `BagClient`, `HudClient`) is not reverted; the breach stays recorded on both boards. Pass 9 and pass 10 round 1 (`WalletHud`/`GuidanceHud` 320 px overlap) stay skipped and logged for Boofy.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: DayCycle.apply` drift test omitted `FogEnd`, `EnvironmentDiffuseScale`, `EnvironmentSpecularScale`, `GlobalShadows`, `Sh | `test_map_pass11_round1` 3 pass; no Studio Play frame. |
| 2 | FIXED test-only: ZoneLight.start` set `workspace.HG_ZoneLight = true` before `CaveLight.measure()` and wiring, so a throw left the guard | `test_map_pass11_round2` 3 pass; no Studio Play frame. |
| 3 | FIXED test-only: AreaLight.start` never reset the module `lights` counter, so a second start reported the cumulative total (48 instead of | `test_map_pass11_round3` 3 pass; no Studio Play frame. |
| 4 | FIXED test-only: UndergroundLight` passed a nil `freshAreas()` result (10 s backoff or outage) to `CaveLight.pick`, which read as surface | `test_map_pass11_round4` 3 pass; no Studio Play frame. |
| 5 | FIXED test-only: CreatureSkin.start` had no started guard, so a second call connected a second `DescendantAdded` watcher and a second Hea | `test_map_pass11_round5` 3 pass; no Studio Play frame. |
| 6 | FIXED test-only: TownFolk.start` had no started guard and destroyed/rebuilds the live `TownFolk` folder on a second call, wiping the buil | `test_map_pass11_round6` 3 pass; no Studio Play frame. |
| 7 | FIXED test-only: People` skipped destroyed models with `continue` but never removed their `tracked` entries, so each TownFolk rebuild lef | `test_map_pass11_round7` 3 pass; no Studio Play frame. |
| 8 | FIXED test-only: GirlGear.fit` passed an unvalidated socket to `bestIn`, which ran `ipairs` on a nil bag list, so an unknown socket threw | `test_map_pass11_round8` 3 pass; no Studio Play frame. |
| 9 | FIXED test-only: GearPanel` always created new `GearOpen` and `DeepWellOpen` BindableEvents, leaving old events in ReplicatedStorage so l | `test_map_pass11_round9` 3 pass; no Studio Play frame. |
| 10 | FIXED test-only: GirlCardsClient` Changed, Reveal and `applyParty` pushes invoked the State remote again via `refreshAllNow`, adding a se | `test_map_pass11_round10` 3 pass; no Studio Play frame. |
| 11 | FIXED test-only: WorldMotionClient.addPart` had no seen guard, so a part added after load and before the 3 s `collect()` was added twice | `test_map_pass11_round11` 3 pass; no Studio Play frame. |
| 12 | FIXED test-only: TreeDepthClient.lastPos` was not tied to a root, so the first tick after a respawn measured the teleport gap as speed an | `test_map_pass11_round12` 3 pass; no Studio Play frame. |
| 13 | FIXED test-only: VillageReveal` listened only to `BETA_Toast`, so two identical drop toasts in a row left the attribute unchanged and the | `test_map_pass11_round13` 3 pass; no Studio Play frame. |
| 14 | FIXED test-only: MineLifeClient.publishPattern` never cleared the last swing's attributes on idle/reset, leaving stale `HG_SwingId`, `HG_ | `test_map_pass11_round14` 3 pass; no Studio Play frame. |
| 15 | FIXED test-only: Landing.start` never cleared `watched[player]` or disconnected its signals on `PlayerRemoving`, and the `CharacterAdded` | `test_map_pass11_round15` 3 pass; no Studio Play frame. |
| 16 | FIXED test-only: MineLife.resetVitals` cleared health and `lastHit` on respawn but not `swingAt`, so the first swing after respawn could | `test_map_pass11_round16` 3 pass; no Studio Play frame. |
| 17 | FIXED test-only: RusticFinish.domes` capped already-hidden domes again on a second start (duplicate roof bands), and `Finish.start` never | `test_map_pass11_round17` 3 pass; no Studio Play frame. |
| 18 | FIXED test-only: Clutter.start` destroyed and rebuilt `HG_Clutter` but never reset `added`, so the reported total was cumulative on a sec | `test_map_pass11_round18` 3 pass; no Studio Play frame. |
| 19 | FIXED test-only: `CastRigs.start` never reset module `made`, so a second start reported the cumulative part total instead of this build's count. | `test_map_pass11_round19` 3 pass; no Studio Play frame. |
| 20 | FIXED test-only: GirlCompanions`' Changed push assigned fresh state then called `refresh()`, which invoked the State remote again and let | `test_map_pass11_round20` 3 pass; no Studio Play frame. |

## Round log

### Round 1

- **Owner:** `projects/hidden-gems-beta/src/server/DayCycle.luau`
- **Roasted:** `DayCycle.apply` computed `drift` with only ambient, outdoor, brightness, colour shift, exposure and fog colour. `FogEnd`, the two environment scales, `GlobalShadows`, `ShadowSoftness` and `GeographicLatitude` are written by apply but missing from drift, so an outside writer on any of them passed the no-drift early return and was not restored.
- **Fixed:** Added the six missing comparisons to the drift test before the `not force and sig == lastSignature and not drift` gate.
- **Verified:** `test_map_pass11_round1` 3 pass: source pins the six drift checks; headless Lighting stub shows fog end drift and environment/ground drift are restored. Existing `test_day_cycle` and `test_lighting_writers` pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 2

- **Owner:** `projects/hidden-gems-beta/src/server/ZoneLight.luau`
- **Roasted:** `ZoneLight.start` wrote `workspace:SetAttribute("HG_ZoneLight", true)` immediately after the early return, before `CaveLight.measure()` and the sync binding and Heartbeat. A throw in measure left the guard true, so every later call returned early with no boxes, no sync and no loop.
- **Fixed:** Moved the `SetAttribute` to the end of `start`, after measure, box publishing, binding and Heartbeat wiring succeed.
- **Verified:** `test_map_pass11_round2` 3 pass: source checks guard set after measure and wiring; headless failed start leaves guard unset and a retry wires once and guards a second call. Existing `test_hud_and_zones`, `test_round18_audit`, `test_map_pass2_round7` pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 3

- **Owner:** `projects/hidden-gems-beta/src/server/AreaLight.luau`
- **Roasted:** `AreaLight.start` increments module `lights` for each rig part but never reset it. A second start destroyed and rebuilt the folder and reported 48 total lights instead of 24.
- **Fixed:** Set `lights = 0` at the top of `Light.start()` before the old folder check and rig build.
- **Verified:** `test_map_pass11_round3` 3 pass: source checks reset before rig build; headless two starts report the same total and same folder size, counting only spot and point lights. Existing lighting tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 4

- **Owner:** `projects/hidden-gems-beta/src/client/UndergroundLight.luau`
- **Roasted:** `UndergroundLight` heartbeat called `CaveLight.pick(position, freshAreas())`. `freshAreas()` returns nil while retrying a failed RemoteFunction (10 s backoff) or during an outage; `pick` with nil areas returns nil as the surface, so the heartbeat cleared `HG_CaveArea` and faded the zone back to surface while the player was still underground.
- **Fixed:** Captured `local areasNow = freshAreas()` and returned while it is nil, keeping the current area and zone until the list is back.
- **Verified:** `test_map_pass11_round4` 3 pass: source pins the nil early return before `pick`; headless backoff keeps the cave area and zone, and leaving still works after the backoff clears. Existing lighting/cave tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 5

- **Owner:** `projects/hidden-gems-beta/src/server/CreatureSkin.luau`
- **Roasted:** `CreatureSkin.start` had no started guard. A second call ran `scan` again and connected a second `DescendantAdded` watcher and a second Heartbeat crest loop.
- **Fixed:** Added `local started = false`; `Skin.start` returns `#crests` when already started and sets `started = true` before scan.
- **Verified:** `test_map_pass11_round5` 3 pass: source pins one watcher and one Heartbeat after the guard; second-start simulation adds neither. Existing creature tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 6

- **Owner:** `projects/hidden-gems-beta/src/server/TownFolk.luau`
- **Roasted:** `TownFolk.start` had no started guard and destroyed any existing `TownFolk` folder at the start, so a second call wiped the live rigs and rebuilt them.
- **Fixed:** Added `started` and `builtFolder`; the guard returns the live `TownFolk` folder when it is still parented, and both are recorded before door caching finishes.
- **Verified:** `test_map_pass11_round6` 3 pass: source pins live-folder guard and recording before build finishes; second-start simulation keeps the same folder. Existing town-folk tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 7

- **Owner:** `projects/hidden-gems-beta/src/server/People.luau`
- **Roasted:** `People`'s Heartbeat loop skipped destroyed models with `continue` but never removed those entries from `tracked`; every TownFolk rebuild left nine dead entries in the loop.
- **Fixed:** Replaced the skip with a reverse prune over `tracked` before the tick loop, removing entries whose `model.Parent` is nil.
- **Verified:** `test_map_pass11_round7` 3 pass: source pins the prune before the tick loop and no `continue` skip; prune simulation keeps only live models. Existing People/NPC tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 8

- **Owner:** `projects/hidden-gems-beta/src/server/GirlGear.luau`
- **Roasted:** `GirlGear.fit` accepted any socket string and called `bestIn`, which did `ipairs(bagOf(player)[socket])`; an unknown socket gave nil and threw instead of returning a refusal to the Equip remote.
- **Fixed:** `fit` now refuses with `No such socket: <name>.` when `GirlGear.VALUE[socket]` is absent, before reading the bag; `bestIn` also falls back to `{}`.
- **Verified:** `test_map_pass11_round8` 3 pass: source pins socket validation before `bestIn` and `or {}`; headless unknown socket refuses cleanly while a normal `hands` fit still works. Existing gear tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 9

- **Owner:** `projects/hidden-gems-beta/src/client/GearPanel.luau`
- **Roasted:** `GearPanel` created new `GearOpen` and `DeepWellOpen` BindableEvents unconditionally; on a reload or second copy the old events stayed in ReplicatedStorage and listeners captured by DeepWellClient no longer received fires.
- **Fixed:** Both events now reuse an existing `BindableEvent` child when present and are only created, named and parented when missing.
- **Verified:** `test_map_pass11_round9` 3 pass: source pins reuse before create for both events; headless pre-seeded events still open the panel and fire listeners. Existing GearPanel tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 10

- **Owner:** `projects/hidden-gems-beta/src/client/GirlCardsClient.luau`
- **Roasted:** `GirlCardsClient` Changed and Reveal push events and a successful `applyParty` assigned fresh state then called `refreshAllNow()`, which invoked the State remote again, adding a second round trip and risking an older reply overwriting pushed state.
- **Fixed:** Added local `redraw()` (companion, edge and page only, no State call); `refreshAllNow()` invokes State once then calls `redraw()`, and Changed, Reveal and `applyParty` call `redraw()` directly; CharacterAdded keeps `refreshAllNow()`.
- **Verified:** `test_map_pass11_round10` 3 pass: source pins the redraw helper on all push paths; headless counts StateFn calls and sees one per push. Existing card tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 11

- **Owner:** `projects/hidden-gems-beta/src/client/WorldMotionClient.luau`
- **Roasted:** `WorldMotionClient.addPart` had no seen guard. A part added by `DescendantAdded` after load and before the 3 s `collect()` was added once per path to `moving`, double-animating it with two phases and consuming caps twice.
- **Fixed:** Added a weak-keyed `seen` set; `addPart` returns early for a seen part, and `add` records the part before inserting it into `moving`.
- **Verified:** `test_map_pass11_round11` 3 pass: source pins the weak seen map, both guards and recording before insert; DescendantAdded and collect share the guard. Existing motion tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 12

- **Owner:** `projects/hidden-gems-beta/src/client/TreeDepthClient.luau`
- **Roasted:** `TreeDepthClient.lastPos` was not tied to a character root, so after a respawn the first tick measured the teleport distance from the old root as walking speed and could fire a false rustle and leaf burst.
- **Fixed:** Added `lastRoot`; in `tick` a changed root clears `lastPos` before the step, and `player.CharacterRemoving` clears both.
- **Verified:** `test_map_pass11_round12` 3 pass: source pins root tracking and CharacterRemoving clear; respawn-gap simulation sees no walking speed. Existing tree-depth tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 13

- **Owner:** `projects/hidden-gems-beta/src/client/VillageReveal.luau`
- **Roasted:** `VillageReveal` listened only to `BETA_Toast`; two identical drop toasts in a row do not change the attribute, so the second card never opened.
- **Fixed:** Now listens to `BETA_Toast` and `BETA_ToastAt`, with `shownToastText`, `shownToastAt` and `pendingAt` so the paired Toast then ToastAt of one drop opens one card and a same-text repeat that changes `BETA_ToastAt` opens the next.
- **Verified:** `test_map_pass11_round13` 3 pass: source pins the time attribute watch and paired dedupe; headless two identical drops open twice while one drop opens once. Existing reveal tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 14

- **Owner:** `projects/hidden-gems-beta/src/client/MineLifeClient.luau`
- **Roasted:** `MineLifeClient.publishPattern` published swing attributes when a row existed but never cleared them on idle/reset, so `HG_SwingId`, `HG_ComboName`, `HG_ContactFrame` and timing attributes stayed stale after a swing ended.
- **Fixed:** Added an `else` branch in `publishPattern` that clears the eight swing and contact attributes on every target while leaving the pattern attributes intact.
- **Verified:** `test_map_pass11_round14` 3 pass: source pins the idle clear branch and kept pattern keys. Existing mine-life client tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 15

- **Owner:** `projects/hidden-gems-beta/src/shared/Landing.luau`
- **Roasted:** `Landing.start` registered a Heartbeat, StateChanged, Died and CharacterAdded connection per player but never removed `watched[player]` or disconnected them on `PlayerRemoving`, and did not store the CharacterAdded connection, leaking state for every player who left.
- **Fixed:** Added `addedConnection` and `detach` to the state; stored and disconnected the CharacterAdded connection; bound one module-level `Players.PlayerRemoving` handler that calls `detach()` and clears `watched[player]`.
- **Verified:** `test_map_pass11_round15` 3 pass: source pins the stored connection, detach and single PlayerRemoving handler; headless leaving player closes all four connections and other players stay watched. Existing landing tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 16

- **Owner:** `projects/hidden-gems-beta/src/server/MineLife.luau`
- **Roasted:** `MineLife.resetVitals` cleared health and `lastHit` on respawn but not `swingAt`, so the first swing after respawn could be refused by the previous life's cooldown clock.
- **Fixed:** Added `swingAt[player] = nil` to `resetVitals`.
- **Verified:** `test_map_pass11_round16` 3 pass: source pins the clear and every respawn path; headless new-life swing is not blocked by the old clock. Existing MineLife tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 17

- **Owner:** `projects/hidden-gems-beta/src/server/RusticFinish.luau`
- **Roasted:** `RusticFinish.domes` capped every ball dome on a second start even when it was already hidden, adding duplicate roof bands; `Finish.start` also never reset module `added`, so a restart reported cumulative parts.
- **Fixed:** The dome filter now requires `d.Transparency < 0.9`, and `Finish.start` sets `added = 0` before running domes, sweep and climb joins.
- **Verified:** `test_map_pass11_round17` 3 pass: source pins the hidden-dome guard and reset before domes; headless second start caps nothing already hidden and reports the same count. Existing finish tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 18

- **Owner:** `projects/hidden-gems-beta/src/server/Clutter.luau`
- **Roasted:** `Clutter.start` destroyed and rebuilt `HG_Clutter` but never reset module `added`, so a second start printed the sum of both builds as its part total.
- **Fixed:** Set `added = 0` at the top of `Clutter.start` after removing the old folder.
- **Verified:** `test_map_pass11_round18` 3 pass: source pins the reset before plans; headless second start rebuilds the folder and reports the same total. Existing clutter tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 19

- **Owner:** `projects/hidden-gems-beta/src/server/CastRigs.luau`
- **Roasted:** `CastRigs.start` increments module `made` for every tool part but never reset it, so a second start destroyed and rebuilt `HG_CastRigs` and reported the cumulative total of both builds.
- **Fixed:** Set `made = 0` at the top of `CastRigs.start` before the old folder lookup and build.
- **Verified:** `test_map_pass11_round19` 3 pass: source pins the reset before the old folder lookup and the per-part bump; second-start simulation reports the same total. Existing CastRigs tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

### Round 20

- **Owner:** `projects/hidden-gems-beta/src/client/GirlCompanions.luau`
- **Roasted:** `GirlCompanions`' `changedEvent` handler assigned the pushed fresh state and then called `refresh()`, which invoked the State remote again; a late older reply could overwrite the pushed state and every push cost a second server round trip.
- **Fixed:** Added local `redraw()` (card rebuild, art refresh and visibility, no State call); `refresh()` invokes State once then calls `redraw()`, and the Changed push calls `redraw()` directly; CharacterAdded and the initial spawn keep `refresh()`.
- **Verified:** `test_map_pass11_round20` 3 pass: source pins the redraw helper and single State call in `refresh`, and the push handler using `redraw`; push simulation keeps fresh state with no State call. Existing companion tests pass. No Studio Play frame.
- **New problems:** Read-only breach (pass 8 commit `180ace49`) stays recorded on both boards and is not reverted; pass 9 round 4 and pass 10 round 1 are still skipped in Boofy read-only `WalletHud`/`GuidanceHud`; `SAVE-LOCK.md` stays with PARTNER (Buffy) for map round 12 and no save or publish was done.

## Close-out (plan side)

- 20 rounds fixed with tests only: 20 pass 11 test files, 60 tests pass.
- 0 rounds done; 0 real Studio Play frames. Every fixed round stays `TEST ONLY` until the Play proof named in its row lands.
- No Boofy read-only file, protected R6 file, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked chibi, movement or pickaxe file was edited; no Studio work.
- Pass 11 needs Master's PC Studio Play frames for every round before any round can move off `TEST ONLY`; Boofy's fixes remain the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

## Final QC and pass 11 report (2026-12-17)

- **Rounds:** this doc's 20 fresh rounds are all fixed with tests only. A parallel map stream also landed a pass 11 carry-list follow-up in `docs/MAP-AUDIT-PASS11-CARRY.md`: rounds 2 to 20 fixed or verified with tests only, round 1 skipped because `WalletHud.luau` and `GuidanceHud.luau` are Boofy read-only files. 0 rounds are done. 0 real Studio Play frames exist, so every round stays `TEST ONLY`.
- **Pass 11 tests:** all 20 files `scripts/test/test_map_pass11_round1.py` to `round20.py` ran 60 tests with the luau binary, 60 pass, 0 fail, 0 skip. All 19 carry files `scripts/test/test_map_pass11_carry_round2.py` to `round20.py` ran 39 tests, 39 pass, 0 fail, 0 skip. Total 99 pass 11 tests pass. One pass 11 round 3 headless spec was updated to expect the carry round 8 started guard (a second `AreaLight.start` is now a no-op); no assertion was weakened.
- **Ledger:** `docs/PROOF-LEDGER.md` holds 20 `map pass 11` rows and 20 `map pass 11 carry` rows, all `TEST ONLY` (both round 1 rows `SKIPPED`, commit `none`); `proof_ledger.py --check` reads `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 374 rows` at the time of this QC.
- **Checks run:** `test_all_luau_parse` (0 syntax errors, 274 .luau files checked, 0 rejected), beta Rojo build (`rojo build default.project.json`, build ok), `maintain.py --check --tests 2556`, `day_page.py --check`, `queue_check.py` (QUEUE OK), `baseline.py verify` (BASELINE OK), `proof_ledger.py --check`.
- **Full suite:** 2556 tests, 8 skipped, 29 failures and 1 error on origin `bf844dfb`; all are outside pass 10 and pass 11 (no pass 10 or pass 11 test fails). Groups: 2 `test_count_mirror` count-drift failures (README/feed said 2558 before this QC sync), 1 import error in `test_card_render` (no DejaVu fonts in this workspace), 17 stale older map specs (`test_map_pass4_bind_shutdown` x2, `test_map_pass4_round6` x2, `test_map_pass4_round7` x2, `test_map_pass4_round8` x2, `test_map_pass5_round4` x2, `test_map_pass7_round1` x2, `test_map_pass7_round12` x2, `test_map_pass8_round4`, `test_map_pass8_round7`, `test_map_pass9_round6`; they fail in their own headless specs against newer source from other streams), 8 `test_proof_contract` old hashes (`arm-carries-swing`, `creature-walk`, `lion-walk`, `lantern-up-first`, `movement-proven`, `pickaxe-swing-proven`, `seams-finder`, `board-answers`), 1 `test_save_gap` hash (`BETA v300` `30fd8b5`), and 1 `test_standing_rules` failure (`test_the_boards_are_not_silent`: `board-silent` on `BOARD-BOOFY.md`). None touches a pass 11 round.
- **No prohibited file touched by this QC:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, `SAVE-LOCK.md`, movement or pickaxe source files. No game source was changed by this QC. No place was saved or published; `SAVE-LOCK.md` is held by PARTNER (Buffy) for map round 13 and was not touched.
- **Read-only record:** prior pass 8 commit `180ace49` changed three files on the read-only list (`GuidanceHud.luau`, `BagClient.luau`, `HudClient.luau`). This QC does not revert it; the breach stays recorded on `BOARD-BUFFY.md` and `BOARD-BOOFY.md` for Boofy and Master to decide whether those edits stay. The 320 px `WalletHud`/`GuidanceHud` overlap (pass 9 round 4, pass 10 round 1, pass 11 carry round 1) stays logged on `BOARD-BOOFY.md` for Boofy.
- **Next:** map pass 12 in `docs/MAP-AUDIT-PASS12.md` with 20 fresh rounds that do not repeat passes 6 to 11. No pass 11 round is done.

### Post-rebase full suite (at pass 12 push, 2026-12-17)

After rebasing pass 12 onto `8231eeb9`, the full suite ran 2669 tests, 8 skipped, 49 failures and 1 error. No pass 12 test fails; all 60 pass 12 tests pass. Failures outside pass 12:
- 1 import error `test_card_render` (no DejaVu fonts in this workspace).
- 8 `test_proof_contract` old hashes (`arm-carries-swing`, `creature-walk`, `lion-walk`, `lantern-up-first`, `movement-proven`, `pickaxe-swing-proven`, `seams-finder`, `board-answers`).
- 1 `test_save_gap` hash (`BETA v300` `30fd8b5`).
- 1 `test_standing_rules` board-silent on `BOARD-BOOFY.md`.
- 36 stale older map specs (`test_map_pass4_bind_shutdown` x2, `test_map_pass4_round6` x2, `test_map_pass4_round7` x2, `test_map_pass4_round8` x2, `test_map_pass4_round15` x2, `test_map_pass4_round16` x2, `test_map_pass4_round17` x2, `test_map_pass4_round20`, `test_map_pass5_round3`, `test_map_pass5_round4` x2, `test_map_pass5_round19` x2, `test_map_pass7_round1` x2, `test_map_pass7_round12` x2, `test_map_pass7_round13` x2, `test_map_pass7_round14` x2, `test_map_pass7_round16`, `test_map_pass8_round3`, `test_map_pass8_round4`, `test_map_pass8_round7`, `test_map_pass8_round10` x2, `test_map_pass8_round20`).
- 2 newer stale specs that passed at `09eef3ee` but fail after the upstream Round 13 source sync `4badffcd`: `test_map_pass11_round9` (GearPanel headless `findWait` yields) and `test_map_pass9_round12` (DeepWell headless `findWait` yields). These are outside pass 12 and not caused by the pass 12 source changes; they need a follow-up against the synced source.

Final rebase for the pass 12 push landed on `4cf2141a` (commit `b71eea92`): full suite 2689 tests, 8 skipped, 49 failures and 1 error; same failure groups as above, 0 pass 12 failures.
