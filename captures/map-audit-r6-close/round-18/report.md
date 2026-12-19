# BETA map audit round 18 of 20 (place 102583151469622)

## Saved version
- BETA place `102583151469622` saved once through `save_place` with notes `"Round 18 map audit"` as **v867**: `{"message":"Saved to Roblox.","notesSaved":true,"location":"TeamCreate","status":"Saved","version":867}` (from saved v863; Team Create may add intermediate versions). No further edit after that save. Published stays **v681**; nothing published. Hollow Lanterns (`107283362385679`), Lost Meridian (`86033568702773`) and `SAVE-LOCK.md` were not touched.
- Edit readback after save (`_hg_tmp/r18/logs/edit_v867.log`): lights **493** (enabled 492), shadows **2**, Lua sources **208**; old TravelDoorsClient gone, maintained `BetaClient.TravelDoorsClient` present, legacy TravelDoors gone, DebugProbe gone, HG_TextureTest_Backup gone; GirlCards 17554 chars, OreArt 3284 chars, AreaLight 9785 chars; Bank/Tavern fills unchanged.

## 1) First-entry fill lights (fresh Play on saved v863)
- Walked normally from spawn to Bank along the path (no PivotTo, no zone refresh): reached `(4358.0,16.0,933.6)`. First-entry shot **mean 138.0, dark 2.2%, bright 0.0%**. `BankBackFill` on, B=0.45 R=24 at `(4358.4,20.0,946.0)`.
- Walked Bank -> Tavern normally: reached `(3392.3,16.0,836.8)`. First-entry shot **mean 150.6, dark 3.9%, bright 0.0%**. `TavernPorchFill` on, B=1.10 R=30 at `(3387.0,18.5,839.0)`.
- Both fill lights show on first entry; no fill fix needed. Shots: `_hg_tmp/r18/shots/bank_first_entry_v863.jpg`, `tavern_first_entry_v863.jpg`.
- After-edit v867 fixed-camera checks (settled): Bank **142.4 / 0.5% / 0.0%** (r17 ref 141.9/0.5/0.0), Tavern **155.5 / 2.2% / 0.1%** (r17 ref 155.7/2.2/0.1). Look preserved.

## 2) Real Play counts / FPS (991x452, noon, HUD/character hidden, clean boot)
| area (radius 140) | parts before | lights before | FPS before | parts after | lights after | FPS after |
|---|---:|---:|---:|---:|---:|---:|
| town (4100,16,760) | 4290 | 148 | 26.1 | 4194 | 116 | 29.5 |
| Tavern (3391.6,16.2,837.3) | 643 | 17 | 26.9 | 643 | 17 | 38.0 |
| deep cavern (6680,-78,3305) | 239 | 28 | 26.9 | 239 | 22 | 31.2 |

- Place-wide: parts **33710 -> 33584**, lights **998 -> 885**, scriptInstances **242 -> 239** (StarterPlayer 46->45, ServerScriptService 9->8). Play lights after: 885 total, 882 enabled, 3 disabled, 2 shadows, 127 on invisible parents (was 203).
- Frames/worst: town 119/85.6 ms (was 105/125.8); Tavern 152/65.7 ms (was 108/95.5); deep 125/105.8 ms (was 108/286.6).
- Single 4-second sample per area; FPS varies session to session, so read these as measured numbers, not a guaranteed gain. Full log `perf.txt`.

## 3) Safe wins applied (v867, no visible lighting or shadow-policy change)
1. **GirlCards duplicate find set removed:** `BetaServer.GirlCards.buildFinds` now destroys old `Crest <id>` / `Find <id>` / `Find ground <id>` before rebuilding. Play before: 129 duplicate top-level names (43 Crest + 43 Find + 43 Find ground), 86 crest lights, 43 duplicate Find labels. After: topDupNames **0**, crestParts **43**, findParts **43**, findGrounds **43**; 43 duplicate lights + 129 duplicate parts + labels gone, identical single set remains.
2. **OreArt low-tier dead lights skipped:** all 72 OreArt ore nodes are low (q1=12, q2=60; `fragments[q]==0`), so its Trigger PointLights were always disabled. Source now creates the light only when not low. Play after: oreModels 72, low 72, triggers 72, **triggerDisabledLights 0** (72 fewer disabled lights).
3. **AreaLight dead sky fill removed:** `Street sky fill` SpotLight at `(3900,120,902)` B=0.12 R=40 on invisible part had no visible surface in range; creation line removed. HG_AreaLight 24 -> 23.
4. **Three dead R9 fills in rock removed (Edit):** `R9_WaterfallFill_8`, `R9_WaterfallFill_1`, `R9_SunlitFill_11` had zero visible surfaces within range 40 (nearest 41.9+ studs). Edit lights 496 -> 493 (enabled 495 -> 492); HG_Caves 38 -> 36, HG_Town_G0 234 -> 233.
5. **Unused/legacy instances removed:** old duplicate `StarterPlayerScripts.TravelDoorsClient` (maintained `BetaClient.TravelDoorsClient` stays), disabled legacy `ServerScriptService.TravelDoors`, unused `BetaServer.DebugProbe` (0 refs), unused `ServerStorage.HG_TextureTest_Backup` (5 instances, 0 refs). Edit Lua sources 211 -> 208.
- Shadow policy: **2 shadows in Edit and Play before and after**. No visible light, material, color or geometry changed.
- Per-frame scan: no per-frame debug prints found; existing Heartbeat/RenderStepped loops are gated or visible animation and were left alone. No further safe light cut found (RusticLook 170 lantern lights, BETA_Nodes 55, VillageCavern 47, DeepTrail 155 are visible and kept).

## 4) Notes / open items
- Fixed-camera Studio Play shots need ~9 s settle after a PivotTo teleport for zone lighting; normal walking first entry did not need it and is fine. After-save steady spot check read 887 lights (two late runtime lights appeared after the 885 FPS pass).
- Intermittent MCP disconnects; one clean boot was used for all after numbers (bootlog ends guidebook ready > party > party ready).
- FPS still around 30 in town/deep; a bigger gain needs a look/shadow policy change, which was not made.
- Shots local only: `_hg_tmp/r18/shots/` (`bank_first_entry_v863.jpg`, `tavern_first_entry_v863.jpg`, `bank_check_v867.jpg`, `tavern_check_v867.jpg`).
- Not published; round 19 not started.
