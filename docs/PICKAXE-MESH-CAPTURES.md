# Pickaxe mesh tier copies and real Play captures

Date: 2026-12-18 (Central time evening). Place: BETA `102583151469622` in Studio on TahaLaptop (TEST ONLY).

Scope: follow `docs/PICKAXE-SHAPE.md` section 5.5, make the four missing tier copies of `ReplicatedStorage.ToolMeshes.starter` in Edit, then prove every tier in fresh Studio Play with Output lines and real Play frames. No save, no publish. BETA saved stays **v828**, published stays **v681**. Main BETA map mine, seams, mine lighting, mine mouth and seam colours were not touched or probed. `SAVE-LOCK.md`, Boofy's read-only files, movement source and protected `Pickaxe.luau` were not edited.

## 1. Edit copies (verified)

`ReplicatedStorage.ToolMeshes` has 5 MeshParts: `starter`, `steel`, `titanium`, `obsidian`, `void`. Each of the four copies was made with `starter:Clone()` and verified in Edit:

| Child | Class | MeshId | Size | Anchored | CanCollide / CanTouch / CanQuery | Massless | Transparency | SurfaceAppearance | Scripts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| starter | MeshPart | `rbxassetid://135832411190704` | 0.857 x 0.074 x 0.578 | true | false / false / false | true | 0 | 1 (all 4 maps) | 0 |
| steel | MeshPart | `rbxassetid://135832411190704` | 0.857 x 0.074 x 0.578 | true | false / false / false | true | 0 | 1 (all 4 maps) | 0 |
| titanium | MeshPart | `rbxassetid://135832411190704` | 0.857 x 0.074 x 0.578 | true | false / false / false | true | 0 | 1 (all 4 maps) | 0 |
| obsidian | MeshPart | `rbxassetid://135832411190704` | 0.857 x 0.074 x 0.578 | true | false / false / false | true | 0 | 1 (all 4 maps) | 0 |
| void | MeshPart | `rbxassetid://135832411190704` | 0.857 x 0.074 x 0.578 | true | false / false / false | true | 0 | 1 (all 4 maps) | 0 |

SurfaceAppearance on every child: ColorMap `rbxassetid://122650003477605`, NormalMap `rbxassetid://125514062236771`, MetalnessMap `rbxassetid://129788089528206`, RoughnessMap `rbxassetid://75110511426285`, Color `1, 1, 1`, AlphaMode `Overlay`. Each child has 1 child (the SurfaceAppearance) and 0 scripts. Copies keep the starter CFrame, no resize and no rotation.

Edit source was synced before Play to the then-newest main snapshot: `CardArt` 96354, `GirlCardsClient` 94645, `GirlCompanions` 24050 (`cardsOn = true`), `TalkBox` 23683, `DeepWell` 37490, `NpcTalk` 33802, `People` 42861; `Pickaxe`, `Tools`, `TownFolk`, `DeepGates`, `VillageCavern`, `Guidance`, `PickaxeCarry`, `PickaxeJuiceClient`, `PickaxeJuice` already matched.

## 2. Fresh Play Output and tool facts

Fresh Play booted on the old stale session's replacement (the 934 s sweep-28 session was stopped first). Play holds `ReplicatedStorage.ToolMeshes` = 5 (`starter, steel, titanium, obsidian, void`). Player `Mundane_Lion`, starting tier Wood Pickaxe.

Output line for every tier (captured in `captures/studio-play-pickaxe-mesh/captures-evidence.json`, from the Console Output tool):

| Tier | Pickaxe | Output line | HandleKind | MeshTemplate | Material | Color | SA | ColorMap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Wood | `[Pick] Wood Pickaxe: mesh template ReplicatedStorage.ToolMeshes.starter` | mesh | starter | Plastic | 0.737, 0.604, 0.439 | yes | yes |
| 2 | Stone | `[Pick] Stone Pickaxe: mesh template ReplicatedStorage.ToolMeshes.starter` | mesh | starter | Plastic | 0.580, 0.596, 0.588 | yes | yes |
| 3 | Copper | `[Pick] Copper Pickaxe: mesh template ReplicatedStorage.ToolMeshes.steel` | mesh | steel | Plastic | 0.690, 0.455, 0.306 | yes | yes |
| 4 | Iron | `[Pick] Iron Pickaxe: mesh template ReplicatedStorage.ToolMeshes.steel` | mesh | steel | Plastic | 0.557, 0.580, 0.596 | yes | yes |
| 5 | Gold | `[Pick] Gold Pickaxe: mesh template ReplicatedStorage.ToolMeshes.titanium` | mesh | titanium | Plastic | 0.690, 0.580, 0.361 | yes | yes |
| 6 | Crystal | `[Pick] Crystal Pickaxe: mesh template ReplicatedStorage.ToolMeshes.titanium` | mesh | titanium | Plastic | 0.518, 0.612, 0.643 | yes | yes |
| 7 | Obsidian | `[Pick] Obsidian Pickaxe: mesh template ReplicatedStorage.ToolMeshes.obsidian` | mesh | obsidian | Slate | 0.212, 0.227, 0.251 | no | no |
| 8 | Uranium | `[Pick] Uranium Pickaxe: mesh template ReplicatedStorage.ToolMeshes.void` | mesh | void | Slate | 0.518, 0.580, 0.494 | no | no |

For every tier the hand tool was a `Tool` with `HandleKind = mesh`, `MeshTemplate` equal to the tier template above, `Handle` a MeshPart of size `3.300 x 0.285 x 2.225` studs with MeshId `rbxassetid://135832411190704`, and trims `HG_Look_Wrap`, `HG_Look_Collar`, `HG_Look_Pommel` present. No tier printed a fallback line or used a block/plate handle. Real swings were started with `tool:Activate()` from Client and logged `[Swing]` lines.

## 3. Captures (real Studio Play)

Folder: `captures/studio-play-pickaxe-mesh/`

- Tier frames: `wood-rest-1.jpg`, `wood-swing-1.jpg`, `stone-rest-1.jpg`, `stone-swing-1.jpg`, `copper-rest-1.jpg`, `copper-swing-1.jpg`, `iron-rest-1.jpg`, `iron-swing-1.jpg`, `gold-rest-1.jpg`, `gold-swing-1.jpg`, `crystal-rest-1.jpg`, `crystal-swing-1.jpg`, `obsidian-rest-1.jpg`, `obsidian-swing-1.jpg`, `uranium-rest-1.jpg`, `uranium-swing-1.jpg`.
- Card default on: `card-default-1.jpg` (Mica Vale floating card visible at default cards-on).
- Talk box open: `talkbox-open-1.jpg` (`TARN ASH` box visible with 2 short lines, gold rule, CLOSE and `…` button, `TalkOpen=true`; closed afterwards).
- Evidence: `captures-evidence.json` (Output lines, probes, camera positions, talk check) and `console-output.log` (Console Output tail).

## 4. Per-tier look verdict (viewed by eye)

| Tier | Looks like | Verdict | Weird / note |
| --- | --- | --- | --- |
| Wood | Proper textured curved wood-tan pickaxe: curved head, honey/tan shaft, darker textured wrap and curved pommel. Rest across body and swing raised. | PASS | HUD badge reads `PICK I` (right). |
| Stone | Proper textured curved pickaxe with pale grey-blue stone tint on the curved head, tan shaft, textured grey wrap and curved pommel. | PASS | HUD badge reads `PICK II` (right). |
| Copper | Proper textured curved pickaxe with copper-orange tinted head, orange-brown textured wrap, curved pommel. | PASS | HUD badge reads `PICK III` (right). |
| Iron | Proper textured curved pickaxe with steel blue-grey curved head, gold-brown shaft, grey textured wrap and curved pommel. | PASS | HUD badge reads `PICK IV` (right). |
| Gold | Proper textured curved pickaxe with gold-yellow curved head, orange-gold shaft, gold textured wrap and curved pommel. | PASS | HUD badge reads `PICK V` (right). |
| Crystal | Proper textured curved pickaxe with pale icy cyan tint on head, cyan wrap and pommel, tan shaft. | PASS | **HUD badge reads `PICK V` instead of `PICK VI`** (HUD fault below). |
| Obsidian | Proper curved dark slate pickaxe. Flat Slate material with no SurfaceAppearance, so it reads matte blue-grey under night light and flat next to the six textured tiers. | PASS with note | Flat Slate is by design (`flat = true` in `PickaxeTiers`). **HUD badge reads `PICK V` instead of `PICK VII`**. |
| Uranium | Proper textured curved pickaxe with pale green tint on head, mint-green textured wrap, pale green shaft and pommel. | PASS | **HUD badge reads `PICK V` instead of `PICK VIII`**. |

No tier showed a missing texture (grey default plate), wrong orientation (curved head up, grip on Handle, held in right hand), wrong size, floating pickaxe, or bad grip in real Play. All 8 use the same curved silhouette on purpose (tier copies of `starter`), with tint (and flat Slate on Obsidian/Uranium) as the tier difference. In rest frames the night town lighting makes the character body a black silhouette, but the pickaxe stays readable; swing frames show the raised arm and slash arc.

### HUD fault flagged (not edited)

The top-right pick badge shows `PICK V` for tiers 6, 7 and 8 (Crystal, Obsidian, Uranium) while the tool in hand and Output are right. Cause: `projects/hidden-gems-beta/src/client/VillageSnipeHud.luau` line 25 `local ROMAN = { "I", "II", "III", "IV", "V" }` and line 544 `pickChip.Text = "PICK " .. (ROMAN[math.clamp(pick, 1, 5)] or "I") .. "\nPARTY"` (clamps the tier to 5). This file is one of Boofy's 13 read-only HUD files, so it was not edited; it is noted on `BOARD-BOOFY.md` for Boofy/Master. This is a pre-existing HUD label fault, not part of the pickaxe mesh fix.

### Play and capture notes

- The first capture loop dropped from Play to Edit once (after the Stone swing, no Output error); a fresh Play was started to finish all captures. Final Play is still running with Wood Pickaxe in hand (`BETA_Pick=1`); it was not stopped. No save and no publish were made.
- Play stayed in the town plaza, never at the mine. The mine and seams were not probed, walked, lit or edited.
- Card frame `card-default-1.jpg` shows the default-on floating card `Mica Vale` next to the character with the Wood Pickaxe.
- Talk box frame `talkbox-open-1.jpg` was opened through the real `HG_Talk` RemoteEvent (`FireClient` from Server) with Tarn Ash's lines, because scripted `ProximityPrompt:InputHoldBegin()` did not fire the prompt in Edit-driven Play. The box shown is the real `HG_TalkBox` (`visible=true`, `TalkOpen=true`, `TARN ASH`, lines `Mind the seams on the way down.` and `The well keeps its own counsel.`, `TalkRect 1054,933,340,110`), then closed with empty lines (`visible=false`, `TalkOpen=false`).
- The four talk prompts live under `Workspace.HG_Town_G0.HG_Cast` (Bram Oakes, Sela Rook, Mira Vell, Tarn Ash); `workspace.HG_TalkPrompts = 4`.

## 5. Master check in fresh Play

1. Equip each tier (or raise the tier) and look at Output for `[Pick] <name>: mesh template ReplicatedStorage.ToolMeshes.<tier>`: Wood/Stone `starter`, Copper/Iron `steel`, Gold/Crystal `titanium`, Obsidian `obsidian`, Uranium `void`. No fallback line.
2. In hand, each pick is a curved pickaxe at about 3.3 studs with the tier tint: wood honey, stone grey, copper orange, iron blue-grey, gold yellow, crystal pale cyan, obsidian dark slate, uranium pale green. Obsidian and Uranium look flat (no texture map) by design.
3. Watch the top-right `PICK` badge on Crystal/Obsidian/Uranium: it still says `PICK V` (HUD fault above) until Boofy fixes `VillageSnipeHud.luau`.
4. Talk to a townsperson (talk box short lines, CLOSE, `…`) and check the Mica Vale card is on by default with the look from card pass 29 and NPC pass 28 fixes.

## 6. Checks run

- Count mirror: updated 7638 -> 8074 in `README.md` and first `Python tests` line in `projects/hidden-gems/progress.json` `checks`; after merging newer `origin/main` (world pass 22, card pass 36, NPC pass 36, pickaxe feel 63, map pass 39) updated again 8074 -> 8170, then 8190 after a second origin merge (NPC pass 37); `py -3 -m unittest scripts.test.test_count_mirror` 2 OK at 8190.
- Board, queue, push, map-audit, count-mirror and ledger tests: `py -3 -m unittest scripts.test.test_count_mirror scripts.test.test_claim_heading scripts.test.test_every_push_posts scripts.test.test_map_audit_loop scripts.test.test_queue_check scripts.test.test_proof_ledger` 37 OK (skipped 12).
- `py -3 scripts/queue_check.py`: `QUEUE OK`.
- `py -3 scripts/proof_ledger.py --check`: clean, `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4695 rows` (after origin merge).
- `origin/main` moved twice during this job (134 then 30 commits ahead); merged keeping both sides in `BOARD-BUFFY.md`, `BOARD-BOOFY.md`, `docs/BUCK-HANDOFF.md`, `docs/WHERE-WE-ARE.md`, `plans/QUEUE-REPO.md`, `README.md` and `projects/hidden-gems/progress.json`; no older rows, headings or ledger entries were removed.
