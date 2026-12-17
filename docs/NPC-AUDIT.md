> **v794 fresh start (2026-12-17):** this file records the superseded pre-restore pass 1 (`b12bcfc7`). The current pass 1 audit on the restored v794 baseline is `docs/NPC-AUDIT-PASS1.md` (fix commit `28ffe30f`). Everything below is historical only and is not the current v794 state. Pass 2 on the same v794 baseline is complete on the repo side (TEST ONLY, 0 Studio Play frames): `docs/NPC-AUDIT-PASS2.md`.

# NPC audit and pass 1 fixes (2026-12-17, BUCK)

Pass 1 of about 20. Pass 1 code commit `b12bcfc7`; close-out commit on top. Scope: every NPC in BETA's play path plus legacy map NPC code, as far as
repo inspection can reach. **TEST ONLY: 0 Studio Play frames.** Studio Play is owned by the
other chat ("Review Local File With Repo") and `SAVE-LOCK.md` (read only, never edited) names
PARTNER Buffy for Lost Meridian map audit round 6. No Studio was opened or driven, no save, no
publish, no lighting pass. Research is in `docs/NPC-RESEARCH.md`.

## Inventory (every NPC found)

### BETA play path (`projects/hidden-gems-beta/src`, mirrored to `projects/hidden-gems`)

| # | Model / person | Role | Builder | Talk lines | Prompt before pass 1 | State after pass 1 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Marlow (`Person_shopkeeper`) | shop | `TownFolk` -> `People.build` | shopkeeper | name + raw model name in box | R6, generic prompt, reveals Marlow, 14.9 studs from nearest folk |
| 2 | Ida (`Person_queue_one`) | queue | same | queue | name | R6, de-bunched from Nell (was 4.0 studs) |
| 3 | Nell (`Person_queue_two`) | queue | same | queue | name | R6, de-bunched from Ida |
| 4 | Sedge (`Person_well_keeper`) | well | same | well_keeper | name | R6, generic prompt |
| 5 | Bram (`Person_smith`) | forge | same | smith | name | R6, generic prompt, moved off the old lane cluster |
| 6 | Toby (`Person_walker_one`) | walker | same | walker | name | R6, loop 4100-4140 x 770-800, C0 walk |
| 7 | Rowe (`Person_walker_two`) | walker | same | walker | name | R6, loop 4000-4060 x 782-806, C0 walk |
| 8 | Pip (`Person_sweeper`) | sweep | same | sweeper | name | R6, moved off portal cluster |
| 9 | Ottilie (`Person_sitter`) | sit | same | sitter | name | R6, stands (no welded stool), faced plaza/portal |
| 10 | Mica Vale (`Girl_miner`) | Deep Well card girl | `DeepWell.buildGirl` -> `People.build` | hidden card only | **invisible prompt** | R6 classic Miner/Rustic, no gem weld, **no prompt** |
| 11 | Pippa Posy (`Girl_fighter`) | Deep Well card girl | same | hidden card only | **invisible prompt** | R6 classic Tunic/Black, no gem weld, **no prompt** |

Other NPC-facing systems checked:

| Location | Finding | Pass 1 action |
| --- | --- | --- |
| `Guidance.luau` quest givers (Marlow, Sedge, Bram prompt labels) | Prompt `ObjectText` revealed the name (Marlow/Sedge/Bram) before talking. | All three labels changed to `"Villager"` in BETA and map copy. Quest accept flow unchanged. |
| `TownDresser.luau` | Old R15 pass 57 welded accent sash, held props (`buildProp`), paint and facing loop on the same TownFolk models. Added welded fake parts on top of People. | Rewritten as a clean no-op boot hook; starts once after the folder check, prints count, adds no part/weld/loop/Transform. |
| `CastRigs.luau` | Pass 68 worker props builder looks for R15 `RightHand`/`LeftHand`; stock R6 has `Left Arm`/`Right Arm`, so it makes **0 rigs / 0 parts** on the R6 People models. Still contains dead R15 names. | Not edited in pass 1; dormant no-op. Pass 2: retire or make it an explicit R6-safe no-op. |
| `WorldMotionClient.luau` | Client motion cast collected R6 People models and wrote joint `Transform` (including shoulder), fighting the R6 C0 idle. | `collectCast` skips `PersonId` / `HG_TalkDressed` People models; cast bases read `C0` and tick writes only `joint.C0`; no `.Transform` writes. |
| `DeepWell.luau` girls | Old `buildGirl` welded a chest gem (`UpperTorso` R15 reference) and built a fake body. | Girls now use `People.build` stock R6 with classic catalog IDs; gem/UpperTorso weld removed; `Girl_`/`DeepWellGirls` skipped by NpcTalk. |
| `TalkBox.luau` | Manual close (X / outside / More) hid the box locally but did not tell the server, so the next E press hit the "second press closes" branch instead of reopening. | `hide()` sends `FireServer("closed")` on the existing `HG_Talk` remote (guarded with `pcall` and `type(remote.FireServer) == "function"` for old test shims). |
| `People.luau` | Built R15 rig and used R15 animation IDs / `LoadAnimation`; welded hair/hat/apron/props/stool; added `NameBoard` and `BubbleBoard` and showed humanoid name/health; frozen/incorrect idle. | Full rewrite: stock R6 `CreateHumanoidModelFromDescription(..., Enum.HumanoidRigType.R6)`, classic Shirt/Pants IDs, no weld/board/bubble/name display, R6 `C0` idle/walk/turn/head yaw, `People.sit` stands on the spot, `walkLoop` one-waypoint guard kept. |
| `NpcTalk.luau` | Prompt showed a name, not generic; opening lines sent `model.Name` (`Person_shopkeeper` -> "PERSON SHOPKEEPER" in box) instead of the person name; hidden `Girl_` models got prompts; manual close and server click memory disagreed. | Generic `PROMPT = "Villager"`; `nameFor()` uses `PersonName`/DisplayName fallback; open sends real name; skips `Girl_` and `DeepWellGirls`; `remote.OnServerEvent` clears `last[player]` on `"closed"`. |

### Legacy map-only NPC code (not BETA play path)

| File | Finding | Pass 1 action |
| --- | --- | --- |
| `projects/hidden-gems/src/server/RegionNPCs.luau` | Old v58 regional NPCs for the abyss archetypes: six anchored part-built body parts, `WeldConstraint` arms/helmet/prop, neon gear/point lights, `BillboardGui` speech bubble. Not stock R6, welded fake parts, name/speech bubble over head. Not loaded by BETA's `VillageCavern` boot. | Not edited; recorded for pass 2 if the old map is still in scope. |

### Shop and quest hook status

- **Quest hook:** Guidance's three quest givers (prompts on Marlow/Sedge/Bram models) still
  open the Guidance quest offer; only the prompt object text changed from the name to
  `"Villager"`. Quest accept logic untouched; `test_map_pass*` Guidance tests pass.
- **Shop hook:** Marlow's `role = "shop"` only gives his short shopkeeper lines. Buying gear
  is the existing SHOP HUD / FieldBag path (`Shop.luau` remotes), not a Marlow dialog menu.
  Pass 1 does not change that hook; pass 2 can decide whether talking to Marlow should open
  the shop or keep the HUD-only path.
- **Deep Well girls:** card-only models hidden by `GirlCards`; no talk prompt; their card
  pull flow is the existing Deep Well UI. No invisible prompts remain.

## Placement audit

Before pass 1, seven of eleven models sat in one 39 x 16 stud box at the plaza/Kiln portal
(Marlow, Ida, Nell, Pip, Ottilie, Mica, Pippa). Ida and Nell stood 4.0 studs apart on the
same x line; Marlow-Ida and Pip-Ottilie were 11.2 studs apart; Nell-Pip 11.7; Nell-GirlMica
11.4. Bram at (4180, 800) stood on the old lane cluster.

After pass 1:

| Person | Before (x, z) | After (x, z) | Face target | Notes |
| --- | --- | --- | --- | --- |
| Marlow | 4232, 791 | 4232, 791 | 4200, 791 (plaza path) | stays by his stall/landmark side, faces path |
| Ida | 4222, 796 | 4200, 790 | 4232, 795 (Cutting House side) | moved 18.0 studs from Nell |
| Nell | 4222, 800 | 4200, 808 | 4232, 798 | moved 18.0 studs from Ida |
| Sedge | 4188, 776 | 4188, 776 | 4195, 782 (well) | kept |
| Bram | 4180, 800 | 4170, 785 | 4148, 764 (forge) | moved off lane, faces forge |
| Toby (walk) | loop 4100,800 start | loop 4100,800 start | waypoints 4100..4140 x 770..800 | kept loop, clear of standers |
| Rowe (walk) | loop 4000,806 start | loop 4000,806 start | waypoints 4000..4060 x 782..806 | kept loop, clear of standers |
| Pip | 4212, 806 | 4176, 812 | 4140, 800 | moved 24.3 studs from Nell |
| Ottilie | 4210, 795 | 4218, 786 | 4240, 800 (Deep Well) | faces portal, 14.9 studs from Marlow |
| Mica Vale (hidden) | portal + (-9, 7) = 4231, 807 | same | spot + (0, 0, 10) | 16.0 from Marlow; no prompt |
| Pippa Posy (hidden) | portal + (9, 7) = 4249, 807 | same | spot + (0, 0, 10) | 23.3 from Marlow; no prompt |

Distances after pass 1 (standers): closest pair Marlow-Ottilie 14.9; Ida-Nell 18.0;
Ida-Ottilie 18.4; Ida-Sedge 18.4; Sedge-Bram 20.1; Nell-Pip 24.3; Bram-Pip 27.7;
Nell-Ottilie 28.4. All fixed standers are at least 10 studs apart (test asserts >= 10).
Remaining portal cluster: Marlow plus the two hidden card girls only (3 models, no prompt on
the girls). `findSpot`/`clearAt` still checks a 2.4 x 4.2 x 2.4 footprint with CanCollide+
visible part exclusion, and `floorAt` raycasts with `RespectCanCollide = true`.

## Fault list and pass 1 fixes

1. **Ugly / not R6:** `People.luau` built R15 and stuck welded hair, hat, apron, prop, stool
   and gem parts on the rig, plus R15 animation IDs and `LoadAnimation`. Fixed: stock R6
   HumanoidDescription build, flat classic Shirt/Pants catalog IDs (13 verified public IDs),
   no welded parts, no animations, R6 face SurfaceGui, stock scale.
2. **Name over head:** `NameBoard`/`BubbleBoard` and humanoid name/health display, plus name
   in talk prompt and Guidance prompt. Fixed: no boards, `DisplayDistanceType.None`,
   `NameDisplayDistance = 0`, `HealthDisplayDistance = 0`; NpcTalk prompt generic
   "Villager"; Guidance labels generic; name revealed only in TalkBox.
3. **Bunched up:** 7 models in a 39 x 16 portal box, Ida/Nell 4 studs apart. Fixed with new
   FOLK coordinates/faces above; static spacing test >= 10 studs.
4. **Frozen / broken idle:** R15 animations and TownDresser paint/facing loop, plus client
   WorldMotionClient writing joint `Transform` on People models. Fixed: R6 joint `C0` idle
   (2 degree shoulder breath, head yaw up to +/-60 degrees toward player within 12 studs,
   body turn within 7 studs), R6 walk gait through hips/shoulders `C0`, walkers still use
   Humanoid MoveTo; WorldMotionClient skips People R6 and writes only `C0`.
5. **Talk box not reopening:** manual close left server click memory set, so next E press
   just closed. Fixed: TalkBox `hide()` sends `FireServer("closed")`; NpcTalk server clears
   `last[player]`. Second press within 12 s still closes with empty list; auto-close at 12 s
   still works.
6. **Wrong name in talk box:** old open sent `model.Name` (`Person_shopkeeper`), so the box
   title showed `PERSON_SHOPKEEPER`. Fixed: NpcTalk `nameFor()` reads `PersonName`, falls
   back to Humanoid DisplayName, then cleaned model name; `FireClient` sends that name.
7. **Hidden girl prompts:** card-only `Girl_`/`DeepWellGirls` models got invisible prompts.
   Fixed: `isPerson` skips `Girl_` prefix and `DeepWellGirls` ancestor; DeepWell girls still
   built as stock R6 with classic clothing, no chest gem/UpperTorso.
8. **TownDresser welded parts:** R15 welded sash/props/paint loops removed; module remains a
   no-op boot hook to keep start order.
9. **Legacy map RegionNPCs:** welded part-built abyss NPCs with speech bubbles remain in the
   old map file only (out of BETA play path); queued for pass 2.
10. **Shop dialog hook:** Marlow's shop role is lines only; gear purchase is the existing
    read-only SHOP/FieldBag HUD path. Recorded as open question for pass 2, no read-only UI
    touched.

## Files changed (BETA + mirrored map copies)

| BETA file | Map mirror | Change |
| --- | --- | --- |
| `src/server/People.luau` | `Server/People.luau` | R6 stock builder, classic clothing, no weld/boards, C0 idle/walk/turn, `sit` stands, one-waypoint walker guard kept |
| `src/server/TownFolk.luau` | `Server/TownFolk.luau` | 9 rows with classic shirt/pants IDs, new coords/faces, R6 prints, old pinned loop/clearance strings kept |
| `src/server/NpcTalk.luau` | `Server/NpcTalk.luau` | generic prompt, real name reveal, skip hidden girls, `"closed"` clears click memory |
| `src/server/TownDresser.luau` | `Server/TownDresser.luau` | clean no-op boot hook |
| `src/server/DeepWell.luau` | `Server/DeepWell.luau` | girls via People R6 classic IDs, remove gem/UpperTorso weld |
| `src/client/TalkBox.luau` | `Client/TalkBox.luau` | `hide()` notifies server on manual close, guard for old shims |
| `src/client/WorldMotionClient.luau` | `Client/WorldMotionClient.luau` | skip People R6, C0-only cast swing, no Transform writes |
| `src/server/Guidance.luau` | `Server/Guidance.luau` (patched map branch) | three quest giver prompt labels -> `"Villager"` |

No Boofy read-only files touched (`HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`,
`Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `GuidanceHud`,
`WalletHud`, `Boot`). No protected R6 body/movement files touched. `SAVE-LOCK.md` read only,
not edited. No new `.luau` files added.

## Tests

- New `scripts/test/test_npc_pass1.py` - **15 tests OK**:
  - 12 source tests: stock R6 builder, no welded parts/head labels, C0-only joints,
    verified classic catalog IDs for all 9 folk + 2 girls, de-bunched placement >= 10 studs
    with exact new spots, generic prompt/real name/close memory, hidden girls skipped,
    TalkBox close notify, TownDresser/DeepWell no welds, WorldMotionClient skip/no Transform,
    Guidance generic labels, BETA/map copy parity.
  - 3 headless Luau tests using fake Roblox services: People build/stand/idle/walk
    (`RigType R6`, `PART_CREATIONS == 0`, Transform unchanged, C0 changed, walker MoveTo);
    NpcTalk prompt/name/closed reopen/second-press close + hidden girl skip; TalkBox open
    and manual close sends `"closed"`.
- Updated 3 intentionally stale historical pins for the TownDresser cleanup:
  `test_map_pass10_round10`, `test_map_pass13_round1`, `test_map_pass17_round14`.
- Focused regression runs: `test_talk_box` 10 OK, `test_one_play_driver` 10 OK,
  `test_locomotion_owner` 6 OK, `test_light_mood` 28 OK, `test_r6_only_rig`,
  `test_r6_audit_round18`, `test_hl_lm_parity`, `test_ui_contract`,
  `test_light_pass2_round14`, `test_map_pass9_round20` and the touched map-pass tests
  (`pass4_round5-8`, `pass5_round20`, `pass10_round2-20`, `pass11_round6/7`,
  `pass12_repo_round12/14`, `pass13_round1/12/13`, `pass14_round16/18`,
  `pass15_round11`, `pass16_round4/5/16/17`, `pass17_round7/8/14/16`,
  `pass18_round6/9`, `pass19_round3/15`, `pass8_round8/9`, `pass9_round3`) all OK.
- No full suite rerun in pass 1; no Studio Play. Everything stays `TEST ONLY`.

## Studio Play checklist owed (clear Studio free first)

Studio was busy with the other chat and `SAVE-LOCK.md` names PARTNER (Buffy) for Lost
Meridian round 6, so this pass ran no Play. When Studio is free:

1. Do not edit `SAVE-LOCK.md`; confirm the other chat is done and no lock is held for BETA.
   Play only; **no save, no publish, no lighting changes**. Put proof frames in
   `captures/npc-pass1/` (PNG/JPG), never in chat.
2. Open the BETA place (`projects/hidden-gems-beta/default.project.json` current synced
   source), start Play (F5), watch Output at boot.
3. Check boot prints: `[Folk] 9 people built on stock R6, 9 Humanoids, ...`; each folk line
   ends with `rig R6`; `[NpcTalk] 9 people have a Talk prompt, 9 prompts made, 3 lines at
   most`; `[Cast] 0 rigs built, 0 tool parts`; `[Motion] NPC work loops: 0 (...)`;
   `[Folk] 9 people keep the classic R6 look from People; no welded parts added`; no errors
   or warnings from People/TownFolk/NpcTalk/TalkBox/WorldMotionClient/CastRigs/DeepWell.
4. Capture `captures/npc-pass1/01-spawn-plaza.png`: wide spawn shot. Verify 9 R6 people,
   no name/health text over heads, no NameBoard/BubbleBoard, no welded hats/hair/aprons/
   stools/props/gems, no R15 limbs, flat classic shirts/pants visible.
5. Capture `captures/npc-pass1/02-folk-spacing.png`: walk the plaza/portal and forge/well
   area. Verify all 7 standers have clear walking room (min >= 10 studs), no overlaps with
   props/lane/doorways, and each faces the path or landmark; walkers loop clear of standers.
6. Capture `captures/npc-pass1/03-talk-open.png` and `04-talk-reopen.png`: approach each of
   the 9 townspersons in turn. Prompt reads `Talk` / `Villager` (never a name); press E/tap;
   box opens with the reveal name only after opening; lines are short, right role lines;
   close with X/outside/More; press E again and lines reopen fresh; press E quickly twice to
   confirm the second press closes with empty lines; wait 12 s and reopen next press.
7. Capture `captures/npc-pass1/05-idle-turn.png` (short video/gif if possible): stand near
   each stander and walk past. Verify subtle shoulder sway (not frozen), head/body turn
   toward player when close, return to home facing when alone; walkers swing hips/shoulders
   and move their loop without sliding/frozen pose. Confirm no right-shoulder `Transform`
   errors/drift (Output clean).
8. Capture `captures/npc-pass1/06-tall-girls-hidden.png`: look at the Deep Well portal area.
   Verify Mica Vale / Pippa Posy models are hidden as cards (existing behavior), get **no**
   Talk prompt when standing near their spots, and if unhidden by debug show stock R6 with
   classic clothing and no chest gem.
9. Capture `captures/npc-pass1/07-quest-prompt.png`: near Marlow/Sedge/Bram Guidance quest
   prompt shows generic `Villager` (not their names); accept quest still works.
10. Capture `captures/npc-pass1/08-shop-hud.png`: HUD SHOP/FieldBag still opens and buys;
    Marlow talk gives his two lines only (expected pass 1 behavior; note if Master wants a
    shop dialog hook in pass 2).
11. Check Output/Client log for zero People/TownFolk/NpcTalk/TalkBox/WorldMotionClient
    errors after 2 minutes of walking/talking; write result + frame paths in
    `captures/npc-pass1/README.md` and update `docs/PROOF-LEDGER.md` rows from `TEST ONLY`
    to `PLAY FRAME <path>` only when the real frames exist.
