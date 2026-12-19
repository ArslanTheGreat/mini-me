# BETA map audit round 17 of 20 (place 102583151469622)

## Saved version
- BETA place `102583151469622` final saved through `save_place` with notes `"Round 17 map audit"` as **v863** (ACK: `{"message":"Saved to Roblox.","notesSaved":true,"location":"TeamCreate","status":"Saved","version":863}`). Round 17 saves: v848 first pass, v849 no-op retry, v850 tuned lights + retired cleanup, v852 final light margins, v863 pick badge ROMAN/clamp fix. Final content is v863, verified in Edit after save: Bank B=0.45 R=24, Tavern B=1.10 R=30, HG_Retired removed, VillageSnipeHud len 21243 with roman8/clamp8/headerFix true, VillageReveal len 9866.
- Published stays **v681**; nothing published. Hollow Lanterns (`107283362385679`) and Lost Meridian (`86033568702773`) were not edited or saved. `SAVE-LOCK.md` was not edited.

## 1) Real Play perf counts (default viewport 991x452, noon)
| area (radius 140) | parts before v828 | lights before | FPS before | parts after v852/v863 | lights after | FPS after |
|---|---:|---:|---:|---:|---:|---:|
| town (4100,16,760) | 4288 | 148 | 18.1 | 4291 | 148 | 22.7 |
| Tavern (3391.6,16.2,837.3) | 639 | 16 | 25.5 | 641 | 17 | 25.2 |
| deep cavern (6680,-78,3305) | 236 | 28 | 21.8 | 239 | 28 | 21.4 |

- Place-wide before v828: parts **33713**, lights **1002**, script instances **242** (StarterPlayer 46, ServerScriptService 9, ReplicatedStorage 0).
- Place-wide after v852: parts **33714**, lights **1004**, script instances **242** (StarterPlayer 46, ServerScriptService 9, ReplicatedStorage 0). Play light objects: 1004 total, 929 enabled, 75 disabled, 2 shadow casters, 203 on invisible (Transparency 1) fill parts.
- Full before/after logs: `perf.txt`. FPS differences are run noise; no speedup is claimed.

## 2) Bank back wall + Tavern porch light tune
- Added invisible fill parts/lights in `Workspace.HG_Town_G0.HG_Town_G6_Interiors` (saved in v852, still in v863):
  - `BankBackFill` at `(4358.4,20.0,946.0)`: PointLight `Fill`, B **0.45**, R **24**, RGB 255,224,190, Shadows=false.
  - `TavernPorchFill` at `(3387.0,18.5,839.0)`: PointLight `Fill`, B **1.10**, R **30**, RGB 255,214,160, Shadows=false.
- Measured shots (1487x678, no HUD/character):
  - Bank back wall view: before mean **77.7**, dark **26.3%**, bright 0.0% -> after mean **141.9**, dark **0.5%**, bright **0.0%**.
  - Tavern porch view: before mean **78.9**, dark **19.3%**, bright 0.0% -> after mean **155.7**, dark **2.2%**, bright **0.1%**.
- Look: warm brick/floor and woodwork stay textured with gradients; not flat and not dark; brightness sits near the main Bank/Tavern room views (r15 165.9 / 181.1 Bank, 141.0 / 150.0 Tavern). Logs: `lights.txt`. Local shots: `_hg_tmp/r17/finalproof/bank_a_after_v852.jpg`, `tavern_b_after_v852.jpg`.
- **Warm-up note:** the first fresh-boot v852 shots read baseline (Bank 78.1, Tavern 79.8); a no-change re-shot later in the same saved session read 141.9 / 155.7 after zone transitions. The new fill lights need a warm-up in Studio Play; owner should confirm first-entry look in normal Play.

## 3) Round 16 open faults
- **Mica core re-show PASS:** in saved v852 Play, announcing mica showed the card chip; real mouse click opened cinema (`cinema=true core=false attr=true`); a Tier 1 toast during the cinema kept core hidden; real click to dismiss closed cinema and the core card showed `title="Tier 1 core"`, still true 0.6 s later. Live `VillageReveal` was replaced with repo main's fixed version (314 lines, top-level `HG_RevealCardOpen` listener). See `faults.txt`.
- **Collection open by real click PASS:** real BAG click opened FieldBag; a real mouse wheel over the horizontal `Contents` scroller (CanvasX 0 -> 300) brought the Cards row into the clip; real mouse click at (535,310) opened Collection (`coll=true edge=CARDS fb=false labels=308`); real Close click closed it (`coll=false edge=nil`). No script call opened it. See `faults.txt`.

## 4) BUCK Play faults - `VillageSnipeHud`
- **NEXT header (fixed in v852, re-proved in v863):** BUCK's reported "stays TIMBER WORKINGS 0/11 in dark until a seam breaks" did not reproduce as stated: on arrival at dark seam y -73 the header read `"NEXT: DARK BASALT 0/10"` before any break (BUCK's own `f17-dark-tier-arrival.jpg` also shows it). Real small bug fixed: the fallback block read `Tier` / `tier`, but all 53 live `BETA_Nodes` seams carry only `SeamTier` (no `Tier`/`tier`). `VillageSnipeHud` now uses `seamTierOf` (`SeamTier or Tier or tier`, village -> timber) with a TITLES map, and initial text `"NEXT: ..."`. Proved in saved v852 Play: `Seam_timber_1` -> `"NEXT: TIMBER WORKINGS 0/11"`, `Seam_dark_1` -> `"NEXT: DARK BASALT 0/10"`, `Seam_vault_1` -> `"NEXT: THE VAULT 0/12"`. Re-checked on v863: dark seam y -73 -> `"NEXT: DARK BASALT 0/10"`.
- **Pick badge high tiers (fixed in v863):** `ROMAN` had only 5 entries and the badge used `math.clamp(pick, 1, 5)`, so tiers 6, 7 and 8 (Crystal, Obsidian, Uranium) all showed `PICK V`. Changed to `ROMAN = { "I", "II", "III", "IV", "V", "VI", "VII", "VIII" }` and `math.clamp(pick, 1, 8)`. Play before (v852): tiers 5/6/7/8 all `PICK V`. Play after (v863): tier 5 `PICK V`, tier 6 `PICK VI`, tier 7 `PICK VII`, tier 8 `PICK VIII` (badge rect 935,8 44x44). Local shots: `_hg_tmp/r17/finalproof/pick_before_v852.jpg`, `pick_after_v863.jpg`. Repo `VillageSnipeHud.luau` patched with both header and pick badge fixes.

## 5) Quick look-safe perf win
- Removed `ServerStorage.HG_Retired`: **33 unused retired scripts** (3 disabled LocalScripts + 30 ModuleScripts; 0 references in other scripts). Edit Lua source containers **244 -> 211 (-33)**. Play `scriptInstances` metric stays **242**; no look change and no FPS gain claimed (see `perf.txt`).
- No other safe look-preserving light cut found: only 2 shadow casters are intentional, 203 lights are on invisible fill parts that light scenes, and 75 Play lights are already disabled.

## Open items
- New fill lights need a warm-up/zone refresh in Studio Play before they show; confirm first-entry Bank/Tavern look in owner Play (if unreliable on first entry, raise brightness or move the fill onto existing room lights next round).
- Intermittent Studio boot timeout `ServerScriptService.BetaServer.Boot:74` on some fresh Play starts (test-machine artifact); final v852 counts came from a clean full boot.
- Performance remains below 30 FPS (town 22.7, Tavern 25.2, deep 21.4); no safe look-preserving cut beyond retired scripts was made.
- BUCK's newer card/NPC/pickaxe files pushed into BETA Studio Edit during this round were not edited by this lane; the later BETA saves may include that Edit state.
- Not published; round 18 not started.
