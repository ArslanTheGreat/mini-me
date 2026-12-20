# Unused Modules - Pickaxe Feel Pass 116 (TEST ONLY)

Date: 2026-12-19. Scope: report only. **TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No deletion, no move, no rename, no source change.** No player source, no movement file, no mine file, no protected file, no card art and no Gemkin data changed. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched.

The Pass 114 module audit walked 553 `.luau` files and found **225 modules that nothing requires** (`unused=225` in `captures/pickaxe-feel-pass114/module-audit.log`). This pass reads the real files and sorts all 225 into four classes with a reason. Evidence comes from the files themselves: their own header comments, project mappings in `default.project.json`, `extracted/village/village-datamodel.json`, `docs/HL-LM-BETA-PARITY.md`, the dynamic skip lines of the module audit, exact string names in live code, byte sizes and sha256 hashes. File names alone were not used as proof.

## Counts per class

| Class | Count | Meaning |
| --- | ---: | --- |
| Loaded directly by Studio as a script with a known place | 125 | Entry Script or LocalScript in a known Studio tree; no project `require` reaches it |
| Used only by tests | 59 | Headless specs, test rigs and proof probes; not game runtime |
| Reached by a name string at runtime | 4 | Loaded by `FindFirstChild(name)` or `sibling(name)` dynamic require |
| Truly unreferenced | 37 | No require, no Studio start, no test use and no runtime name string |
| **Total** | **225** | All 225 `UNUSED` lines of Pass 114 |

### How the 225 add up by folder

| Folder and role | Class | Count |
| --- | --- | ---: |
| `projects/hidden-gems-beta/extracted/village/scripts` | Direct Studio script | 33 |
| `projects/hidden-gems/Client` root direct LocalScripts | Direct Studio script | 38 |
| `projects/hidden-gems/Client/Top` top helpers | Direct Studio script | 3 |
| `projects/hidden-gems-beta/src/client` direct LocalScripts | Direct Studio script | 35 |
| `projects/hidden-gems/Server` root direct scripts (Boot, GateLinks, UltimateBoot) | Direct Studio script | 3 |
| `projects/hidden-gems/Server/Top` top scripts | Direct Studio script | 10 |
| `projects/hidden-gems-beta/src/server/UltimateBoot.luau` | Direct Studio script | 1 |
| `projects/hidden-gems/src/client/Main.client.luau` + `Main.server.luau` | Direct Studio entry | 2 |
| `projects/hidden-gems/tests` specs | Used only by tests | 34 |
| `projects/hidden-gems-beta/tests` specs | Used only by tests | 3 |
| `projects/hidden-gems-beta/scripts/rig` test rigs | Used only by tests | 3 |
| `projects/hidden-gems-beta/tools/probe` probes | Used only by tests | 19 |
| Runtime name-string modules (list below) | Name string at runtime | 4 |
| Truly unreferenced modules (list below) | Truly unreferenced | 37 |
| **Total** | | **225** |

## 1. Loaded directly by Studio as a script with a known place (125)

These files are started by Studio at a known Explorer path; nothing has to `require` them. The proof is in the file header or the extracted place data model, not in the file name.

- **33 extracted village scripts** under `projects/hidden-gems-beta/extracted/village/scripts`: `extracted/village/village-datamodel.json` lists 42 scripts with class, `enabled=True` and path; these 33 are the enabled `Script` and `LocalScript` entries with `Workspace/Tools/...`, `Workspace/Cabins/...`, `StarterPlayer/StarterPlayerScripts/BetaClient/HUD`, `StarterPlayer/StarterPlayerScripts/BetaClient/Loadout`, `ServerScriptService/BetaServer/Boot` and `ServerScriptService/BetaServer/GateLinks`. Each file repeats its known place in line 1, for example `-- Workspace/Tools/Chest_Acceleration_Coil/Script  [Script]  enabled=True` and `-- StarterPlayer/StarterPlayerScripts/BetaClient/HUD  [LocalScript]  enabled=True`. The other 9 extracted scripts are referenced by these archive files and are not in the 225.
- **Map top-level scripts (13):** `projects/hidden-gems/Server/Top` 10 scripts and `projects/hidden-gems/Client/Top` 3 scripts. `docs/HL-LM-BETA-PARITY.md` maps `Server/Top` to `ServerScriptService` top-level scripts and `Client/Top` to `StarterPlayerScripts` top-level helpers. Examples: `Server/Top/OreStart.luau` calls `require(script.Parent.BetaServer.PhysicalMining).start()` on load; `Server/Top/HG_Warp.luau` builds and connects warp pads on load; `Client/Top/OreTeamInput.luau` binds `UserInputService` input on load. `Server/Top/HG_TravelDoors.luau` header says `-- ServerScriptService/BetaServer/TravelDoors  (also runs as a Script in the two map places)`.
- **Map server root scripts (3):** `Server/Boot.luau` starts Save, MiningService, Inventory, VillageCavern, ToolOwn, ToolUse, Shop, Ride, GirlCards, Guide and Party on load; `Server/GateLinks.luau` builds gate links and prints `[HG_GateLinks] gates ready`; `Server/UltimateBoot.luau` header says `ServerScriptService/BetaServer/UltimateBoot  [Script]` and starts the ultimate contract on load.
- **Beta server script (1):** `projects/hidden-gems-beta/src/server/UltimateBoot.luau` has the same `[Script]` header and runs on load. `docs/MODULE-AUDIT.md` shows the six beta top-level server files in `ServerScriptService`; this is one of them.
- **Map-src entry points (2):** `projects/hidden-gems/src/client/Main.client.luau` and `projects/hidden-gems/src/server/Main.server.luau`. `projects/hidden-gems/default.project.json` maps `src/client` into `StarterPlayerScripts.Client` and `src/server` into `ServerScriptService.Server`; `Main.server.luau:5` is `require(script.Parent:WaitForChild("Boot"))`. The map audit's `map-src` tree also records these entry names.
- **Map Client root LocalScripts (38):** all 40 root files in `projects/hidden-gems/Client` except `Chibi.luau` and `FootIK.luau`, which are pure modules (class 4). Their headers show the known place, for example `-- StarterPlayerScripts/BetaClient/BagClient`, `-- StarterPlayer/StarterPlayerScripts/BetaClient/BetaClientLink`, `-- StarterPlayer/StarterPlayerScripts/BetaClient/SprintBar (LocalScript)` and `-- StarterPlayer/StarterPlayerScripts/BetaClient/UltimateBar  [LocalScript]`. The code runs on load: `DeepWellClient.luau` calls `bindCamera()` and prints `[DeepWell] ready`; `HudButtons.luau` builds the bottom row and prints `[Buttons] ready`; `FootDust.luau` ends with `if not _G.HG_FootDust then _G.HG_FootDust = true; FootDust.start() end`; `WalletHud.luau` creates `ScreenGui` `WalletHud` and binds attribute changes; `HGFootIK.luau` is a retired no-op that prints `[HG] foot IK retired` on load. `Client/HUD.luau` and `Client/Loadout.luau` match the extracted enabled LocalScript paths.
- **Beta Client root LocalScripts (35):** all 36 unused beta client files except pure module `FootIK.luau`. Their headers show `StarterPlayerScripts/BetaClient/...` or `StarterPlayer/StarterPlayerScripts/...`; the code runs on load: `OreHealthClient.luau` connects `workspace.ChildAdded` and draws meters; `CreatureIdle.luau` sets `_G.HG_CREATURE_RECOLL`; `PhotoModeClient.luau` binds P and prints `[Photo] ready`; `HGFootIK.luau` is the same retired no-op. `HudButtons.luau`, `FootDust.luau`, `PlayerMoves.luau` and the other 32 run at load in the BetaClient place.

## 2. Used only by tests (59)

These files are test code or test proof tools. None is loaded by a live place and none is required by a game service.

- **37 headless specs:** 34 in `projects/hidden-gems/tests/*.spec.luau` and 3 in `projects/hidden-gems-beta/tests` (`grade.spec.luau`, `nodes.spec.luau`, `wallet.spec.luau`). Their headers say `Headless spec` or `Unit tests` and the files run with the Luau CLI, outside Studio; for example `tests/SaveRules.spec.luau` says `Headless spec for the save policy` and `beta/tests/grade.spec.luau` says `Run: ../../.tools/luau tests/grade.spec.luau`. `default.project.json` ignores `**/*.spec.luau` in both projects.
- **3 test rigs:** `projects/hidden-gems-beta/scripts/rig/pickaxe_tests.luau` (header: `The pickaxe swing rig ... Every test from plans/pickaxe-research.md section 3 prints one line, PASS, FAIL or SKIP`), `tool_tests.luau` and `guard.luau` (header: `Same function as scripts/rig/guard.luau. The rig is sent as raw text, so it cannot require that file.`).
- **19 proof probes:** `projects/hidden-gems-beta/tools/probe/*.luau`. Their headers say `a probe never moves a player who is really playing. If anyone is in the server it stops here` and the code prints `[Probe] REFUSED`; `docs/SAVE-SAFETY.md` lists `tools/probe/*.luau` as proof-only tools run through the bridge. Some probes are older pass probes (`p84`, `p84b`, `p85`, `p89`, `p95`, `p95drops`, `p96falls`, `p97falls`, `p98rig`, `p100rig`), and the rest are named diagnostic probes (`anchor`, `bench`, `bond`, `fall`, `identity`, `loop3`, `move`, `move2`, `place-detail`). They are test proof assets, not game modules.

## 3. Reached by a name string at runtime (4)

These four files are required through a dynamic name string, which the Pass 114 audit lists as `SKIP dynamic`; they are not dead.

- `projects/hidden-gems-beta/src/shared/GemkinData.luau` and `projects/hidden-gems/Shared/GemkinData.luau`: `HudButtons.luau` does `shared:FindFirstChild("GemkinData")` at beta line 275 and map line 256, then `pcall(require, data)`. Module audit `SKIP dynamic` lines at beta `Client/HudButtons.luau:279` and map `Client/HudButtons.luau:260` are this path.
- `projects/hidden-gems-beta/src/server/SeamRush.luau`: beta `PhysicalMining.luau:1679` calls `local SeamRush = sibling("SeamRush")`; the `sibling` helper does `script.Parent:FindFirstChild(name)` at line 170 and `pcall(require, leaf)` at line 178. Module audit lists `SKIP dynamic projects/hidden-gems-beta/src/server/PhysicalMining.luau:181 require(leaf)`. The map `Server/SeamRush.luau` is referenced directly by map `Server/VillageCavern.luau:1442` and is not in the 225.
- `projects/hidden-gems-beta/src/server/VillageCavern.luau`: beta `PhysicalMining.luau:1692` calls `local Cavern = sibling("VillageCavern")`, same dynamic helper. The map `Server/VillageCavern.luau` is required directly by map `Server/Boot.luau:73`, so only the beta copy is in the 225. When beta `VillageCavern` loads, its own `WaitForChild` requires point at beta modules; those targets are in the audit as clean or listed below.

## 4. Truly unreferenced (37)

These files have no project require, no Studio start, no test use and no runtime name string. Each is sorted below into one of the three looks the brief asks for.

### 4a. Old copy of a live file (7) - each is an old copy of a live file

| File | Evidence |
| --- | --- |
| `projects/hidden-gems/Client/Chibi.luau` | Older 13,324 byte module with header `StarterPlayerScripts/BetaClient/Chibi`; the current copies are 20,557 bytes at `Shared/Chibi.luau` (beta and map, byte-identical). Pure module `return Chibi`, no caller. |
| `projects/hidden-gems-beta/src/server/FindGround.luau` | Byte-identical to live map `projects/hidden-gems/Server/FindGround.luau` (both sha256 `4142dcac57...`, 5,013 bytes), which map `Server/VillageCavern.luau:1524` requires. Beta has no caller. |
| `projects/hidden-gems-beta/src/server/MineMap.luau` | Byte-identical to live map `Server/MineMap.luau` (both sha256 `0350380efa...`, 4,290 bytes), required by map `Server/VillageCavern.luau:1529`. |
| `projects/hidden-gems-beta/src/server/VaultDress.luau` | Byte-identical to live map `Server/VaultDress.luau` (both sha256 `91ba6b5890...`, 11,654 bytes), required by map `Server/VillageCavern.luau:1509`. |
| `projects/hidden-gems-beta/src/server/VaultFix.luau` | Byte-identical to live map `Server/VaultFix.luau` (both sha256 `7df0a7c8e9...`, 5,770 bytes), required by map `Server/VillageCavern.luau:1519`. |
| `projects/hidden-gems-beta/src/server/VaultSurfaces.luau` | Byte-identical to live map `Server/VaultSurfaces.luau` (both sha256 `4657dcce84...`, 4,486 bytes), required by map `Server/VillageCavern.luau:1514`. |
| `projects/hidden-gems-beta/src/server/Shop.luau` | Beta copy is 5,640 bytes and the live map `Server/Shop.luau` is 4,912 bytes (newer map copy); map `Server/Boot.luau:94` requires `script.Parent.Shop`. Beta has no Boot and no caller. |

### 4b. Leftover experiment or old one-off helper (12) - safest to remove later

| File | Evidence |
| --- | --- |
| `projects/hidden-gems/Shared/HGDebug.luau` | 0 bytes, empty file; no require or name string anywhere. |
| `projects/hidden-gems/Shared/HG_WriteProbe.luau` | 0 bytes, empty file; no require or name string anywhere. |
| `projects/hidden-gems/Shared/MapOre.luau` | 566 byte map-only helper that reads `Config.mapOre.oreType`; no file requires it and no code contains the name string. |
| `projects/hidden-gems/assets/original/pickaxe-swing/rbxmx-to-rbxm.luau` | One-off Lune asset converter that reads `/tmp/lunework/clip.rbxmx` and writes `/tmp/lunework/clip.rbxm`; no project requires it and it uses a temporary path. |
| `projects/hidden-gems/Server/DebugProbe.luau` | Pass 79 debug sampler into StringValues; header path `ServerScriptService/BetaServer/DebugProbe`; no caller and no name string. |
| `projects/hidden-gems-beta/src/server/DebugProbe.luau` | Byte-identical beta copy of the same debug sampler; no caller. |
| `projects/hidden-gems/Server/FindTruth.luau` | Pass 78 find-spot helper; no file requires it and no code contains the name string. |
| `projects/hidden-gems-beta/src/server/FindTruth.luau` | Byte-identical beta copy of the same helper; no caller. |
| `projects/hidden-gems/Server/FloorPatch.luau` | Pass 81 floor helper; no file requires it and no code contains the name string. |
| `projects/hidden-gems-beta/src/server/FloorPatch.luau` | Byte-identical beta copy of the same helper; no caller. |
| `projects/hidden-gems/Server/RouteScan.luau` | Pass 92 route grid scan; header says it raycasts and fills gaps; no caller and no name string. |
| `projects/hidden-gems-beta/src/server/RouteScan.luau` | Byte-identical beta copy of the same scan; no caller. |

### 4c. Something parked (18) - keep

| File | Evidence |
| --- | --- |
| `projects/hidden-gems/Client/FootIK.luau` | Pure module `return FootIK` with no top-level start; `HGFootIK.luau` header says `FootIK.luau is the only R6 IKControl path (unwired)`. No caller. |
| `projects/hidden-gems-beta/src/client/FootIK.luau` | Same pure module, beta copy; parse fault is reported in `docs/PARSE-AUDIT.md` and stays untouched. |
| `projects/hidden-gems/Server/PickaxeOwn.luau` | Header says `this module is now a thin forwarder ... The file stays because other passes and logs name it; nothing else should add ownership code here.` |
| `projects/hidden-gems-beta/src/server/PickaxeOwn.luau` | Byte-identical beta copy of the same kept forwarder. |
| `projects/hidden-gems/Shared/Chibi.luau` | Current 20,557 byte chibi builder, identical to the beta copy, pure module `return Chibi`; no caller yet. |
| `projects/hidden-gems-beta/src/shared/Chibi.luau` | Byte-identical beta copy of the same current builder. |
| `projects/hidden-gems/Shared/PickaxeIK.luau` | Header says `R6-only compatibility stub`; `docs/PICKAXE-FEEL.md` says `PickaxeIK.luau is a disabled R6 stub that returns nil`; no caller. |
| `projects/hidden-gems-beta/src/shared/PickaxeIK.luau` | Byte-identical beta copy of the same compatibility stub. |
| `projects/hidden-gems/Shared/PickaxeMotorChain.luau` | Header says `Kept as a disabled module so old server/client loads of this name do nothing`; `PickaxeMotorChain.ENABLED = false`; no caller. |
| `projects/hidden-gems-beta/src/shared/PickaxeMotorChain.luau` | Byte-identical beta copy of the same disabled module. |
| `projects/hidden-gems/Shared/RigPart.luau` | R6 rig lookup helper with `RigPart.JOINTS`; no caller and no name string; kept with the R6 compatibility helpers. |
| `projects/hidden-gems-beta/src/shared/RigPart.luau` | Byte-identical beta copy of the same helper. |
| `projects/hidden-gems/Shared/WalkClip.luau` | Header line 4 says `PASS 187: PARKED. Do not tune this file and do not require it.` |
| `projects/hidden-gems-beta/src/shared/WalkClip.luau` | Byte-identical beta copy with the same explicit PARKED header. |
| `projects/hidden-gems/Shared/Zones.luau` | Pure zone table with no Roblox globals; header says it is built for a headless Luau run; `docs/LIGHTING-WRITERS.md` calls it the zone map; no caller yet. |
| `projects/hidden-gems-beta/src/shared/Zones.luau` | Byte-identical beta copy of the same parked zone model. |
| `projects/hidden-gems/Shared/MovementClips.luau` | Protected movement file: Pass 250 8-way clip table from Master's source; no caller; kept with the movement files. |
| `projects/hidden-gems-beta/src/shared/MovementClips.luau` | Byte-identical beta copy of the same protected movement table. |

## Safest to remove later (12)

Only the 12 leftover experiments in 4b are in the safest group. They are empty files, a temporary-path converter, or one-off pass helpers with no caller, no live copy and no runtime name string.

| Safest to remove later | Why safe |
| --- | --- |
| `Shared/HGDebug.luau`, `Shared/HG_WriteProbe.luau` | Empty (0 bytes), no caller. |
| `Shared/MapOre.luau` | Small unused map helper, no caller or name string. |
| `assets/original/pickaxe-swing/rbxmx-to-rbxm.luau` | One-off `/tmp/lunework/clip.rbxmx` converter, no project use. |
| `Server/DebugProbe.luau`, `beta/src/server/DebugProbe.luau` | Debug sampler, no caller. |
| `Server/FindTruth.luau`, `beta/src/server/FindTruth.luau` | Old find helper, no caller. |
| `Server/FloorPatch.luau`, `beta/src/server/FloorPatch.luau` | Old floor helper, no caller. |
| `Server/RouteScan.luau`, `beta/src/server/RouteScan.luau` | Old route scan, no caller. |

No file is removed in this pass. Ask in `docs/OWNER-DECISIONS.md` row 29 `UNUSED-SET` before any later removal.

## Must stay (206) and old copies to keep for now (7)

| Group | Count | Why it stays |
| --- | ---: | --- |
| Loaded directly by Studio as a script with a known place | 125 | Studio starts these scripts; removing a source copy could change a live place. |
| Used only by tests | 59 | Specs, rigs and proof probes still serve tests and proof runs. |
| Reached by a name string at runtime | 4 | Live code loads them through `FindChild`/`sibling` names; deleting breaks dynamic requires. |
| Something parked | 18 | Explicitly kept stubs, compatibility modules, protected movement files or current builders with no caller yet. |
| **Must stay** | **206** | Do not delete in a cleanup pass. |
| Old copies to keep for now | 7 | Old duplicates; not in the safest 12, keep until a later check confirms no place uses them. |

## Checker warning line

`scripts/luau_audits.py` now prints this warning on every run, before the final OK or FAIL line:

`UNUSED WARNING: 225 modules nothing requires; see docs/UNUSED-MODULES.md (warning only, not a failure)`

The warning reads the count from the module audit summary. It does not change the exit code: the combined command still exits 0 only when the parse and module audits have no faults. Proof capture: `captures/pickaxe-feel-pass116/logs/luau-audits.log`.

## Scope and guards

- Report only: no deletion, no move, no rename, no source change. Only `scripts/luau_audits.py` gains the warning line; no player source, movement file, mine file, protected file, card art or Gemkin data changed.
- Movement files `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` untouched. Mine files untouched. Boofy's 13 read-only HUD files match `docs/HUD-READONLY-HASHES.json`. `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish.
- Proof capture folder: `captures/pickaxe-feel-pass116/`. 20 fail-first rounds in `captures/pickaxe-feel-pass116/logs/fail-first.txt` then 20 OK in `captures/pickaxe-feel-pass116/logs/tests.txt`. 20 `pickaxe feel pass 116` TEST ONLY ledger rows. Count mirror after this pass is `11358` tests.

## Close-out

- `docs/UNUSED-MODULES.md`: all 225 `UNUSED` files sorted; 125 direct Studio, 59 tests only, 4 runtime name string, 37 truly unreferenced; unreferenced split 7 old copies, 12 leftover experiments, 18 parked. Safest to remove later: 12; must stay: 206; old copies keep for now: 7.
- `scripts/luau_audits.py`: one `UNUSED WARNING` line with count, warning only, exit code unchanged.
- `docs/OWNER-DECISIONS.md`: row 29 `UNUSED-SET` asks about the 12 safest files; total decisions now 29, 16 plain fault fixes, 5 needs your call, 8 taste choices; block work now 14, can wait 12.
- 20 fail-first then 20 OK; 20 TEST ONLY ledger rows; proof ledger clean; `QUEUE OK`; count mirror `11358`.
- Merged fresh origin before start at `a54cb8bf2` (no new origin commits then); fresh origin main `cc533e6b7` (NPC audit pass 69, +20 tests) merged keeping both sides before close-out; final count mirror 11358 (11338 + 20 pass 116 tests).
