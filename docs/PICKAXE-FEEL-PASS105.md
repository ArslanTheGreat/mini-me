# Pickaxe Feel Pass 105 (TEST ONLY)

Base `0596b8e77` on `main`. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

Lane source edits only in local `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau`, copied byte-identical to the map. Protected `Pickaxe.luau`, `Tools.luau`, `MineLifeClient.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, `PickaxeJuice.luau`, `Save.luau`, `Config.luau`, ride, movement, mine and origin files are unedited. Boofy HUD files untouched.

## Target 1 - five tier meshes missing at once

Scenario: all five borrowed meshes (`starter`, `steel`, `titanium`, `obsidian`, `void`) are missing from `ReplicatedStorage.ToolMeshes` at the same time. Swap across each missing tier and back to a real one.

- Tiers and borrows: wood/stone -> `starter`, copper/iron -> `steel`, gold/crystal -> `titanium`, obsidian -> `obsidian`, uranium -> `void`.
- Carry `reportMissingTier(tool, tierNow)` and `TIER_MISSING_REPORT[tierNow]` keep one report per **tier key** per session. With all five templates missing:
  - wood reports once (starter missing)
  - stone reports once (starter missing)
  - copper reports once (steel missing)
  - iron reports once (steel missing)
  - gold reports once (titanium missing)
  - crystal reports once (titanium missing)
  - obsidian reports once (obsidian missing)
  - uranium reports once (void missing)
  - a repeat pass over all eight tiers adds **0** new reports; total 8 reports, one per tier key.
- Every swap opens one carry state only (`state = st`, old state released), and the protected part fallback is visible Parts (shaft 3.3 x 0.18 x 0.18, head 2.2) with `HandleKind = "parts"`, so there is no invisible or ghost pickaxe. Carry `resolve` keeps the fallback handle and HGGrip, so the tool is never dropped.
- `tierGripXFor` measures the fallback X-long shaft at 3.3 -> stowed grip 1.26489, so the fallback also keeps head on shaft.
- Protected `Pickaxe.build` prints its own `[Pick] ... no mesh ...` line on each build; that is outside lane and reported only. The lane prints `[Carry] feel pass 105`-tagged missing-tier report once per tier.

## Target 2 - price and power curve report (live ladder values, numbers only)

Live `PickaxeLadder.rows` at `0596b8e77`:

| tier | Shards price | exp price | speed column | gap seconds | swings/sec = 1/gap | pick power level | TOOL power flag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| wood | 0 | 0 | 1.00 | 0.900 | 1.1111 | 1 | 0 |
| stone | 250 | 20 | 1.03 | 0.874 | 1.1442 | 2 | 1 |
| copper | 650 | 45 | 1.07 | 0.841 | 1.1891 | 3 | 1 |
| iron | 1600 | 100 | 1.11 | 0.811 | 1.2330 | 4 | 1 |
| gold | 3800 | 220 | 1.15 | 0.783 | 1.2771 | 5 | 1 |
| crystal | 9000 | 500 | 1.19 | 0.756 | 1.3228 | 6 | 1 |
| obsidian | 21000 | 1200 | 1.24 | 0.726 | 1.3774 | 7 | 1 |
| uranium | 48000 | 3000 | 1.28 | 0.703 | 1.4225 | 8 | 1 |

### Step rises

| step | Shards rise (exact and multiple of previous) | exp rise (exact and multiple of previous) | break speed: gap change (seconds and %) | swings/sec change (%) | speed column change (%) | hit power: pick level change | TOOL power flag change |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| wood -> stone | +250 (free to 250) | +20 (free to 20) | -0.026 s (-2.89%) | 1.1111 -> 1.1442 (+2.97%) | +0.03 (+3.00%) | 1 -> 2 (+1 level, +100% over wood) | 0 -> 1 |
| stone -> copper | +400 (2.6000x) | +25 (2.2500x) | -0.033 s (-3.78%) | 1.1442 -> 1.1891 (+3.92%) | +0.04 (+3.88%) | 2 -> 3 (+1 level, +50.0%) | 1 -> 1 (no change) |
| copper -> iron | +950 (2.4615x) | +55 (2.2222x) | -0.030 s (-3.57%) | 1.1891 -> 1.2330 (+3.70%) | +0.04 (+3.74%) | 3 -> 4 (+1 level, +33.3%) | 1 -> 1 (no change) |
| iron -> gold | +2200 (2.3750x) | +120 (2.2000x) | -0.028 s (-3.45%) | 1.2330 -> 1.2771 (+3.58%) | +0.04 (+3.60%) | 4 -> 5 (+1 level, +25.0%) | 1 -> 1 (no change) |
| gold -> crystal | +5200 (2.3684x) | +280 (2.2727x) | -0.027 s (-3.45%) | 1.2771 -> 1.3228 (+3.57%) | +0.04 (+3.48%) | 5 -> 6 (+1 level, +20.0%) | 1 -> 1 (no change) |
| crystal -> obsidian | +12000 (2.3333x) | +700 (2.4000x) | -0.030 s (-3.97%) | 1.3228 -> 1.3774 (+4.13%) | +0.05 (+4.20%) | 6 -> 7 (+1 level, +16.7%) | 1 -> 1 (no change) |
| obsidian -> uranium | +27000 (2.2857x) | +1800 (2.5000x) | -0.023 s (-3.17%) | 1.3774 -> 1.4225 (+3.27%) | +0.04 (+3.23%) | 7 -> 8 (+1 level, +14.3%) | 1 -> 1 (no change) |

### Plain curve answer (numbers, not opinion)

- Shards price rises by 2.2857x to 2.6000x each step after wood; the multiple falls slowly from 2.6000x (stone -> copper) to 2.2857x (obsidian -> uranium). The absolute step jumps are +250, +400, +950, +2200, +5200, +12000, +27000; the two largest absolute jumps are **crystal -> obsidian +12000** and **obsidian -> uranium +27000**.
- exp rises by 2.2000x to 2.5000x each step after wood; the top step **obsidian -> uranium is +1800 (2.5000x)**, the largest exp ratio.
- Break speed does **not** follow the 2.29x-2.60x price multiple. Gap only falls 2.89% to 3.97% per step (0.900 s to 0.703 s total, 1.280x faster); swings/sec rises 2.97% to 4.13% per step (1.1111 to 1.4225, 1.280x faster); the ladder speed column rises 1.00 to 1.28 (+28.0% total).
- Hit strength: `PickaxeHit.powerMeets` uses pick level 1 to 8, so it rises +1 level every tier (+100%, +50.0%, +33.3%, +25.0%, +20.0%, +16.7%, +14.3%). `PhysicalMining.TOOL` power flag is 0 at wood and 1 for all seven higher tiers, so that flag jumps once at **wood -> stone** and is flat for stone through uranium.
- Fair-curve numbers: price rises 2.29x-2.60x (Shards) and 2.20x-2.50x (exp) per step while break speed rises only 1.03x-1.04x per step and pick level adds +1. The largest Shards/exp step jump is at the top two steps (crystal -> obsidian +12000 Shards/+700 exp; obsidian -> uranium +27000 Shards/+1800 exp). The hit-power flag has a single jump at wood -> stone. No ladder edit; owner decision.

## Target 3 - three-swing pattern while a tier mesh is missing

- Protected `PickaxeClip` pattern order is stage 1 down, stage 2 left, stage 3 right. `MineLifeClient` runs `PickaxeClip.patternStep` and writes the stage attributes; Carry and Juice read stage in the same order (`HG_ImpactStage`, `HG_ComboStage`, `HG_SwingStage`), and Carry reports `HG_PickCarryStage` clamped 1 to 3.
- Juice `STAGE_FEEL`, `STAGE_SWING` and `ARC_DIRECTION` rows are keyed by stage, not by mesh template: down (`sweep = 0`, `tilt = 0`, `side = 0`), left (`sweep = -1`, `tilt = -14`, `side = -0.28`), right (`sweep = 1`, `tilt = 14`, `side = +0.28`). They still run down, left, right when the tier key resolves to a visible part fallback because `tierKeyOf` reads the tool Tier attribute (`uranium`, etc.) and `profileNow()` looks up `Juice.PROFILES[key]`, not the mesh.
- Fallback handle is X-long 3.3 (`HandleKind = "parts"`), carry resolves it and stows at 1.26489; Juice arc weight from the live tier still applies, so the slash tint, weight, pitch and down/left/right shape stay intact with no missing-model visual fault and no error.
- Protected pattern owner is `MineLifeClient`/`PickaxeClip`; no protected edit. Lane proves Carry and Juice keep stage 1/2/3 clean on the fallback.

## Target 4 - arc and sound pitch for all eight tiers (live ladder values)

Juice builds `PROFILES[key].trailWidth = 1.00 + 0.50 * k` from the live ladder order, where `k = (index - 1) / 7` for wood (index 1) to uranium (index 8). Pass 105 makes:
- sound pitch heavier at the top: `tierPitchFor = clamp(1.08 - (trailWidth - 1.00) * 0.24, 0.96, 1.08)`; wood 1.08 down to uranium 0.96;
- arc weight bigger at the top: `tierArcFor = clamp(1 + (trailWidth - 1.00) * 0.40, 1, 1.3)`; wood 1.00 up to uranium 1.20, applied to slash radius, length and thickness.

| tier | index | trailWidth | sound pitch | pitch step | arc weight | arc step | arc radius (base 2.0) | arc length (base 0.74) | arc thickness (base 0.16) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| wood | 1 | 1.0000 | 1.08000 | - | 1.00000 | - | 2.0000 | 0.7400 | 0.1600 |
| stone | 2 | 1.0714 | 1.06286 | -0.01714 | 1.02857 | +0.02857 | 2.0571 | 0.7611 | 0.1646 |
| copper | 3 | 1.1429 | 1.04571 | -0.01714 | 1.05714 | +0.02857 | 2.1143 | 0.7823 | 0.1691 |
| iron | 4 | 1.2143 | 1.02857 | -0.01714 | 1.08571 | +0.02857 | 2.1714 | 0.8034 | 0.1737 |
| gold | 5 | 1.2857 | 1.01143 | -0.01714 | 1.11429 | +0.02857 | 2.2286 | 0.8246 | 0.1783 |
| crystal | 6 | 1.3571 | 0.99429 | -0.01714 | 1.14286 | +0.02857 | 2.2857 | 0.8457 | 0.1829 |
| obsidian | 7 | 1.4286 | 0.97714 | -0.01714 | 1.17143 | +0.02857 | 2.3429 | 0.8669 | 0.1874 |
| uranium | 8 | 1.5000 | 0.96000 | -0.01714 | 1.20000 | +0.02857 | 2.4000 | 0.8880 | 0.1920 |

- Every tier has a distinct pitch: adjacent pitch difference is **0.01714** for every step wood -> stone -> copper -> iron -> gold -> crystal -> obsidian -> uranium. **No tier pair of neighbours sounds the same.**
- Top tiers sound heavier: pitch falls monotonically from wood 1.08000 to uranium 0.96000; arc weight rises monotonically from 1.00000 to 1.20000, so uranium slash radius is 2.4000 (+20%), length 0.8880 (+20%) and thickness 0.1920 (+20%) against wood.
- All eight tiers use the live ladder order/trail width; no hard-coded tier names or prices. Existing pitch lock for layer/tail/break knock stays (`soundTierPitch`), and arc weight follows the live tier in hand through `profileNow().key`.

## Outside-lane faults (reported only, no edits)

- Protected `Pickaxe.luau` in-hand `size.X` grip remains from pass 104: 0.09630 to 0.09928 vs longest-axis 1.26489; all eight tiers affected. Owner decision.
- Protected `Pickaxe.build` prints its own `[Pick] ... no mesh ...` line on each build when a template is missing; lane prints once per tier per session. Owner decision if the protected line should dedupe.
- Protected ladder fair-curve numbers above: price rises 2.29x-2.60x per step while break speed rises 1.03x-1.04x and hit power +1 level with TOOL flag flat after wood; top absolute jumps +12000 and +27000 Shards. Owner decision on any rebalance.
- Protected `MineLifeClient.luau` owner faults stand: mouse press repeat, touch-only drag cancel in `finishPress`, no `HG_PickSwingReset` pattern reset listener. No edit.
- Pass 98 Part A stands: BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Arslan and Boofy decision.
- Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `MineLifeClient.luau`, `PickaxeLadder.luau`, `PickaxeTiers.luau`, `Save.luau`, ride, movement, mine, origin files, Boofy HUD files and `SAVE-LOCK.md` untouched.

## Close-out (2026-12-19 18:49 CST (Saturday))

Fix commit `970a3d6a0`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.069s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.051s OK`.
- Focused pickaxe: `Ran 2421 tests in 2.860s FAILED (failures=195, errors=56, skipped=227)`; 2401 baseline tests + 20 pass 105 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.422s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10555` tests (10535 at pass 104 + 20 pass 105).

### Proof (`captures/pickaxe-feel-pass105/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 105 (owed on TahaLaptop and the owner's phone)
1. All five borrowed meshes missing: swap all eight tiers, visible part fallback, 8 one-time tier reports, no ghost, no drop, quiet return to a real mesh.
2. Fallback three swings: down, left, right, clean visual.
3. Wood vs uranium: wood higher pitch and smaller arc, uranium lower pitch and bigger arc; every neighbour differs.
4. Ready prints: `[Carry] feel pass 105 ready:` and `[Juice] feel pass 105 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.


## Fresh origin merge (2026-12-19 18:51 CST (Saturday))

Fetched `origin/main` `5992d7917` (14 commits ahead of base `0596b8e77`) and merged keeping both sides of every conflict: `BOARD-BUFFY.md`, `docs/BUCK-HANDOFF.md`, `docs/CURRENT-STATE.md`, `docs/WHERE-WE-ARE.md` keep both BUCK sections, `projects/hidden-gems/progress.json` keeps both check entries, `docs/PROOF-LEDGER.md` and `plans/QUEUE-REPO.md` auto-merged both sides, and `README.md` count mirror was rewritten by `maintain.py`.

Merged checks: pass 105 `Ran 20 tests in 0.058s OK`; focused pickaxe `Ran 2421 tests in 3.291s FAILED (failures=195, errors=56, skipped=227)` (same baseline, 0 new); pass 95-98 `Ran 80 tests in 0.211s FAILED (failures=20)` all outside-lane PhysicalMining parity; parser `Ran 3 tests in 0.001s OK (skipped=3)`; ledger `TEST ONLY: 7042 rows`; queue OK. Merged count mirror `10615` tests. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.


## Fresh origin merge 2 (2026-12-19 18:53 CST (Saturday))

Origin advanced again before push: fetched `origin/main` `fbf8dca9f` (card audit pass 71) and merged keeping both sides of every conflict in `BOARD-BUFFY.md`, `docs/BUCK-HANDOFF.md`, `docs/CURRENT-STATE.md`, `docs/WHERE-WE-ARE.md` and `projects/hidden-gems/progress.json`; ledger, queue and README count mirror kept both sides through auto-merge and `maintain.py`.

Merged checks: pass 105 `Ran 20 tests in 0.065s OK`; focused pickaxe `Ran 2421 tests in 3.009s FAILED (failures=195, errors=56, skipped=227)` (same baseline, 0 new); pass 95-98 `Ran 80 tests in 0.283s FAILED (failures=20)` all outside-lane PhysicalMining parity; parser `Ran 3 tests in 0.002s OK (skipped=3)`; ledger `TEST ONLY: 7062 rows`; queue OK. Merged count mirror `10635` tests. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
