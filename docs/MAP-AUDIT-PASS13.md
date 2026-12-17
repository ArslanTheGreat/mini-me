# MAP-AUDIT-20 pass 13 plan (2026-12-17)

Pass 13 is the next free map pass after `docs/MAP-AUDIT-PASS12.md`. It has 20 fresh rounds; none repeats a pass 6 to pass 12 round. Every round is `TEST ONLY`: Studio is not reachable from this cloud chat, so 0 real Studio Play frames exist and 0 rounds are marked done.

| round | fault | fix | tests and proof |
| --- | --- | --- | --- |
| 1 | `server/TownDresser.luau`: `Dresser.start` set `started = true` before the `TownFolk` folder check, so a first call without `TownFolk` left `started` true and every later retry returned without dressing. | Moved `started = true` after the missing-folder early return, before `props = {}`. | `test_map_pass13_round1` 3 tests: source pins guard before folder check and started after it; headless-free simulation shows missing folder then retry dresses once and a second start is a no-op. Studio Play frame owed. |
| 2 | `server/MineAir.luau`: `MineAir.make` reused an old `MineAir` folder when it had slots, but when the old folder had no complete slots it fell through and made a new folder without destroying the old one, leaving two folders with the same name and `cost()` read the old one. | Added `existing:Destroy()` in the partial-folder branch after `if #slots > 0 then return end` and before the new folder is made. | `test_map_pass13_round2` 3 tests: source pins destroy after the slots check and before the new folder; a valid existing folder still returns before any destroy; simulation shows partial folder replaced once. Studio Play frame owed. |
| 3 | `server/MineAir.luau`: `MineAir.hum` made a new Sound and inserted a new `hums` row on every call for the same core, so one core could carry two hums. | Added a loop over `hums` before any new Sound: when `hum.sound.Parent == core`, update `PlaybackSpeed` and return. | `test_map_pass13_round3` 3 tests: source pins the existing-hum loop before `Instance.new("Sound")`, the pitch update and return; simulation keeps one hum per core. Studio Play frame owed. |
| 4 | `server/TreeDepth.luau`: `TreeDepth.start` had no started guard, so a second call reran the stand-down and rewrote the TreeControl handler. | Added `local started = false`; `TreeDepth.start` returns early when started and sets `started = true` before `pcall(TreeDepth.run)`. | `test_map_pass13_round4` 3 tests: source pins guard and started before the run call; second-start simulation runs once. Studio Play frame owed. |
| 5 | `server/GirlCards.luau`: `Cards.start` skipped rebuilding when `GirlCardRemotes` held State, SetParty and Reveal, but did not require `Changed`; a partial folder without `Changed` was kept and clients waiting for `Changed` never got it. | Added `and folder:FindFirstChild("Changed")` to the completeness check. | `test_map_pass13_round5` 3 tests: source pins all four remote checks before `folder:Destroy()`; simulation shows a folder without Changed is incomplete and rebuilds. Studio Play frame owed. |
| 6 | `server/GirlCards.luau`: `Cards.addBond` passed a NaN or infinite `amount` straight into `math.clamp(before + ..., 0, bar)` and stored NaN as the bond. | Coerced `amount` to `delta`, set `delta = 0` for NaN or +/-infinity, then clamped `before + delta`. | `test_map_pass13_round6` 3 tests: source pins the delta guard before the clamp and the clamped delta use; simulation keeps bond unchanged on NaN and adds 5 on 5. Studio Play frame owed. |
| 7 | `server/GirlUltimate.luau`: `GirlUltimate.start` set `_started = true` before building the remotes and handlers, so a throw in wiring left the module permanently unstartable. | Moved `GirlUltimate._started = true` to just before the final return, after the remote, fire and contract wiring. | `test_map_pass13_round7` 3 tests: source pins `_started` after the remote and after `HG_UltContract` is set and before final return; simulation shows a failed run leaves the module retryable. Studio Play frame owed. |
| 8 | `server/GirlUltimate.luau`: `GirlUltimate`'s `watch` set `watching[model] = true` and never cleared it, so a removed model stayed watched forever. | Added `model.AncestryChanged:Connect` in `watch` to set `watching[model] = nil` when the model has no parent. | `test_map_pass13_round8` 3 tests: source pins AncestryChanged after watching set and before the attribute signal, with `watching[model] = nil` under `if not parent then`; simulation shows a removed model can be watched again. Studio Play frame owed. |
| 9 | `server/DayCycle.luau`: `DayCycle.setHour` passed `tonumber(hour)` straight into `math.clamp`, so a NaN or infinite hour produced a NaN hour and hold attribute. | Read `wanted = tonumber(hour)`, replaced nil/NaN/+/-infinity with 12, then clamped `wanted` to 0..24. | `test_map_pass13_round9` 3 tests: source pins the non-finite checks before the clamp and the 12 fallback; simulation maps NaN and infinity to 12 and keeps 9. Studio Play frame owed. |
| 10 | `server/FallSave.luau`: `FallSave.start` connected `player.CharacterAdded` inside `watchPlayer` without storing the connection, so `PlayerRemoving` cleared the tables but left the connection attached to the player. | Added `local watchConns = {}`; `watchConns[player] = player.CharacterAdded:Connect(...)`; `PlayerRemoving` disconnects the stored connection and clears the entry. | `test_map_pass13_round10` 3 tests: source pins stored connection and disconnect before table cleanup; simulation shows leaving one player disconnects only that connection. Studio Play frame owed. |
| 11 | `server/MineMap.luau`: `MineMap.start` printed `deep tier at (0, 0, 0)` and a 12-stud drop when no seam core was found, because `deep` stayed at its zero average. | Built `deepText` from the real seam average only when `#seams > 0`, otherwise printed `deep tier unknown (no seam cores)`; the mouth line keeps its position and uses `deep tier %s`. | `test_map_pass13_round11` 3 tests: source pins the `#seams > 0` branch and the unknown text and the real-core format; simulation maps no seams to unknown and one seam to its position and drop. Studio Play frame owed. |
| 12 | `server/NpcTalk.luau`: `NpcTalk.linesFor` walked `NpcTalk.LINES` with `pairs`, so a model name that matched two role words picked its lines in nondeterministic table order. | Added `ROLE_ORDER` with the nine roles in fixed order and changed `linesFor` to loop over `ipairs(ROLE_ORDER)` and read `NpcTalk.LINES[role]`. | `test_map_pass13_round12` 3 tests: source pins the ordered list and `ipairs(ROLE_ORDER)` loop with no `pairs(NpcTalk.LINES)`; simulation picks queue over walker for `Person_queue_walker`. Studio Play frame owed. |
| 13 | `client/WorldMotionClient.luau`: `WorldMotionClient.tick` checked `p.Parent` but never removed destroyed parts from the `moving` list, so dead parts were walked every tick and counts stayed high. | Reworked `tick` to walk `moving` backwards; when `not p.Parent` it clears `seen[p]`, decrements `counts[m.kind]` with a zero floor, removes the row, then animates live parts. | `test_map_pass13_round13` 3 tests: source pins reverse loop, `table.remove(moving, i)`, seen clear and count decrement; simulation prunes the dead row and keeps the live one. Studio Play frame owed. |
| 14 | `server/SeamRush.luau`: `SeamRush.start(cavern)` set `started = true` before reading `cavern.TIERS`, so a call with no cavern started the module with nil tiers and every later call with tiers was refused. | Read `cavern.TIERS` first, return without setting started when `cavernTiers` is still nil, then set `started = true`. | `test_map_pass13_round14` 3 tests: source pins tiers before the nil guard and the nil guard before started and PlayerRemoving; simulation starts once on the first call with tiers and ignores a later call. Studio Play frame owed. |
| 15 | `server/SeamRush.luau`: `SeamRush.close` looped over every player and called `publish("", 0, "", false)` per player, while `publish` itself loops over every player, so each close wrote every player N times. | Replaced the player loop with one `publish("", 0, "", false)` call. | `test_map_pass13_round15` 3 tests: source pins exactly one publish call in close and no `Players:GetPlayers()` loop; simulation counts one publish for three players. Studio Play frame owed. |
| 16 | `server/Hoverboard.luau`: `Hoverboard` used `Config.boardSpeed or 34` directly, so a NaN or non-positive configured speed became the rider WalkSpeed. | Read `boardSpeedRaw = tonumber(Config.boardSpeed)` and use it only when finite and above 0, otherwise 34. | `test_map_pass13_round16` 3 tests: source pins the NaN, infinity and positive checks and the 34 fallback; simulation maps NaN, 0 and -5 to 34 and keeps 28. Studio Play frame owed. |
| 17 | `client/SprintWind.luau`: `SprintWind`'s `CharacterRemoving` cleared the host and flags but never called `publish`, so player attributes still reported wind active after a respawn. | Added `publish()` after clearing `active` and `galeActive` inside the owner branch. | `test_map_pass13_round17` 3 tests: source pins publish after galeActive false inside the owner branch; simulation publishes false flags on leave. Studio Play frame owed. |
| 18 | `client/UltimateCinema.luau`: `Cinema.play` accepted a NaN, infinite, zero or negative `seconds`, so the cinematic span divided by a bad number and the watchdog delay used it. | Added a non-finite and `<= 0` guard after reading `seconds` and before `if playing`, falling back to `Cinema.SECONDS`. | `test_map_pass13_round18` 3 tests: source pins the guard before the playing check and the default fallback; simulation maps NaN, 0 and -1 to the default and keeps 2. Studio Play frame owed. |
| 19 | `client/PhotoHelper.luau`: `PhotoHelper.shoot` used `tonumber(distance) or 20` style values directly, so a NaN or infinite distance, height or angle built a NaN camera CFrame. | Validated `distanceN` (finite and above 0, else 20), `heightN` (finite, else 1.6) and `angleN` (finite, else 0) before use. | `test_map_pass13_round19` 3 tests: source pins the non-finite checks before `local camXZ` and the defaults; simulation maps bad values to defaults and keeps valid ones. Studio Play frame owed. |
| 20 | `client/DeepWellClient.luau`: `DeepWellClient.applyState` took `s.dust or 0` straight into `string.format("%d SHARDS")` and the chip, so a NaN, infinite or non-number dust threw or showed a bad balance. | Added a type and non-finite check after `local dust = s.dust or 0` that sets `dust = 0` before `shownDust` and the labels. | `test_map_pass13_round20` 3 tests: source pins the guard after the read and before `shownDust = dust` and the label format; headless spec sends NaN and infinity dust and reads `0 SHARDS` with the chip hidden. Studio Play frame owed. |

## Pass 13 rules

- Status: no round is done; every fixed round stays `TEST ONLY` until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item; each round is fresh against passes 6 to 12.
- No round is skipped; no Boofy read-only file, protected R6 file, movement or pickaxe source is edited.
- Pass 8 commit `180ace49` (read-only `GuidanceHud`, `BagClient`, `HudClient`) is not reverted; the breach stays recorded on both boards. The pass 9/10/11 carry round 1 `WalletHud`/`GuidanceHud` 320 px overlap stays skipped and logged for Boofy.
- Each round writes 3 tests first and shows them failing on the old source before the fix; the tests are `scripts/test/test_map_pass13_roundN.py`.
- No `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish work is edited.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: `TownDresser.luau` - `Dresser.start` set `started = true` before the `TownFolk` folder check, so a first call without `TownFolk` left `started` true and every later ret... | `test_map_pass13_round1` 3 pass; no Studio Play frame. |
| 2 | FIXED test-only: `MineAir.luau` - `MineAir.make` reused an old `MineAir` folder when it had slots, but when the old folder had no complete slots it fell through and made a new folde... | `test_map_pass13_round2` 3 pass; no Studio Play frame. |
| 3 | FIXED test-only: `MineAir.luau` - `MineAir.hum` made a new Sound and inserted a new `hums` row on every call for the same core, so one core could carry two hums. | `test_map_pass13_round3` 3 pass; no Studio Play frame. |
| 4 | FIXED test-only: `TreeDepth.luau` - `TreeDepth.start` had no started guard, so a second call reran the stand-down and rewrote the TreeControl handler. | `test_map_pass13_round4` 3 pass; no Studio Play frame. |
| 5 | FIXED test-only: `GirlCards.luau` - `Cards.start` skipped rebuilding when `GirlCardRemotes` held State, SetParty and Reveal, but did not require `Changed`; a partial folder without `C... | `test_map_pass13_round5` 3 pass; no Studio Play frame. |
| 6 | FIXED test-only: `GirlCards.luau` - `Cards.addBond` passed a NaN or infinite `amount` straight into `math.clamp(before + ..., 0, bar)` and stored NaN as the bond. | `test_map_pass13_round6` 3 pass; no Studio Play frame. |
| 7 | FIXED test-only: `GirlUltimate.luau` - `GirlUltimate.start` set `_started = true` before building the remotes and handlers, so a throw in wiring left the module permanently unstartable. | `test_map_pass13_round7` 3 pass; no Studio Play frame. |
| 8 | FIXED test-only: `GirlUltimate.luau` - `GirlUltimate`'s `watch` set `watching[model] = true` and never cleared it, so a removed model stayed watched forever. | `test_map_pass13_round8` 3 pass; no Studio Play frame. |
| 9 | FIXED test-only: `DayCycle.luau` - `DayCycle.setHour` passed `tonumber(hour)` straight into `math.clamp`, so a NaN or infinite hour produced a NaN hour and hold attribute. | `test_map_pass13_round9` 3 pass; no Studio Play frame. |
| 10 | FIXED test-only: `FallSave.luau` - `FallSave.start` connected `player.CharacterAdded` inside `watchPlayer` without storing the connection, so `PlayerRemoving` cleared the tables but ... | `test_map_pass13_round10` 3 pass; no Studio Play frame. |
| 11 | FIXED test-only: `MineMap.luau` - no seam cores printed a deep tier at (0, 0, 0) and a made-up 12-stud drop instead of unknown. | `test_map_pass13_round11` 3 pass; no Studio Play frame. |
| 12 | FIXED test-only: `NpcTalk.luau` - `NpcTalk.linesFor` walked `NpcTalk.LINES` with `pairs`, so a model name that matched two role words picked its lines in nondeterministic table order. | `test_map_pass13_round12` 3 pass; no Studio Play frame. |
| 13 | FIXED test-only: `WorldMotionClient.luau` - `WorldMotionClient.tick` checked `p.Parent` but never removed destroyed parts from the `moving` list, so dead parts were walked every tick and coun... | `test_map_pass13_round13` 3 pass; no Studio Play frame. |
| 14 | FIXED test-only: `SeamRush.luau` - `SeamRush.start(cavern)` set `started = true` before reading `cavern.TIERS`, so a call with no cavern started the module with nil tiers and every l... | `test_map_pass13_round14` 3 pass; no Studio Play frame. |
| 15 | FIXED test-only: `SeamRush.luau` - `SeamRush.close` looped over every player and called `publish("", 0, "", false)` per player, while `publish` itself loops over every player, so eac... | `test_map_pass13_round15` 3 pass; no Studio Play frame. |
| 16 | FIXED test-only: `Hoverboard.luau` - `Hoverboard` used `Config.boardSpeed or 34` directly, so a NaN or non-positive configured speed became the rider WalkSpeed. | `test_map_pass13_round16` 3 pass; no Studio Play frame. |
| 17 | FIXED test-only: `SprintWind.luau` - `SprintWind`'s `CharacterRemoving` cleared the host and flags but never called `publish`, so player attributes still reported wind active after a r... | `test_map_pass13_round17` 3 pass; no Studio Play frame. |
| 18 | FIXED test-only: `UltimateCinema.luau` - `Cinema.play` accepted a NaN, infinite, zero or negative `seconds`, so the cinematic span divided by a bad number and the watchdog delay used it. | `test_map_pass13_round18` 3 pass; no Studio Play frame. |
| 19 | FIXED test-only: `PhotoHelper.luau` - `PhotoHelper.shoot` used `tonumber(distance) or 20` style values directly, so a NaN or infinite distance, height or angle built a NaN camera CFrame. | `test_map_pass13_round19` 3 pass; no Studio Play frame. |
| 20 | FIXED test-only: `DeepWellClient.luau` - `DeepWellClient.applyState` took `s.dust or 0` straight into `string.format("%d SHARDS")` and the chip, so a NaN, infinite or non-number dust threw... | `test_map_pass13_round20` 3 pass; no Studio Play frame. |

## Round log

### Round 1

- **Owner:** `projects/hidden-gems-beta/src/server/TownDresser.luau`
- **Roasted:** `Dresser.start` set `started = true` before the `TownFolk` folder check, so a first call without `TownFolk` left `started` true and every later retry returned without dressing.
- **Fixed:** Moved `started = true` after the missing-folder early return, before `props = {}`.
- **Verified:** `test_map_pass13_round1` 3 pass: source pins guard before folder check and started after it; headless-free simulation shows missing folder then retry dresses once and a second start is a no-op. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 2

- **Owner:** `projects/hidden-gems-beta/src/server/MineAir.luau`
- **Roasted:** `MineAir.make` reused an old `MineAir` folder when it had slots, but when the old folder had no complete slots it fell through and made a new folder without destroying the old one, leaving two folders with the same name and `cost()` read the old one.
- **Fixed:** Added `existing:Destroy()` in the partial-folder branch after `if #slots > 0 then return end` and before the new folder is made.
- **Verified:** `test_map_pass13_round2` 3 pass: source pins destroy after the slots check and before the new folder; a valid existing folder still returns before any destroy; simulation shows partial folder replaced once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 3

- **Owner:** `projects/hidden-gems-beta/src/server/MineAir.luau`
- **Roasted:** `MineAir.hum` made a new Sound and inserted a new `hums` row on every call for the same core, so one core could carry two hums.
- **Fixed:** Added a loop over `hums` before any new Sound: when `hum.sound.Parent == core`, update `PlaybackSpeed` and return.
- **Verified:** `test_map_pass13_round3` 3 pass: source pins the existing-hum loop before `Instance.new("Sound")`, the pitch update and return; simulation keeps one hum per core. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 4

- **Owner:** `projects/hidden-gems-beta/src/server/TreeDepth.luau`
- **Roasted:** `TreeDepth.start` had no started guard, so a second call reran the stand-down and rewrote the TreeControl handler.
- **Fixed:** Added `local started = false`; `TreeDepth.start` returns early when started and sets `started = true` before `pcall(TreeDepth.run)`.
- **Verified:** `test_map_pass13_round4` 3 pass: source pins guard and started before the run call; second-start simulation runs once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 5

- **Owner:** `projects/hidden-gems-beta/src/server/GirlCards.luau`
- **Roasted:** `Cards.start` skipped rebuilding when `GirlCardRemotes` held State, SetParty and Reveal, but did not require `Changed`; a partial folder without `Changed` was kept and clients waiting for `Changed` never got it.
- **Fixed:** Added `and folder:FindFirstChild("Changed")` to the completeness check.
- **Verified:** `test_map_pass13_round5` 3 pass: source pins all four remote checks before `folder:Destroy()`; simulation shows a folder without Changed is incomplete and rebuilds. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 6

- **Owner:** `projects/hidden-gems-beta/src/server/GirlCards.luau`
- **Roasted:** `Cards.addBond` passed a NaN or infinite `amount` straight into `math.clamp(before + ..., 0, bar)` and stored NaN as the bond.
- **Fixed:** Coerced `amount` to `delta`, set `delta = 0` for NaN or +/-infinity, then clamped `before + delta`.
- **Verified:** `test_map_pass13_round6` 3 pass: source pins the delta guard before the clamp and the clamped delta use; simulation keeps bond unchanged on NaN and adds 5 on 5. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 7

- **Owner:** `projects/hidden-gems-beta/src/server/GirlUltimate.luau`
- **Roasted:** `GirlUltimate.start` set `_started = true` before building the remotes and handlers, so a throw in wiring left the module permanently unstartable.
- **Fixed:** Moved `GirlUltimate._started = true` to just before the final return, after the remote, fire and contract wiring.
- **Verified:** `test_map_pass13_round7` 3 pass: source pins `_started` after the remote and after `HG_UltContract` is set and before final return; simulation shows a failed run leaves the module retryable. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 8

- **Owner:** `projects/hidden-gems-beta/src/server/GirlUltimate.luau`
- **Roasted:** `GirlUltimate`'s `watch` set `watching[model] = true` and never cleared it, so a removed model stayed watched forever.
- **Fixed:** Added `model.AncestryChanged:Connect` in `watch` to set `watching[model] = nil` when the model has no parent.
- **Verified:** `test_map_pass13_round8` 3 pass: source pins AncestryChanged after watching set and before the attribute signal, with `watching[model] = nil` under `if not parent then`; simulation shows a removed model can be watched again. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 9

- **Owner:** `projects/hidden-gems-beta/src/server/DayCycle.luau`
- **Roasted:** `DayCycle.setHour` passed `tonumber(hour)` straight into `math.clamp`, so a NaN or infinite hour produced a NaN hour and hold attribute.
- **Fixed:** Read `wanted = tonumber(hour)`, replaced nil/NaN/+/-infinity with 12, then clamped `wanted` to 0..24.
- **Verified:** `test_map_pass13_round9` 3 pass: source pins the non-finite checks before the clamp and the 12 fallback; simulation maps NaN and infinity to 12 and keeps 9. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 10

- **Owner:** `projects/hidden-gems-beta/src/server/FallSave.luau`
- **Roasted:** `FallSave.start` connected `player.CharacterAdded` inside `watchPlayer` without storing the connection, so `PlayerRemoving` cleared the tables but left the connection attached to the player.
- **Fixed:** Added `local watchConns = {}`; `watchConns[player] = player.CharacterAdded:Connect(...)`; `PlayerRemoving` disconnects the stored connection and clears the entry.
- **Verified:** `test_map_pass13_round10` 3 pass: source pins stored connection and disconnect before table cleanup; simulation shows leaving one player disconnects only that connection. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 11

- **Owner:** `projects/hidden-gems-beta/src/server/MineMap.luau`
- **Roasted:** `MineMap.start` printed `deep tier at (0, 0, 0)` and a 12-stud drop when no seam core was found, because `deep` stayed at its zero average.
- **Fixed:** Built `deepText` from the real seam average only when `#seams > 0`, otherwise printed `deep tier unknown (no seam cores)`; the mouth line keeps its position and uses `deep tier %s`.
- **Verified:** `test_map_pass13_round11` 3 pass: source pins the `#seams > 0` branch and the unknown text and the real-core format; simulation maps no seams to unknown and one seam to its position and drop. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 12

- **Owner:** `projects/hidden-gems-beta/src/server/NpcTalk.luau`
- **Roasted:** `NpcTalk.linesFor` walked `NpcTalk.LINES` with `pairs`, so a model name that matched two role words picked its lines in nondeterministic table order.
- **Fixed:** Added `ROLE_ORDER` with the nine roles in fixed order and changed `linesFor` to loop over `ipairs(ROLE_ORDER)` and read `NpcTalk.LINES[role]`.
- **Verified:** `test_map_pass13_round12` 3 pass: source pins the ordered list and `ipairs(ROLE_ORDER)` loop with no `pairs(NpcTalk.LINES)`; simulation picks queue over walker for `Person_queue_walker`. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 13

- **Owner:** `projects/hidden-gems-beta/src/client/WorldMotionClient.luau`
- **Roasted:** `WorldMotionClient.tick` checked `p.Parent` but never removed destroyed parts from the `moving` list, so dead parts were walked every tick and counts stayed high.
- **Fixed:** Reworked `tick` to walk `moving` backwards; when `not p.Parent` it clears `seen[p]`, decrements `counts[m.kind]` with a zero floor, removes the row, then animates live parts.
- **Verified:** `test_map_pass13_round13` 3 pass: source pins reverse loop, `table.remove(moving, i)`, seen clear and count decrement; simulation prunes the dead row and keeps the live one. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 14

- **Owner:** `projects/hidden-gems-beta/src/server/SeamRush.luau`
- **Roasted:** `SeamRush.start(cavern)` set `started = true` before reading `cavern.TIERS`, so a call with no cavern started the module with nil tiers and every later call with tiers was refused.
- **Fixed:** Read `cavern.TIERS` first, return without setting started when `cavernTiers` is still nil, then set `started = true`.
- **Verified:** `test_map_pass13_round14` 3 pass: source pins tiers before the nil guard and the nil guard before started and PlayerRemoving; simulation starts once on the first call with tiers and ignores a later call. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 15

- **Owner:** `projects/hidden-gems-beta/src/server/SeamRush.luau`
- **Roasted:** `SeamRush.close` looped over every player and called `publish("", 0, "", false)` per player, while `publish` itself loops over every player, so each close wrote every player N times.
- **Fixed:** Replaced the player loop with one `publish("", 0, "", false)` call.
- **Verified:** `test_map_pass13_round15` 3 pass: source pins exactly one publish call in close and no `Players:GetPlayers()` loop; simulation counts one publish for three players. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 16

- **Owner:** `projects/hidden-gems-beta/src/server/Hoverboard.luau`
- **Roasted:** `Hoverboard` used `Config.boardSpeed or 34` directly, so a NaN or non-positive configured speed became the rider WalkSpeed.
- **Fixed:** Read `boardSpeedRaw = tonumber(Config.boardSpeed)` and use it only when finite and above 0, otherwise 34.
- **Verified:** `test_map_pass13_round16` 3 pass: source pins the NaN, infinity and positive checks and the 34 fallback; simulation maps NaN, 0 and -5 to 34 and keeps 28. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 17

- **Owner:** `projects/hidden-gems-beta/src/client/SprintWind.luau`
- **Roasted:** `SprintWind`'s `CharacterRemoving` cleared the host and flags but never called `publish`, so player attributes still reported wind active after a respawn.
- **Fixed:** Added `publish()` after clearing `active` and `galeActive` inside the owner branch.
- **Verified:** `test_map_pass13_round17` 3 pass: source pins publish after galeActive false inside the owner branch; simulation publishes false flags on leave. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 18

- **Owner:** `projects/hidden-gems-beta/src/client/UltimateCinema.luau`
- **Roasted:** `Cinema.play` accepted a NaN, infinite, zero or negative `seconds`, so the cinematic span divided by a bad number and the watchdog delay used it.
- **Fixed:** Added a non-finite and `<= 0` guard after reading `seconds` and before `if playing`, falling back to `Cinema.SECONDS`.
- **Verified:** `test_map_pass13_round18` 3 pass: source pins the guard before the playing check and the default fallback; simulation maps NaN, 0 and -1 to the default and keeps 2. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 19

- **Owner:** `projects/hidden-gems-beta/src/client/PhotoHelper.luau`
- **Roasted:** `PhotoHelper.shoot` used `tonumber(distance) or 20` style values directly, so a NaN or infinite distance, height or angle built a NaN camera CFrame.
- **Fixed:** Validated `distanceN` (finite and above 0, else 20), `heightN` (finite, else 1.6) and `angleN` (finite, else 0) before use.
- **Verified:** `test_map_pass13_round19` 3 pass: source pins the non-finite checks before `local camXZ` and the defaults; simulation maps bad values to defaults and keeps valid ones. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 20

- **Owner:** `projects/hidden-gems-beta/src/client/DeepWellClient.luau`
- **Roasted:** `DeepWellClient.applyState` took `s.dust or 0` straight into `string.format("%d SHARDS")` and the chip, so a NaN, infinite or non-number dust threw or showed a bad balance.
- **Fixed:** Added a type and non-finite check after `local dust = s.dust or 0` that sets `dust = 0` before `shownDust` and the labels.
- **Verified:** `test_map_pass13_round20` 3 pass: source pins the guard after the read and before `shownDust = dust` and the label format; headless spec sends NaN and infinity dust and reads `0 SHARDS` with the chip hidden. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

## Sync check for the two map specs broken by Round 13 source sync

- `scripts/test/test_map_pass11_round9.py` and `scripts/test/test_map_pass9_round12.py` failed on the old base with headless `findWait` yields because the shared shims built `DeepWellRemotes` and `GearRemotes` folders that were not parented to `ReplicatedStorage`, while the synced `GearPanel` and `DeepWellClient` now poll `ReplicatedStorage:FindFirstChild(...)`. Upstream `1967d5dd` had already aligned `scripts/test/test_map_pass4_round15.py` and `scripts/test/test_map_pass4_round16.py` (parenting `remotes`, `deepRemotes` and `gearRemotes` to `ReplicatedStorage`) in the same rebase window; the duplicate shim edits from this pass were dropped during the rebase onto `66d4d262`. Both specs were run on the rebased tree and pass (focused run: 15 tests across pass 11 round 9, pass 9 round 12, pass 7 round 13, pass 4 round 15 and round 16, all OK). No game source changed for this fix.
- During the same rebase, round 11's first draft (FallSave stuck log) was found to repeat the upstream pass 12 repo-side round 20 fix (`previousSpot`); it was replaced with a fresh MineMap round before push. The upstream FallSave fix and this pass's round 10 watch-connection fix are both kept.

## Close-out (plan side)

- **Attempted:** 20 rounds. **Fixed test-only:** 20 (rounds 1 to 20). **Skipped:** 0. **Done:** 0. **Real Studio Play frames:** 0.
- **Failing first:** all 20 test files ran against the old source as 60 tests and every round failed before its fix (first run: 56 failed or errored of 60; 4 tests that passed were tightened to check the fixed ordering and then failed on the old source as well).
- **After fixes:** all 20 files `scripts/test/test_map_pass13_round1.py` to `round20.py` ran 60 tests, 60 pass, 0 fail, 0 skip. Related existing tests (`test_day_cycle`, pass 11 round 9, pass 9 round 12, pass 7 round 13, pass 4 round 15/16, `test_ore_grades`, pass 12 round 20) ran 57 tests, all pass.
- **Tests adjusted during the round:** `round1` test 1 now also checks guard before folder; `round6` slice ends at `Cards.meet`; `round11` is the fresh MineMap replacement (3 tests failed first, then passed); `round13` simulation uses hashable part ids; `round14` simulation returns when `cavernTiers` is still nil; `round16` expects the `==` NaN check used by the source; `round20` calls `base9.base.base.luau_binary()`. No assertion was weakened.
- **Checks:** `test_all_luau_parse` (145 src files, 0 syntax errors; 274 .luau checked, 0 rejected), beta Rojo build ok, `maintain.py --check`, `day_page.py --check`, `queue_check.py`, `baseline.py verify`, `proof_ledger.py --check`. Two older specs were updated for the new guard order this pass introduced: `test_map_pass10_round10` (TownDresser) and `test_map_pass10_round7` (SeamRush). Full suite on the final rebased tree with `.tools/luau`: 2867 tests, 8 skipped, 21 failures + 1 error, 0 in pass 13 (10 stale map specs: pass 4 round 10, pass 6 round 19/20, pass 7 round 19/round 2; 8 old proof hashes in `test_proof_contract`; 1 old hash in `test_save_gap`; 1 board-silent `BOARD-BOOFY.md`; 1 `test_card_render` import error from the missing DejaVu font; 1 movement pass 13 count-mirror test outside this pass, because its report pins the README suite count and map pass 13 added 60 tests).
- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement or pickaxe source, `SAVE-LOCK.md`, save or publish touched.
- **Needs:** Master's PC Studio Play frames for all 20 rounds (and all earlier TEST ONLY rounds); Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

