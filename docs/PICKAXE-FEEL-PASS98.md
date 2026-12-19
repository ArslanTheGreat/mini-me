# Pickaxe Feel Pass 98 - tier swap sound and hit beat, and origin 3cf6e494d parity report (TEST ONLY)

TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Lane files changed: `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` plus byte-identical map copies. No protected file was edited.

## Part A - origin merge 3cf6e494d parity and old-pin report (reported only, not fixed)

Base checked: `1c84d455c` before the origin range and `3cf6e494d` after it. Current tree at pass 98 time has the same 37 BETA/map mismatches (pass 97 fixed the `PickaxeJuiceClient` pair that also differed at `3cf6e494d`). Origin commits introduced 17 of the 37 mismatches; 20 already differed before the range. The map copy was not updated when the origin commits changed BETA source, so parity tests fail on these 36 pairs. This pass did not edit any of them.

### Every file whose BETA and map copies now differ (37)

| BETA copy | Map copy | Origin commit that introduced the mismatch | Origin commits in range touching either side |
| --- | --- | --- | --- |
| `projects/hidden-gems-beta/src/client/GaleWind.luau` | `projects/hidden-gems/Client/GaleWind.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/client/GuidanceHud.luau` | `projects/hidden-gems/Client/GuidanceHud.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | 439ef1ae3 (B) |
| `projects/hidden-gems-beta/src/client/HudButtons.luau` | `projects/hidden-gems/Client/HudButtons.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/client/HudClient.luau` | `projects/hidden-gems/Client/HudClient.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/client/MineLifeClient.luau` | `projects/hidden-gems/Client/MineLifeClient.luau` | Introduced in origin range by `cd93ddcee` (BETA changed, map not synced) | cd93ddcee (B), b8d450944 (B), 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/client/PlayerMoves.luau` | `projects/hidden-gems/Client/PlayerMoves.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/client/UndergroundLight.luau` | `projects/hidden-gems/Client/UndergroundLight.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/client/WalletHud.luau` | `projects/hidden-gems/Client/WalletHud.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/AreaLight.luau` | `projects/hidden-gems/Server/AreaLight.luau` | Introduced in origin range by `439ef1ae3` (BETA changed, map not synced) | 439ef1ae3 (B) |
| `projects/hidden-gems-beta/src/server/Clutter.luau` | `projects/hidden-gems/Server/Clutter.luau` | Introduced in origin range by `439ef1ae3` (BETA changed, map not synced) | 439ef1ae3 (B) |
| `projects/hidden-gems-beta/src/server/CreatureShells.luau` | `projects/hidden-gems/Server/CreatureShells.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/server/CreatureSkin.luau` | `projects/hidden-gems/Server/CreatureSkin.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/server/CuttingHouse.luau` | `projects/hidden-gems/Server/CuttingHouse.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/DeepGates.luau` | `projects/hidden-gems/Server/DeepGates.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/FallRig.luau` | `projects/hidden-gems/Server/FallRig.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/server/Guidance.luau` | `projects/hidden-gems/Server/Guidance.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | fdab0c453 (BM), 439ef1ae3 (B), 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/HoleGrid.luau` | `projects/hidden-gems/Server/HoleGrid.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/server/NpcTalk.luau` | `projects/hidden-gems/Server/NpcTalk.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | fdab0c453 (BM), 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/PhysicalMining.luau` | `projects/hidden-gems/Server/PhysicalMining.luau` | Introduced in origin range by `cd93ddcee` (BETA changed, map not synced) | cd93ddcee (B), b8d450944 (B), 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/RusticLook.luau` | `projects/hidden-gems/Server/RusticLook.luau` | Introduced in origin range by `439ef1ae3` (BETA changed, map not synced) | 439ef1ae3 (B) |
| `projects/hidden-gems-beta/src/server/Save.luau` | `projects/hidden-gems/Server/Save.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/SeamFloor.luau` | `projects/hidden-gems/Server/SeamFloor.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/server/SeamRush.luau` | `projects/hidden-gems/Server/SeamRush.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/Shop.luau` | `projects/hidden-gems/Server/Shop.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/TownFolk.luau` | `projects/hidden-gems/Server/TownFolk.luau` | Introduced in origin range by `439ef1ae3` (BETA changed, map not synced) | fdab0c453 (BM), 439ef1ae3 (B), 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/server/VillageCavern.luau` | `projects/hidden-gems/Server/VillageCavern.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | 439ef1ae3 (B) |
| `projects/hidden-gems-beta/src/server/Wallet.luau` | `projects/hidden-gems/Server/Wallet.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/shared/CaveLight.luau` | `projects/hidden-gems/Shared/CaveLight.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/shared/Chibi.luau` | `projects/hidden-gems/Client/Chibi.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/shared/Config.luau` | `projects/hidden-gems/Shared/Config.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/shared/GemkinData.luau` | `projects/hidden-gems/Shared/GemkinData.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/shared/GemkinPools.luau` | `projects/hidden-gems/Shared/GemkinPools.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/shared/HudLayout.luau` | `projects/hidden-gems/Shared/HudLayout.luau` | Already differed before `1c84d455c` (pre-existing; no commit in 3cf6e494d range introduced it) | none in range |
| `projects/hidden-gems-beta/src/shared/PickaxeLadder.luau` | `projects/hidden-gems/Shared/PickaxeLadder.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/shared/PickaxeSwing.luau` | `projects/hidden-gems/Shared/PickaxeSwing.luau` | Introduced in origin range by `cd93ddcee` (BETA changed, map not synced) | cd93ddcee (B), b8d450944 (B) |
| `projects/hidden-gems-beta/src/shared/PickaxeTiers.luau` | `projects/hidden-gems/Shared/PickaxeTiers.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |
| `projects/hidden-gems-beta/src/shared/WalletLogic.luau` | `projects/hidden-gems/Shared/WalletLogic.luau` | Introduced in origin range by `8f0f137a2` (BETA changed, map not synced) | 8f0f137a2 (B) |

Commits that introduced the 17 new mismatches:

- `439ef1ae3` - `server/AreaLight.luau`
- `439ef1ae3` - `server/Clutter.luau`
- `439ef1ae3` - `server/RusticLook.luau`
- `439ef1ae3` - `server/TownFolk.luau`
- `8f0f137a2` - `client/HudClient.luau`
- `8f0f137a2` - `server/CuttingHouse.luau`
- `8f0f137a2` - `server/DeepGates.luau`
- `8f0f137a2` - `server/NpcTalk.luau`
- `8f0f137a2` - `server/Save.luau`
- `8f0f137a2` - `server/SeamRush.luau`
- `8f0f137a2` - `server/Wallet.luau`
- `8f0f137a2` - `shared/PickaxeLadder.luau`
- `8f0f137a2` - `shared/PickaxeTiers.luau`
- `8f0f137a2` - `shared/WalletLogic.luau`
- `cd93ddcee` - `client/MineLifeClient.luau`
- `cd93ddcee` - `server/PhysicalMining.luau`
- `cd93ddcee` - `shared/PickaxeSwing.luau`

### Changed constants with before and after values

| File | Constant or field | Before (1c84d455c) | After (3cf6e494d) | Commit |
| --- | --- | --- | --- | --- |
| `shared/PickaxeSwing.luau` | `PickaxeSwing.RENDER_PRIORITY` | `Enum.RenderPriority.Character.Value + 10` | `Enum.RenderPriority.Character.Value + 16` | `cd93ddcee` |
| `shared/PickaxeSwing.luau` | `PickaxeSwing.R6_WRITER` | `"shoulder C0 in BindToRenderStep after Animator"` | `"two-hand harvest after carry"` | `cd93ddcee` |
| `shared/PickaxeLadder.luau` | row price currency key | `glimmer` (0, 20, 45, 100, 220, 500, 1200, 3000) | `exp` (0, 20, 45, 100, 220, 500, 1200, 3000) | `8f0f137a2` |
| `shared/PickaxeLadder.luau` | row Shard prices | 0, 250, 650, 1600, 3800, 9000, 21000, 48000 | unchanged 0, 250, 650, 1600, 3800, 9000, 21000, 48000 | `8f0f137a2` |
| `shared/PickaxeTiers.luau` | tier record currency field | `glimmer = row.glimmer` | `exp = row.exp` | `8f0f137a2` |
| `shared/Config.luau` | `qualityShardRate` | `{4,8,30,70,200}` | `{4, 10, 22, 50, 110}` | `8f0f137a2` |
| `shared/Config.luau` | `corePay` | `{0, 20, 60, 140, 400}` | `{8, 20, 45, 90, 220}` | `8f0f137a2` |
| `shared/Config.luau` | `oreHealth` | `{120, 340, 700, 1400, 2600}` | `{160, 440, 900, 1800, 3400}` | `8f0f137a2` |
| `shared/Config.luau` | `oreHealthMarks` | `{0.75, 0.50, 0.25, 0}` | `{0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.0}` | `8f0f137a2` |
| `shared/Config.luau` | `oreHealthShares` | `{0.20, 0.20, 0.20, 0.40}` | `{0.05, 0.07, 0.09, 0.11, 0.13, 0.14, 0.13, 0.11, 0.09, 0.08}` | `8f0f137a2` |
| `shared/Config.luau` | `nodeExp` | (new) | `{4, 8, 15, 28, 50}` | `8f0f137a2` |
| `shared/Config.luau` | `oreExpShares` | (new) | `{0.04, 0.06, 0.09, 0.12, 0.15, 0.16, 0.15, 0.11, 0.08, 0.04}` | `8f0f137a2` |
| `shared/Config.luau` | `oreSpawn` | (new) | `{ x = 4000, z = 812 }` | `8f0f137a2` |
| `shared/Config.luau` | `oreBands` | (new) | max 120/280/500/800/huge; healthMult 0.75/1.20/2.00/3.00/4.00; hitsMult 1.0/1.5/2.0/2.5/3.0 | `8f0f137a2` |
| `shared/Config.luau` | `levelCurve` | (new) | `{ base = 30, linear = 20, quad = 5, maxLevel = 50 }` | `8f0f137a2` |
| `shared/Config.luau` | `gatePass` | (new) | `{ level = 5 }` | `8f0f137a2` |
| `shared/Config.luau` | seam cut currency | `glimmerPerSeamCut = 3` | `expPerSeamCut = 3` | `8f0f137a2` |
| `shared/Config.luau` | node currency | `nodeGlimmer = { 1, 2, 3, 5, 8 }` | removed; `nodeExp = {4, 8, 15, 28, 50}` | `8f0f137a2` |
| `shared/Config.luau` | `jobPay` keys | starter shards 40 glimmer 0; seams 70/0; deepRun 120/2 | starter shards 40 exp 0; seams 70/0; deepRun 120/2 | `8f0f137a2` |
| `shared/Config.luau` | `Gemkin.progressFactor` | `0.05887` | `0.018` | `8f0f137a2` |
| `shared/Config.luau` | picker outfit item currency | `glimmer=firstPickOffer.glimmer` | `exp=firstPickOffer.exp` | `8f0f137a2` |
| `shared/Config.luau` | `PICKS_SOLD` item currency | `glimmer = price.glimmer` | `exp = price.exp` | `8f0f137a2` |
| `shared/WalletLogic.luau` | `WalletLogic.KINDS` / `NAMES` / starter table | `shards, glimmer, lumen` / Glimmer | `shards, exp, lumen` / EXP | `8f0f137a2` |
| `server/PhysicalMining.luau` | swing OnServerEvent args | `(player, dir)` | `(player, dir, request, expected, repeating)` | `cd93ddcee` |
| `server/PhysicalMining.luau` | `PhysicalMining.strike` signature | `strike(player, dir)` | `strike(player, dir, expected)` | `cd93ddcee` |
| `server/PhysicalMining.luau` | hit fx payload | `fx:FireClient(player, face, "ore", hitColour, false)` | `fx:FireClient(player, face, "ore", hitColour, oreNode:GetAttribute("Spent") == true, oreNode, lostHP)` | `8f0f137a2` |
| `server/PhysicalMining.luau` | seam cut currency | `shards, glimmer`; `Wallet.add(..., "glimmer", ...)` | `shards, exp`; `Wallet.add(..., "exp", ...)` | `8f0f137a2` |
| `server/Save.luau` | wallet shape and player attributes | `wallet = { shards, glimmer, lumen }`; `W_Glimmer` | `wallet = { shards, exp, lumen }`; `exp`; `W_EXP`, `W_Level`, `W_ExpNow`, `W_ExpNeed`; old Glimmer migrates to EXP | `8f0f137a2` |
| `server/Save.luau` | old Glimmer migration | none | wallet.glimmer and p.glimmer migrate once into exp | `8f0f137a2` |
| `shared/Levels.luau` | level curve defaults | (new file) | base 30, linear 20, quad 5, maxLevel 50; Level 5 needs 240 lifetime EXP | `8f0f137a2` |
| `shared/HarvestPose.luau` | trail constants | (new file) | `HG_HarvestArc` Lifetime 0.145, MinLength 0.025, LightEmission 0.8, LightInfluence 0 | `cd93ddcee` |

### What this breaks outside lane (do not fix in pass 98)

- `PhysicalMining.luau` BETA/map copies differ after `cd93ddcee` and `8f0f137a2`; old pass 87 / pass 95 / pass 96 / pass 97 parity checks compare them byte-for-byte and fail on `PhysicalMining.luau`.
- `PickaxeSwing.RENDER_PRIORITY` moved from Character +10 to +16 in `cd93ddcee`; the pass 75 base movement pin expects +10 and fails. The pass 87 impact traits and old pass 1/10/22/24/25/27/29/32/33/34 pins also fail on changed `PhysicalMining`, `PickaxeLadder`, `PickaxeTiers`, `Config`, `Save`, `Shop`, `Wallet` and `Guidance` text.
- `PickaxeLadder` and `PickaxeTiers` replaced `glimmer` with `exp` in `8f0f137a2`; old price/glimmer tests fail. The map copies of `PickaxeLadder`, `PickaxeTiers`, `Config`, `WalletLogic` were not synced.
- Owner and Boofy action: decide whether to sync the map copies and refresh old test pins; pass 98 leaves all origin files and tests outside the lane untouched and reports only.


## Part B - tier swap sound and hit beat in lane

Pass 98 fixes only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` and their map copies. Carry tracks the held tier key, writes `HG_PickCarryTier` and `HG_PickSwingReset` once on a same-tool tier change, and clears old carry swing lean/lift/drop. Juice tracks `state.tierKey`, applies a live tier change once (`applyTierNow`), clears old arcs and resets `lastArcWall`/`nextSlash`/`swingSlashDone`, bumps `tierEpoch`, watches the tool `Tier` attribute, syncs on the swap frame in `swingSlash` and `onImpact`, ignores an old-tier server hit colour when an exact tier is in hand, and locks hit/layer/tail/break sound callbacks to the captured tier key and epoch with a tier pitch. Full checks, fail-first rounds and close-out are added below.


## Close-out (2026-12-19 16:50 CST (Saturday))

Fix commit `ccf43efdb`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Lane changes
- `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` plus byte-identical map copies: carry tier-change reset and key report; Juice live tier tracking, tier watcher, swap-frame sync, old-tier sound/arc cancellation, equipped-tier glow/tier pitch lock, tier epoch guards on delayed layer, tail and break sound.
- Refresh carry hash pins in pass 85 to 91 to `9173b53b32f6cf67`.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.069s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.038s OK`.
- Pass 95/96/97 set: `Ran 60 tests in 0.160s FAILED (failures=20)`; all 20 are pass95 parity failures on outside-lane PhysicalMining, not lane behavior.
- Focused pickaxe: `Ran 2281 tests in 2.322s FAILED (failures=196, errors=55, skipped=227)`; same 196/55 baseline as pass 97, 0 new failures.
- Movement set: `Ran 65 tests in 0.255s FAILED (failures=1, skipped=11)` from origin PickaxeSwing RENDER_PRIORITY +16 vs pass75 base +10 pin (outside lane).
- Count mirror 10049 after merging fresh origin main (origin 10029 + pass 98 20); proof ledger and queue checks clean. 20 `pickaxe feel pass 98` TEST ONLY ledger rows.

### Proof (`captures/pickaxe-feel-pass98/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Part A report is the Part A section above. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 98 (owed on TahaLaptop and the owner's phone)
1. Swap up while held: first swing on the swap frame uses new tier glow, hit beat, break sound and arc; no old arc carries over.
2. Swap down while held: first swing uses lower tier arc and sound; no high-tier arc or delayed sound remains.
3. Start swing exactly on the swap frame: new tier owns arc, hit beat and break sound.
4. Two quick swings across a swap: each gets its own arc and sound in the tier held for that swing.
5. Output shows `[Carry] feel pass 98 ready:` and `[Juice] feel pass 98 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

### Owner and Boofy action from Part A
Decide whether to sync the 37 map copies and refresh old pins broken by origin 3cf6e494d; pass 98 only reports them.
