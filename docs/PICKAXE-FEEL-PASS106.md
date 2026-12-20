# Pickaxe Feel Pass 106 (TEST ONLY)

Base `3074e9cc9` on `main`. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

Lane source edits only in local `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau`, copied byte-identical to the map. Protected `Pickaxe.luau`, `Tools.luau`, `MineLifeClient.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, `PickaxeJuice.luau`, `Save.luau`, `Config.luau`, ride, movement, mine and origin files are unedited. Boofy HUD files untouched.

## Target 1 - fair curve proposal for Arslan (report only, numbers only, no ladder edits)

Live ladder rows at `3074e9cc9`: wood `0/0`, stone `250/20`, copper `650/45`, iron `1600/100`, gold `3800/220`, crystal `9000/500`, obsidian `21000/1200`, uranium `48000/3000`. Gaps: `0.900, 0.874, 0.841, 0.811, 0.783, 0.756, 0.726, 0.703` seconds. Clip length is fixed `20 / 30 = 0.6667` s on every tier. Protected `PickaxeLadder.GAP_MIN = 0.70` s. The current gap is `round(GAP_BASE / speed, 3)` clamped to `[0.70, 0.900]`.

### Step by step: what break speed would match the price, and what it is now

| step | Shards price change and multiple | match price: break-speed rise needed | match price: gap needed | now: gap change | now: swings/sec = 1/gap change | now: ladder speed column change |
| --- | --- | --- | ---: | --- | --- | ---: |
| wood -> stone | +250 (free to 250) | no finite match (0 has no multiple) | no finite value | 0.900 -> 0.874 s | 1.1111 -> 1.1442 (+2.97%) | 1.00 -> 1.03 (+3.00%) |
| stone -> copper | +400 (2.6000x) | +160.00% (2.6000x) | 0.33615 s (0.874 / 2.6) | 0.874 -> 0.841 s | 1.1442 -> 1.1891 (+3.92%) | 1.03 -> 1.07 (+3.88%) |
| copper -> iron | +950 (2.4615x) | +146.15% (2.4615x) | 0.13656 s (0.33615 / 2.4615) | 0.841 -> 0.811 s | 1.1891 -> 1.2330 (+3.70%) | 1.07 -> 1.11 (+3.74%) |
| iron -> gold | +2200 (2.3750x) | +137.50% (2.3750x) | 0.05750 s (0.13656 / 2.375) | 0.811 -> 0.783 s | 1.2330 -> 1.2771 (+3.58%) | 1.11 -> 1.15 (+3.60%) |
| gold -> crystal | +5200 (2.3684x) | +136.84% (2.3684x) | 0.02428 s (0.05750 / 2.3684) | 0.783 -> 0.756 s | 1.2771 -> 1.3228 (+3.57%) | 1.15 -> 1.19 (+3.48%) |
| crystal -> obsidian | +12000 (2.3333x) | +133.33% (2.3333x) | 0.01040 s (0.02428 / 2.3333) | 0.756 -> 0.726 s | 1.3228 -> 1.3774 (+4.13%) | 1.19 -> 1.24 (+4.20%) |
| obsidian -> uranium | +27000 (2.2857x) | +128.57% (2.2857x) | 0.00455 s (0.01040 / 2.2857) | 0.726 -> 0.703 s | 1.3774 -> 1.4225 (+3.27%) | 1.24 -> 1.28 (+3.23%) |

Top tier seam used for break time: a `16`-hit seam (`Config.economy.qualityHits[5] = 16`, the hardest grade V row) hit by the top pick, uranium (pick level 8). With `PhysicalMining` progression (`hits += 1 + floor((8-1)/2) = 4`, plus the `%3` and `%2` bonus steps) uranium breaks a 16-hit seam in **3 swings**.
- Current uranium gap `0.703` s: breaking hit is `2 * 0.703 = 1.406` s after swing 1 starts; the next swing slot is `3 * 0.703 = 2.109` s.
- For comparison, wood on the same 16-hit seam takes 16 swings: `15 * 0.900 = 13.500` s to the breaking hit, next slot `16 * 0.900 = 14.400` s.

### Three simple options

| option | what changes | top seam break time (uranium, 16 hits, 3 swings) | price fit after option |
| --- | --- | --- | --- |
| A. Speed-only: lift swing speed per tier to match the price multiple exactly | gaps above; wood 0.900, stone 0.874, copper 0.33615, iron 0.13656, gold 0.05750, crystal 0.02428, obsidian 0.01040, uranium 0.00455 s | breaking hit `2 * 0.00455 = 0.00910` s (9.1 ms); next slot `3 * 0.00455 = 0.01366` s | finite steps match price exactly, but gaps fall below protected `GAP_MIN = 0.70` s and below the fixed `0.6667` s clip from stone -> copper onward. Not legal with the current floor and clip. Needs protected floor/clip and animation change. |
| B. Price-only: cut the top two prices to match current break speed | obsidian `21000 -> 9372` (cut `11628`, `-55.37%`); uranium `48000 -> 9679` (cut `38321`, `-79.84%`); gaps unchanged | unchanged: breaking hit `1.406` s; next slot `2.109` s | crystal -> obsidian price `9372 / 9000 = 1.0413x` matches current `+4.13%` swings/sec; obsidian -> uranium price `9679 / 9372 = 1.0328x` matches current `+3.27%` swings/sec; lower six steps stay unchanged (`2.29x-2.60x` against `1.03x-1.04x`). |
| C. Both at the protected floor: top two gaps to `0.700` s and top two prices cut to match that speed | obsidian and uranium gaps set to `0.700` s; obsidian `21000 -> 9720` (cut `11280`, `-53.71%`); uranium `48000 -> 9720` (cut `38280`, `-79.75%`) | `2 * 0.700 = 1.400` s breaking hit; next slot `2.100` s (only `0.006` s faster than now) | crystal -> obsidian speed `0.756 / 0.700 = 1.08x` matches price `9720 / 9000 = 1.08x`; obsidian -> uranium speed `0.700 / 0.700 = 1.00x` matches price `1.00x`. Lower six steps stay unchanged. Shows the `0.70` s floor limits speed gain to `0.006` s on the top seam. |

Plain numbers for Arslan: current price rises `2.2857x-2.6000x` per step while break speed rises `1.03x-1.04x` per step (`+2.97%` to `+4.13%` swings/sec). To match price exactly with speed needs `+128.57%` to `+160.00%` per step and gaps of `0.00455` s to `0.33615` s, which breaks the `0.70` s floor and `0.6667` s clip. Cutting only the top two prices to match current speed needs obsidian `9372` and uranium `9679` and leaves top break time at `1.406` s. Doing both at the current floor needs obsidian and uranium `9720` and leaves top break time at `1.400` s. Any larger speed gain needs the protected floor, clip and animation changed; no ladder edit here.

## Target 2 - swing gap timing proof (0.900 to 0.703 s, no dropped beat, reset on swap and rejoin)

Live gap chain:
- `PickaxeLadder.rows` gaps: wood `0.900`, stone `0.874`, copper `0.841`, iron `0.811`, gold `0.783`, crystal `0.756`, obsidian `0.726`, uranium `0.703`.
- `PickaxeLadder.gapFor(pick)` computes `round(GAP_BASE / speed, 3)` clamped to `[GAP_MIN 0.70, GAP_BASE 0.900]`; `PickaxeTiers.forPick` rows use `Ladder.gapFor(i)`; `Config.economy.toolSwingGap` is `{ gapFor(1)..gapFor(8) }` = `0.900, 0.874, 0.841, 0.811, 0.783, 0.756, 0.726, 0.703`.
- Server `PhysicalMining.TOOL[i] = { gap = GAP[i], ... }`; server cooldown refuses a hit while `now - lastSwing[player] < tool.gap`, and returns `readyAt = workspace:GetServerTimeNow() + tool.gap`.
- Client `MineLifeClient.swingGap()` returns the equipped tool `Cooldown` attribute when valid, else `PickaxeTiers.forPick(pickTier()).gap`; `swing()`/`beginPress` set `nextSwingAt = now + swingGap()`; `patternBeat` and press handlers wait until `now >= nextSwingAt`; one outstanding hit per press (`press.waiting`) and one hit per click, so no extra beat starts early. Same gap on client and server, so every tier plays its ladder gap.
- No dropped beat: `PickaxeClip.PATTERN_NEXT = {2,3,1}` and `patternStep` only advances after click contact; `nextSwingAt` gates the next click; server rejects early swings with the same `tool.gap`; held press waits and fires the next swing at `now >= nextSwingAt` without skipping a stage.
- Swap reset: MineLifeClient `Equipped` cancels press, calls `patternReset`, stops pattern loop, sets `nextSwingAt = 0`; next click calls `swingGap()` on the new tool/tier and sets `nextSwingAt = now + newGap`. Server `toolOf(player)` reads the tool in hand on every swing and uses its `gap`; a swap changes the enforced gap to the new tier. Carry `noteTierChange` writes `HG_PickCarryTier` and `HG_PickSwingReset` and clears old carry swing timing (`wasSwinging=false`, lean/lift/drop zero).
- Rejoin reset: MineLifeClient `CharacterAdded` and `CharacterRemoving` cancel press, `patternReset`, stop pattern loop, `nextSwingAt = 0`; after `0.6` s `watchTools()` rebinds the new tools and first click uses the tier gap from the new tool. Server `lastChar[player] ~= bodyChar` clears `lastSwing[player] = nil`, so a new life does not wait out the old life's clock. Carry `attach` resets `HG_PickSwingReset` and the tier key on the new character.

Outside-lane note: protected `MineLifeClient` gets its reset from `Equipped` and `CharacterAdded`, not from the `HG_PickSwingReset` attribute. No protected edit; report only.

## Target 3 - two ready prints appear once per session at most, never on a swing

- Carry adds `FEEL106_READY_PRINTED = false` and `printFeel106ReadyOnce(message)`; Juice adds the same guard. Each guard returns before `print` after the first call, so the line prints at most once per session even if the helper is called again.
- The pass 106 ready lines are top-level calls at module load only: `[Carry] feel pass 106 ready: ...` and `[Juice] feel pass 106 ready: ...`. They are not inside `step`, `attach`, `detach`, `swingSlash`, `hitSound`, `patternBeat`, `swing` or any input handler, so a swing or fight cannot print them.
- The pass 105 ready lines also stay top-level module prints, one per session load. No ready line is inside a swing or hit path.
- Tests simulate calling the guard three times and count one print, and assert both pass 106 ready strings occur once at top level outside fight function blocks.

## Target 4 - arc weight stays visual only, never changes hit radius or damage

- Juice `tierArcFor(key)` maps live `trailWidth` to arc weight `1.00` wood to `1.20` uranium; `tierArcWeight` is applied only in `swingSlash` to the visual arc parts `radius`, `length` and `thickness` (wood radius `2.0000`, length `0.7400`, thickness `0.1600`; uranium radius `2.4000`, length `0.8880`, thickness `0.1920`).
- Hit radius is stat/server driven: `PickaxeHit.REACH = 13`; `PhysicalMining.nearestSeam` uses `d <= REACH` and `PickaxeHit.inRange(d, facing, REACH)`; `MineLifeClient.reachNow()` reads the tool Reach fallback `13`. Juice `tierArcFor`, `tierArcWeight` and the arc parts are never read by `PhysicalMining`, `PickaxeHit` or `MineLifeClient`; Juice writes no attributes and has no damage, hit or Shards code.
- Damage is stat driven: server progression uses pick level (`1 + floor((clamp(pick,1,8)-1)/2)` plus `%3` and `%2` bonus steps) and `PickaxeHit.powerMeets` tier gate; Juice `hitNumberPoints(pick, hitsBefore, dealt)` replays that stat rule from pick level and `MineStr`/`LastHitPoints`, never from arc weight.
- Proof by numbers: for the 16-hit top seam, pick level 8 gives 3 swings and pick level 1 gives 16 swings at any arc weight; uranium arc weight `1.20` changes visual radius from `2.0` to `2.4` studs (`+0.4` studs) while hit reach stays `13` studs and hit points stay unchanged. Forge rule holds: stat-driven hit, visual head and arc.

## Outside-lane faults (reported only, no edits)

- Protected `Pickaxe.luau` in-hand `size.X` grip remains from pass 104: `0.09630` to `0.09928` vs longest-axis `1.26489`; all eight tiers affected. Owner decision.
- Protected `Pickaxe.build` prints its own `[Pick] ... no mesh ...` line on each build when a template is missing; lane prints once per tier per session. Owner decision.
- Protected `MineLifeClient.luau` owner faults stand: mouse press repeat, touch-only drag cancel in `finishPress`, no `HG_PickSwingReset` listener; gap reset is through `Equipped` and `CharacterAdded`. No edit.
- Protected ladder fair curve: price rises `2.29x-2.60x` per step while break speed rises `1.03x-1.04x`; top seam current break time `1.406` s; options A/B/C above need Arslan's decision and any ladder/floor/clip edit stays protected. No edit.
- Existing Juice fight-path diagnostics `[Juice] hit ...`, `[Juice] event type ...`, `[Juice] tier ...` from earlier passes remain outside the two ready prints; owner decision if those should also be quieted. No change.
- Pass 98 Part A stands: BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Arslan and Boofy decision.
- Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `MineLifeClient.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, `Save.luau`, ride, movement, mine, origin files, Boofy HUD files and `SAVE-LOCK.md` untouched.

## Close-out (2026-12-19 19:06 CST (Saturday))

Fix commit `920d671e7`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.080s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.079s OK`.
- Focused pickaxe: `Ran 2441 tests in 4.216s FAILED (failures=195, errors=56, skipped=227)`; 2421 baseline tests + 20 pass 106 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.345s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10655` tests (10635 at pass 105 merge + 20 pass 106).

### Proof (`captures/pickaxe-feel-pass106/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 106 (owed on TahaLaptop and the owner's phone)
1. Curve decision is for Arslan; no ladder edit in this pass.
2. Gap check: wood 0.900 s, uranium 0.703 s; swap wood to uranium and click at once; rejoin and click at once; each uses its tier gap and no beat is skipped.
3. Ready prints: `[Carry] feel pass 106 ready:` and `[Juice] feel pass 106 ready:` once at load, never on swings or in a fight.
4. Arc visual only: uranium slash 20% bigger (radius 2.4 vs 2.0 studs) while hit reach stays 13 studs and damage numbers stay the same. R6 only, C0 only, no Right Shoulder.Transform, no R15.


## Fresh origin merge (2026-12-19 19:07 CST (Saturday))

Fetched `origin/main` `88d05b8b8` (14 commits ahead of base `3074e9cc9`) and merged keeping both sides of every conflict: `BOARD-BUFFY.md`, `docs/BUCK-HANDOFF.md`, `docs/CURRENT-STATE.md`, `docs/WHERE-WE-ARE.md` keep both BUCK sections, `projects/hidden-gems/progress.json` keeps both check entries, `docs/PROOF-LEDGER.md` and `plans/QUEUE-REPO.md` auto-merged both sides, and `README.md` count mirror was rewritten by `maintain.py`.

Merged checks: pass 106 `Ran 20 tests in 0.068s OK`; focused pickaxe `Ran 2441 tests in 3.342s FAILED (failures=195, errors=56, skipped=227)` (same baseline, 0 new); pass 95-98 `Ran 80 tests in 0.415s FAILED (failures=20)` all outside-lane PhysicalMining parity; parser `Ran 3 tests in 0.002s OK (skipped=3)`; ledger `TEST ONLY: 7142 rows`; queue OK. Merged count mirror `10715` tests. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
