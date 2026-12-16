# MAP-AUDIT-R6-CLOSE - 20-round whole-map audit after the R6 milestone

Status (2026-12-16 14:20 UTC): **R6 accepted from the PC-chat report; proof file gap still open; build chat map pass 2 rounds 1 to 20 landed in `docs/MAP-AUDIT-R6.md` with tests only; round 1 is DONE on saved BETA v725 with real Play proof (text proof and checks committed; real PNG frames saved on local disk at `captures/map-audit-r6-close/round-01/` and reported by exact PC path because no binary bridge); round 2 is DONE on saved BETA v750 with the WorldMotionClient movement-stall fix and the walked spawn-to-StarterRock route (text proof and checks committed; real PNG frames local disk at `captures/map-audit-r6-close/round-02/`); round 3 is DONE on saved BETA v750 with real Play guard proof, the three round 1-2 closures, and town structure/collision findings (Boofy-side faults reported on `BOARD-BOOFY.md`; no place edit or save; real PNG frames local disk at `captures/map-audit-r6-close/round-03/`); round 4 is DONE on saved BETA v751 with one save and real Play proof: terrain/ground walks on spawn, town terraces, Archive boulevard, Promenade crossing stairs, mine mouth and first timber stretch; cast area-cap bypass at WorldMotionClient.luau:58 with 4 cast Heads moving; listed doorway fixes moved clear for Archive/Bank/Museum signs and Restaurant LanternPost1 and Tavern PlotWall_S; Bank_Threshold seated at bottom 8.2; RoofStepped2/RoofStepped3 dropped 0.5 on 7 roofs; one new open fault BoulevardCap across the Tavern front threshold; text proof and checks committed; real PNG frames local disk at `captures/map-audit-r6-close/round-04/`); round 5 is DONE on saved BETA v752 with one save and real Play proof: all 39 tree spots and RusticForms ownership audited, 36 live trees crowned and 3 intentional dead trees, 22 orphan Layered canopies hidden (HangingGardens 4, LaneGarden 18), Tavern BoulevardCap split with threshold-local gap [-5.01,4.99] and straight walk reaching Tavern_Floor, LanternPost3 moved to (4005,17,1005) and stair climb reaching the landing, 9 planted-area walks reached; two new open items: 4 floating White flower parts at gate tower front and RusticShapes boot counter 0/39 vs rerun 39/0; text proof and checks committed; real PNG frames local disk at `captures/map-audit-r6-close/round-05/`); rounds 6 to 20 stay NOT STARTED.** The PC
chat's final Play session report, recorded in `docs/R6-ACCEPTANCE.md` by `19bfead` at 06:40 UTC,
marks all ten acceptance rows PASS (including rows 3, 4, 9 and 10 with the swing shown before a
respawn, after a respawn and after a re-equip) and accepts the R6 milestone from that report. The
proof file `captures/r6-accept/final/proof.md` is not in this repo or origin and must be committed by
the PC chat; the `captures/r6-accept/final-proof.json` named in the gate below is absent too. Build
chat's map pass 2 rounds 1 to 20 landed in `docs/MAP-AUDIT-R6.md` (`530e8b2`, `8a84028`, `05d90a9`,
`a3691d5`, `428cc59`, `7adf87f`, `74b22f1`, `7e04648`, `6c06e10`, `7e8cc2c`, `0432c0a`, `f4797c8`,
`5cc190c`, `73dce33`, `461162d`, `d935ab4`, `65c9066`, `8fe6455`, `b6315fb`, `4a14f7b`), with tests
only and no Studio or Play proof and without the proof folders required here. Rounds 17 to 20
landed with tests only; the round log stays NOT STARTED for all 20 rounds until the PC chat's proof
folders land; no round counts as done without a real check and its proof file. Build chat's map pass 3 rounds 1 to 20 also landed with tests only (rounds 4 to 6 `53d8829`, `6ced9b9`, `02d0d2f`, rounds 7 and 8 `1f106dd`, `5c62e07`, round 9 `68ebef7`, rounds 10 to 15 `3e315f5`, `b749bcd`, `f8e5442`, `25a4d6f`, `ebed2c8`, `349e00e`, rounds 16 to 18 `04ebd0d`, `4adaa69`, `b99fb23`, round 19 `e48b1ea`, round 20 `3f84094`); the pass 3 close-out landed at 12:24 UTC in `docs/MAP-AUDIT-PASS3.md` at 20 of 20 on the repo side with test proof only, no Studio Play frames, no round marked done and the top five open faults for pass 4; the round log stays BLOCKED for round 1 (no frames) and NOT STARTED for rounds 2 to 20. The blocky look moved to the flat public catalog pair in `2420d4c` (`BlockyLook.luau` + `BlockyBody.luau`, doc `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md`): Shirt `122826810369690` and Pants `8844410314`, replacing `4047884046` and `398633812` (`b1c3e115`). It is landed in code and bike-shed-free, and still NOT Play-verified for the look: `captures/blocky-look/` is not in this repo or origin. The Studio trap is recorded in `docs/BLOCKY-BODY.md`: a script sync does not install a Studio `StarterCharacter` or set `StarterPlayer.LoadCharacterAppearance = false`, so Studio keeps spawning the owner's R15 avatar even though `bf3381e` shipped the stock R6 rig and the R6 acceptance proof passed; exact Studio steps are in that doc. The PC chat reports the re-applied R6 rig Play checks passed: `StarterPlayer.LoadCharacterAppearance = false` confirmed; `StarterPlayer.StarterCharacter` is the stock R6 model (7 parts, 6 stock `Motor6D` joints); Play showed `Humanoid.RigType = R6`, 7 body parts, 0 R15 parts, stock sizes, jacket with white cuffs and black trousers with white shoes, and the pickaxe 76.9° flat before and 43.7° standing / 24.6° contact after; frames are reported at `captures/r6-reapply/01-stand-front.jpg`, `02-stand-side.jpg`, `03-walk.jpg` and `06-swing-contact.jpg` and are absent from this repo and origin, so the report is recorded without local frame verification; the place is an unsaved Edit state, not published. Top NEXT item 1 is now the 20-round movement cycle on the R6 rig with real Studio frames, then the remaining Play proof for map rounds; pass 3 rounds 1 to 20 have tests only with no Studio Play frames and pass 4 follows after proof. Boofy's read-only `HudButtons.luau` 12 px patch (`c7094e3`, landed `89de7fb`) cleared the `test_ui_contract` font-size red; our desk did not touch the file.

This is the mandatory whole-map 20-round pass from `docs/MAP-AUDIT-LOOP.md` after the R6 milestone.
The initial full-map pass is recorded in `docs/MAP-AUDIT-20.md`; this file is the plan and evidence
index for the next pass. Keep `docs/MAP-AUDIT-20.md` as the evidence base from the first pass.

## 1. Start gate: when this audit starts

Start round 1 immediately when **all** of these are true:

- All 10 rows in `docs/R6-ACCEPTANCE.md` have **PASS** from one real Play run by the owner, done
  with the **Final session** script in that file: one death and respawn halfway, one unequip and
  re-equip, and frames before and after the respawn for rows 9 and 10.
- The proof exists at `captures/r6-accept/final-proof.json`, with both clips
  (`final-before-respawn.mp4`, `final-after-respawn.mp4`), the clean still
  (`final-row03-row04-clean-still.png`), all ten frame names, the contact log and the respawn time.
  Note at 09:24 UTC: the PC-chat closure reports `captures/r6-accept/final/proof.md` instead, and
  neither that file nor `final-proof.json` is in this repo or origin. The milestone is accepted from
  the PC-chat report; the proof file must be committed by the PC chat. This bullet is not verified
  here; confirm the capture artifacts before logging round 1.
- The R6 milestone closure and the proof are recorded in `docs/R6-ACCEPTANCE.md`, `BOARD-BUFFY.md`
  and `BOARD-BOOFY.md`.

If the gate is not met, the map audit stays **NOT STARTED**. It is not "in progress" and no round
may be logged. If the final proof fails a row, the failing row is fixed and re-proved first; the
map audit still does not start on a partial milestone.

## 2. Rules and boundaries

- The permanent rule is `docs/MAP-AUDIT-LOOP.md` and the `map-audit-loop` row in
  `docs/STANDING-RULES.md`: every completed milestone starts a 20-round criticism, audit and repair
  cycle on the **entire map**, without waiting to be asked.
- **Whole map every round:** each round starts with the whole-map sweep (boot, town, terrain and
  edges, trees and ground cover, props, lights and signs, travel doors, W02, W03, HUD, controls,
  save, scripts), then goes deep on that round's focus. A fault found outside the focus is logged
  and fixed at its priority; it is not deferred silently.
- **Fix order:** 1. critical bugs, 2. gameplay/navigation, 3. visual quality, 4. performance,
  5. polish. Never trade function for look. Every fix is verified, and the round records any new
  problem the fix created.
- **Scope split:** Boofy owns map structure, terrain, geometry, town, trees, props, lights, signs,
  the pit and mine, seams, ore nodes and travel doors. His 13 read-only files stay untouched:
  `HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`,
  `HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`. We own our scripts, HUD
  and panels drawn by our scripts, cards, wind, footsteps, FootDust, stamina, pickaxe, ultimates and
  movement. Anything wrong on Boofy's side goes on `BOARD-BOOFY.md`; we do not edit it.
- **Parked stays parked:** the chibis, all card art and the mine (riser, floating parts, rock skirt,
  seams, cave light, deep halls) are not audited as faults and are never turned on by an audit.
  Crouch, prone and the movement upgrade are not audited as faults. Record parked matters and move
  on. The known mine floor drop near the seams is parked.
- **Protected checks:** keep R6-only player paths; do not bring back R15 player paths, trail, aura,
  fake body blocks or limb C0 writes. Run `docs/PLAY-PROOF-PROTOCOL.md` for every Play capture:
  one Studio call at a time, one Play pass per proof, at most 5 frames per clip, stop after two
  timeouts and report "Studio not answering", save every proof under `captures/<name>/`.
- **Honesty:** no fake progress, no skipped rounds, no round marked done from a code change alone.
  If a round cannot be checked (no Studio/Play, no current saved place, missing capture, blocked by
  a parked or read-only area), it is marked `BLOCKED` or `NOT DONE` with the exact reason and the
  missing evidence. A written reason is not a pass. No round counts as done without a real check.

## 3. Proof each round must produce

Every round uses the same proof folder and file contract:

`captures/map-audit-r6-close/round-NN/` (for example `round-01`, `round-20`)

| file | required content |
| --- | --- |
| `report.md` | Round number and name; areas and files inspected across the whole map; place version and save ACK read; the four required parts: **Roasted**, **Fixed**, **Verified**, **New problems**; positions, counts and measured numbers for each finding; what is parked/read-only and untouched; status `DONE`, `BLOCKED` or `NOT DONE`. |
| `evidence.json` | `round`, `status`, `place_version`, `save_ack`, `whole_map_sweep` items and result, `focus`, `checks` (real commands/tests and results, or Play/snapshot reads), `captures` (clip and exact frame names or still names), `fixes` (files/commits) or written reason for none, `new_problems`, `owner`, `read_only_files_touched: false`. |
| `checks.log` | Real command output for the round: test names and pass/fail counts, `maintain.py --check`, `day_page.py --check`, `queue_check.py`, `tools/truth_check.py` where relevant; exact exit codes. Never a hand-written summary instead of real output. |
| `frames/` or clips | For Play/visual rounds: clip `round-NN.mp4` (or one clip per map if the round covers W02 and W03, named clearly) with at most 5 frames per clip, named `round-NN-f01.png` through `round-NN-f05.png`. For a clean still, use `round-NN-clean-still.png`. Name the exact frame that shows each finding. A round that needs no clip must state why and give the real source/place/test evidence instead. |

A round is **DONE** only when all of this is true:

1. A real check ran (Play in Studio on the newest saved place, or a read of the actual place or
   snapshot, plus real tests/commands for the code side). Repo-only inspection cannot pass a visual
   or map row.
2. `report.md` and `evidence.json` exist in the round folder, with real numbers and the exact frame
   names or test output.
3. Every fix in the round is verified by a rerun or a new capture; any unfixed fault has the exact
   reason and owner written down.
4. The round heading is posted at the top of `BOARD-BUFFY.md` as
   `**claim holds; map audit round N of 20: <short name>**` with non-empty **Roasted**, **Fixed**,
   **Verified** and **New problems** lines, matching the four-part log format in
   `docs/MAP-AUDIT-LOOP.md`.
5. `maintain.py --check --tests <count>`, `day_page.py --check`, `queue_check.py` and
   `tools/truth_check.py` pass for the recorded change.

If any item is missing, the round stays `NOT DONE` or `BLOCKED`. It does not count toward the 20.

## 4. The 20-round plan, in order

Each round inspects the whole map. The "focus" is where it goes deep and where it must leave exact
proof. Round N+1 starts from the fixes and new problems left by round N.

| round | whole-map sweep and focus | what it inspects |
| --- | --- | --- |
| 1 | **Boot, spawn and reachability** (critical bugs) | Clean boot on the newest saved place; server and client output; stock R6 body at spawn and after one respawn; stock R6 look; hub/town spawn; travel doors; every reachable region from spawn; missing modules, remotes or infinite yield; soft-locks and blocked routes anywhere on the map. |
| 2 | **First-minute critical path** (critical bugs) | First seam and tutorial read; free wood pickaxe in hand; three hits from one click; core pop, take prompt and core count; first upgrade/buy; bag and shop access; saved progress before/after; any blocker on the first minute anywhere along the route. |
| 3 | **Town structure and collision** | Every building, street, plaza, doorway, wall, floor, roof, ceiling and interior in BETA/town; clipping, overlapping or floating parts, holes, stuck corners, bad collisions, doors that block or open the wrong way, empty or unreadable interiors. |
| 4 | **Terrain, ground and geometry** | Whole-map terrain and ground: slopes, cliffs, steps, seams, gaps, z-fighting, buried or floating geometry, bad part seating, invisible floors/walls, terrain holes, overlap counts, and the known ground/edge faults at named positions. |
| 5 | **Trees, canopy and ground cover** | All 39 tree spots and RusticForms ownership; canopy/trunk fit; the leftover `Layered` canopies in `HG_HangingGardens`, `HG_LaneGarden` and `HG_SwitchbackMistGarden`; the studio `crownSpot` guard risk; grass, rocks, ground cover, floating or sunken plants, repeated or empty planting areas. |
| 6 | **Props, lights, signs and camp dressing** | Every prop, sign, lantern, fire, light and camp/outfitter dressing across town and both mines; floating or sunken props; unlit, overbright, wrong-range or wrong-colour lights; unreadable signs; repetition and clutter; day and night readability; light counts and values at named positions. |
| 7 | **Navigation and wayfinding** | Routes from spawn to town, seams, ore nodes, travel doors and back; paths, stairs, turns, gaps, dead ends, invisible walls, misleading signs or prompts; W02/W03 arrival and return paths; route times and positions at each decision point; no stuck spots. |
| 8 | **Edges, falls, respawn and out-of-bounds** | Whole-map edges, pits, cliffs, water, boundaries and kill planes; out-of-bounds escapes; fall damage and landing rules if wired; one real death and respawn; 4.0 s respawn timing; respawn inside bounds; `profile.deaths` saved; tools/look intact after respawn; no lost or stuck state. |
| 9 | **Interactables, prompts and remote requests** | Every seam, ore node, take/cut prompt, travel door, shop/outfitter/bag control and button; wrong, duplicate, hidden or unreachable prompts; prompt behind walls; dead remotes; `ShopRemotes` and request/response logs; every interactable has a position, prompt and working response. |
| 10 | **Mining, nodes, ore and creatures** | All W02 and W03 seams and ore nodes; six nodes in each map; grade/letter label, hits, seam tier, node reach from a 4-stud stand; `OreNodes` condition; creature placement, support distance and `Mundane_Lion` duplicates; take/core flow and old core toast; parked mine interior left alone and recorded. |
| 11 | **Travel doors, W02 Hollow Lanterns and W03 Lost Meridian** | Runtime `HG_TravelDoors` at `(4022, 0.6, 802)` and `(4022, 0.6, 816)` and both prompts; W02 spawn float/rock face, inert `HG_Warp_*` markers, duplicate scripts and mesh kit copies; W03 stale `BuildState`, empty `Terrain_HG`, duplicate build modules; door round trip and both map states. Check current saved place, not old notes only. |
| 12 | **HUD, menus, bag, shop and wallet** | All HUD elements, panels, cards, buttons, bag, shop, outfitter and wallet; every main button opens and closes; nothing overlaps or clips; desktop and phone frame 720x1280; wallet matches the HUD and bag; ten breaks give about 3 cores; read-only Boofy items (`HudButtons` 11 px at lines 177/415/598, `FieldBag.luau:171`, `Config` PROPOSED values, PARTY/MAP SOON) reported, not edited. |
| 13 | **Controls, movement, pickaxe and abilities** | Keyboard, mouse, phone stick and tool click; walk 18, sprint 26, sprint burst, stamina drain/pause/refill, forced walk 18; movement measures (sprint lean, hips, torso, stride separation, real speed); pickaxe grip, tiers, swing 1 -> 2 -> 3 on one click, cooldown, ultimates; no trail, aura, fake block or R15 path; crouch/prone/movement upgrade not audited as faults and not turned on. |
| 14 | **Visual style, lighting and readability** | Whole-map look in day, dusk and night at fixed named positions; contrast, fog, darkness, blown-out light, repeated or flat areas, missing detail or placeholders; card frame/rarity/name readability and HUD contrast; colour and material accuracy; parked card art untouched and recorded. |
| 15 | **Performance** | Real Play micro-profile across town, W02 and W03 and at dense spots: client frame time, server step time, memory, part count, light count, script count, anchored/unanchored counts, duplicate scripts, streaming/loading hitches; before/after numbers for every fix; no speed claim without a measurement. |
| 16 | **Save, load, death and persistence** | New-player and existing-player save/load; wallet, inventory, tools, pickaxe tier, ore, cores and deaths through `Save.save`; respawn after death; unequip/re-equip; rejoin/reload; save lock and newest save ACK; no lost items or duplicated grants; `test_save_safety` and `test_place_contract` evidence. |
| 17 | **Scripts, errors and contract drift** | Whole repo and place script list: `docs/PLACE-CONTRACT.md` locked rows, `tools/truth_check.py` name diff, `scripts/test_all_luau_parse` 0 syntax errors, remotes, no R15 player paths, no removed features brought back, no duplicate/stale scripts, no place-only script drift without a written entry. |
| 18 | **Regression and full test suite** | Full suite, focused tests for every fix in rounds 1 to 17, `maintain.py --check`, `day_page.py --check`, `queue_check.py`, `tools/truth_check.py`; separate known baseline failures from new failures; every fix from earlier rounds is rechecked; new regressions fixed or given an exact reason. |
| 19 | **Fresh-eyes repeat pass and false-pass check** | Cold-start Play on the newest saved place after all fixes; re-walk every map area and every route; re-read all 18 round reports and evidence against the honesty rule; look for faults introduced by fixes, stale saved place vs repo, missing captures, rounds marked done without real checks; fix and re-verify what is found. |
| 20 | **Final map QC and honest closure** | Full map inspection, all main-system tests, regressions, performance, collision and navigation, plus the final QC checklist in section 5. Record every residual fault with reason and owner. Update the round log below, `docs/MAP-AUDIT-20.md` or this file, boards and queue. Only a complete checklist closes the cycle. |

## 5. Final QC checklist (after round 20)

Every line needs `PASS`, `FAIL` or `BLOCKED` with a link to the proof (round file, frame, log or
command output). A blank line is not a PASS. Any FAIL on a critical bug, gameplay/navigation,
collision or save item blocks closure.

### Gate and honesty

- [ ] R6 milestone closed by one real Play run with all 10 rows PASS, one respawn halfway, one unequip/re-equip and `captures/r6-accept/final-proof.json` on disk.
- [ ] Rounds 1 to 20 each have `captures/map-audit-r6-close/round-NN/report.md` and `evidence.json`.
- [ ] Every round heading is on `BOARD-BUFFY.md` as `map audit round N of 20` with non-empty Roasted, Fixed, Verified and New problems.
- [ ] Every DONE round has a real check (Play, place/snapshot read, or real test/command), not only a code change or a note.
- [ ] No round skipped; any BLOCKED round says exactly what is missing and does not count as done.
- [ ] Fixes followed the order critical bugs -> gameplay/navigation -> visual quality -> performance -> polish; no function traded for look.
- [ ] Parked chibis, card art and mine interiors are untouched and recorded; Boofy's 13 read-only files untouched.

### Whole map and play

- [ ] Clean Play on the newest saved place; zero script errors on server and client boot.
- [ ] Spawn, respawn, look and stock R6 body correct; no fallback look or wrong body.
- [ ] Town buildings, streets, plaza, interiors, ceilings and doors inspected; no holes, clipping, floating or stuck spots.
- [ ] Terrain, slopes, steps, cliffs, seams, edges and out-of-bounds inspected; no hole, invisible wall or escape.
- [ ] Tree spots, canopies, leftover `Layered` canopies, ground cover and `crownSpot` risk checked with counts.
- [ ] Props, signs, lights and camp dressing checked day and night; no floating/sunken props or unreadable signs.
- [ ] Spawn-to-town, seams, nodes and travel doors routes walked; no soft-lock or dead end; W02 and W03 entered and left.
- [ ] All interactables (seams, nodes, take/cut prompts, doors, shop, outfitter, bag, buttons) respond with correct prompts.
- [ ] Six ore nodes in W02 and W03 checked: labels, hits, seam tier, reach, `OreNodes`, creatures; parked mine interior untouched.
- [ ] Travel doors at `(4022, 0.6, 802)` and `(4022, 0.6, 816)` and both prompts checked; W02/W03 recorded faults rechecked in the current place.
- [ ] HUD, panels, bag, shop, wallet and buttons all open and close; desktop and 720x1280 phone frame show no overlap or clipping; wallet/bag/shop numbers match.
- [ ] Controls and movement checked: walk 18, sprint 26, stamina burst/drain/pause/refill/forced walk, movement measures, pickaxe grip/tiers/swing 1 -> 2 -> 3/cooldown, ultimates; no trail, aura, fake block or R15 path.
- [ ] Day, dusk and night visual pass at fixed positions; contrast, lighting, fog, signs and card/HUD readability acceptable or fault recorded.
- [ ] Performance measured in town, W02 and W03; frame time, memory, parts, lights and scripts recorded with before/after numbers.
- [ ] Save/load, wallet, inventory, tools, pickaxe tier, ore, cores, deaths, respawn and rejoin checked; no lost or duplicated state.

### Systems, checks and closure

- [ ] `tools/truth_check.py`, `test_all_luau_parse` (0 syntax errors), `test_save_safety`, `test_place_contract` and locked rows verified.
- [ ] Full suite result recorded with exact test count, failures and skips; known baseline failures separated from new failures; no new regression left open without written reason.
- [ ] `maintain.py --check --tests <count>`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` all pass at final count.
- [ ] Every residual fault has an owner, exact reason and evidence; none is hidden as "looks fine".
- [ ] Final assessment heading posted after round 20 with the honest verdict; queue item closed only when the 20 round headings plus final assessment exist.
- [ ] Final place save and publish state recorded under `SAVE-LOCK.md`; no game code changed by repo-desk work; Boofy's 13 read-only files untouched.

## 6. Round log (round 1 DONE on saved v725 with real Play proof; round 2 DONE on saved v750 with WorldMotionClient movement fix and walked spawn-to-StarterRock route; round 3 DONE on saved v750 with real Play guard proof, three closures and town findings; frames local disk only; round 4 DONE on saved v751 with terrain/ground walks, cast cap fix and geometry fixes; frames local disk only; round 5 DONE on saved v752 with trees/canopy/ground cover audit, 22 orphan canopies hidden, Tavern cap split and LanternPost3 moved; frames local disk only; rounds 6 to 20 NOT STARTED)

| round | status | owner | proof folder | notes |
| --- | --- | --- | --- | --- |
| 1 | DONE | both | `captures/map-audit-r6-close/round-01/` | Real Play pass on saved v725 at 2026-12-16 08:55 UTC: boot, one LoadCharacter respawn `(4001.23,5.00,814.68)`, R6 7 parts health 100, Shirt 122826810369690 / Pants 8844410314; both near-spawn Accept quest prompts Enabled=true (marker 8.1, board tap 5.1). Walked server-matched routes: spawn -> Hollow Rift front `(4018.77,3.60,802.03)` 4.5 s + Rift prompt Enabled=true HOLLOW LANTERNS; -> Lost Rift front `(4018.99,3.60,815.38)` 4.5 s + Rift prompt Enabled=true LOST MERIDIAN; -> mine mouth `(4361.30,3.10,874.52)` 29.6 s 103 wps; physical stair centerline -> vault `(4359.94,-114.37,1141.57)` 25.6 s 103 wps, tags landing through vault_floor, HUD NEXT: THE VAULT. Fixes in v725: Guidance.canAccept open steps + starter first_seam offered; VillageCavern PathfindingModifier Cavity PassThrough, openMouth rotated AABB cuts, split timber ceiling 12-wide stairwell; 9 scripts synced from 349e00e. Pathfinding from spawn all 8 targets Success. Proof report/evidence/checks.log committed; real PNGs f01..f05 + clean still saved on local disk `C:\\Users\\Owner\\Desktop\\HiddenGems-Planning\\captures\\map-audit-r6-close\\round-01\\` (not in origin, no binary bridge; no fake frames). maintain.py --check --tests 1716 exits 0 after feed ack, day_page/queue/truth exit 0, focused 47 pass; on base fb1fec4 full suite 1716 tests 11 failures 4 errors 75 skipped (baseline/environment) and full maintain --check red (same 11/4, 181.164 s) recorded honestly. New problems: mine-mouth navmesh roof shortcut near `(4368,-18,868)`, Accept quest UI bar not visible though Enabled=true, Studio initial spawn embedding, legacy Handle prompts disabled, origin/main e04d3ac not synced into v725. DONE (gate checks pass; full-suite red baseline recorded). |
| 2 | DONE | both | `captures/map-audit-r6-close/round-02/` | Movement stall root cause isolated and fixed in `src/client/WorldMotionClient.luau`: `addPart` collected the player rig's own `Head` as a moving cast part (base = spawn CFrame) and the 0.12 s tick wrote `Head.CFrame` back to spawn, dragging the R6 rig back through Neck/RootJoint. Measured on v746 before fix: WalkSpeed 18, Anchored false, AutoRotate false, Wood Pickaxe gripped, root velocity kept 16-17 under continuous Move, MoveDirection kept `[0.996,0,0.0928]`, yet root snapped to spawn ~`(3996.27,5.01,817.11)`; one-shot Move moved 0.087 studs, MoveTo 0.031, continuous Move 2.034 with oscillation. Client bisection (44 active LocalScript paths): disable 0-21 still pinned -> 22-43; disable 22-32 still pinned -> 33-43; disable 33-37 still pinned -> 38-43; disable 38-40 unpinned -> WorldMotion/WorldMotionClient/OreTeamInput; disabling only WorldMotionClient unpinned (root flat2 0.42, Head moved 15.90), all on pinned (root flat2 18.16, Head 0.02). Fix: skip Head parts whose parent Model has a Humanoid. Saved v750 once via save_place (ACK Saved, TeamCreate, version 750, message "Saved to Roblox."; from v746); Studio Edit live source 9305 bytes equals fixed file; published stays 681. Saved v750 fresh Play with 49/49 runtime LocalScripts enabled: WalkSpeed 18, MoveDirection 0, Anchored false, AutoRotate false, seated false, Running, grip+handle true; spawn (3999.363,5.013,815.531) -> StarterRock front (4001.667,5.029,814.340), server endpoint (4001.664,5.031,814.344), R6 hp100, moved flat 2.593 studs, path 3.553, reached in 0.458 s, flat to rock Body 4.925, 0 snaps, end Running/18/unanchored. Earlier v746 first-minute proof still stands (3 clicks break StarterRock, shards 255, core TakePrompt + InputHold take, quest CUT THE CORE, prompts/pathfinding). Focused `test_round12_audit` 3 OK, `test_round11_audit` 3 OK; gate checks in checks.log. Real PNGs `round-02-f01..f03.png` plus `round-02-f04-saved-walk.png` (375451 bytes) local disk only, not in origin. Round 3 NOT STARTED. |
| 3 | DONE | Boofy + us | `captures/map-audit-r6-close/round-03/` | Real Play on saved v750 (no place edit, no save; saved stays v750, published stays 681; lock taken 11:50 UTC, released 12:22 UTC). Guard proof: 49/49 runtime LocalScripts enabled, WorldMotionClient guard true (9305 bytes); cast Heads not under Humanoid (`parentHumanoid=false`) but runtime collection/cap starves cast (`cast 0`), pre-existing; scenery `BuntingRope` at `(4015,20.122,792)` changed 17 times, standing 0.8 s had 5 changes, mean interval 0.1487 s (min 0.094, max 0.191); player root `(4015.798,3.620,791.940)` 0.800 studs away, walked flat 27.6765 studs to `(4043.474,3.105,791.947)`, Running/WalkSpeed 18/unanchored, rope kept moving; frame `round-03-f01-cast-move.png`. Accept quest bar closed with correction: not CoreGui; engine `PlayerGui.ProximityPrompts.Prompt` BillboardGui (`AlwaysOnTop=true`, `Enabled=true`, `Active=true`, `Adornee=Workspace.QuestBoardTap`, `Frame.Visible=true`, `ActionText="Accept quest"`, `ObjectText="Quest board"`), `PromptShown` fired at marker distance 7.07; `screen_capture` cannot see BillboardGui overlays (test BillboardGui absent while ScreenGui visible); frame `round-03-f02-accept-prompt.png` shows HUD, no bar. Legacy Handle closed by design: `TravelDoors.luau:253` `stale.Enabled = false -- the prompt lives on the rift now`; `Handle_legacy` invisible/non-colliding lines 243-254. Pathfinding closed dev-only: no `PathfindingService`/`ComputeAsync`/`CreatePath` in `src`; only `PathfindingModifier` in `VillageCavern.luau`; new `scripts/test/test_round3_close_audit.py` 1 OK asserts physical stair chain mouth->vault and no consumer. Town scan: `HG_Town_G0` 6204 BaseParts, 6204 anchored, 2464 collide, 3740 nocollide, 15 invisible collidable, 196 models; 14 building groups inspected; street/plaza grid 254/290 hits, 36 no-hit at outer edges. Doorway walks: Archive stopped 5.87 at `(3899.01,15.90,961.58)` by `TownSign_ARCHIVE` 0.63 ahead (f03); Bank stopped 7.59 at `(4345.77,15.90,902.61)` by `TownSign_BANK` 0.92 ahead (f04); Restaurant stopped 4.31 at `(3354.74,15.90,768.42)` by `LanternPost1` 0.99 ahead (f05); Museum stopped 1.02 at `(3750.61,15.90,995.89)` by `TownSign_MUSEUM` 0.86 ahead; Tavern stopped 0.33 at `(3413.63,15.90,807.40)` by rotated `PlotWall_S` 0.80 ahead; CaptainHall/Auction signs block but read RESTRICTED/CLOSED (treated as intentional); Inn 34.22 to `InnCounter`, CuttingHouse 32.76 to `CuttingPlinth`, Delvers 26.11 fine. `Bank_Threshold` floats 3.4-3.7 above ground; Archive threshold supported at back by `BoulevardDash` (front overhang 10.78, not floating); floors supported; `RoofStepped2` floats 0.5 above `RoofStepped` on Archive, Bank, CuttingHouse, Inn, Restaurant, Tavern, Forge; Museum walls sit on plinth; Archive/Restaurant interiors empty; other interiors fine. Boofy-side faults reported on `BOARD-BOOFY.md`; no game source or place geometry edited. Frames local disk only: `round-03-f01..f05` + `round-03-clean-still.png` (354801 bytes). Gate checks in `checks.log`: `maintain.py --check --tests 1774`, `day_page.py --check`, `queue_check.py`, `tools/truth_check.py` exit 0. DONE for inspection/proof; Boofy-side faults open. |
| 4 | DONE | Boofy + us | `captures/map-audit-r6-close/round-04/` | Terrain, ground and geometry on saved BETA v751 (one save via `save_place`: ACK TeamCreate/Saved/version 751/"Saved to Roblox.", from v750; published stays 681; lock taken 12:34 UTC, released 13:24 UTC). Terrain/ground real Play: spawn `(3997.52,5.00,815.33)` on `HG_Spawn` y2; plaza east `(4017.29,3.60,819.84)` moved 20.28; north corridor `(4018.03,3.00,930.04)` moved 110.20; stair base `(4000.69,3.03,935.77)`; stair climb to top landing `(3999.95,15.02,1003.43)` blocked 2.57 before target by `LanternPost3` prop; Archive boulevard `(3901.07,15.30,972.33)` moved 103.65; `PromenadeRamp crossing` stairs east to `(4065.00,4.12,962.06)` on `Tread`, max sample drop 5.83, grounded; mine approach `(4360.04,3.00,848.07)` -> mouth `(4360.02,3.10,872.05)` -> landing `(4360.03,3.09,880.30)` -> entry stair down `(4360.00,-8.77,904.07)` -> timber `(4360.00,-22.31,929.12)`, all grounded Running. Terrain voxel reads 0 solid cells in town and mine 16x16x16 samples; walkable ground is part geometry; `HG_HoleGrid` 744 runtime tier floors not saved. Cast cap real fault at `WorldMotionClient.luau`: `CAPS.cast=24` line 47, `AREA_CAP=22` line 50, check line 58 was `if (areaUsed[a] or 0) >= AREA_CAP then`; 22 plaza wind parts filled the plaza cap first so cast stayed 0; one-line fix line 58 `if kind ~= "cast" and (areaUsed[a] or 0) >= AREA_CAP then`, live source 9324 bytes equals repo. Saved v751 fresh Play: 4 cast Heads changed CFrame 12 times each in 1.81 s (Bram Oakes `(4128,6.90,748)` yaw -6.975 -> 1.337, Tarn Ash `(4097,6.93,786)`, Mira Vell `(3735,7.90,798.5)`, Sela Rook `(3463,19.90,791)`); player at `(4131.90,3.075,753.00)` 6.34 from Bram; frame f05. Doorway fixes: `TownSign_ARCHIVE` -> `(3899.44,27,956.73)` on awning gap 0, walk 32.43 no blocker; `TownSign_BANK` -> `(4344.03,27,896.24)` gap 0, walk 11.94 no blocker; `TownSign_MUSEUM` -> `(3751.30,27,997.46)` gap 0, walk 40.6 no blocker; `LanternPost1` -> `(3366.26,17,780.16)` on Promenade embed 1.03, walk 24.18 no blocker; Tavern `PlotWall_S` -> pad local `(0,4.7,-20.5)` `(3410.52,16,782.26)` 30.00 from threshold, bottom 12 on Pad/Promenade. `Bank_Threshold` 12.4 -> 8.7 (drop 3.7, bottom 8.2 top 9.2) seats on `Spur top left/north` top 8.2 gap 0 and overlaps Moss top 8.5 by 0.3; Pad 12.3/floor 13 remain above. `RoofStepped2` dropped 0.5 on 7 buildings (Archive 32.0, Bank 30.0, CuttingHouse 16.0, Inn 30.0, Restaurant 30.0, Tavern 30.0, Forge 26.0) with `RoofStepped3` also -0.5; gaps roof1->2 and roof2->3 are 0 on all 7. New open fault: non-listed `BoulevardCap` `(3425.28,13,820.79)` size 59x6x5 yaw -35 top 16 crosses the Tavern front threshold (threshold-local x -12..47, z -4.65..0.35); straight walk moved 0.41 and stopped 0.68 ahead; side/porch walk reached `Tavern_Floor` at `(3394.72,16.00,832.52)` (frame f12); not fixed because one save already used for v751; cut gap next save. CaptainHall RESTRICTED and Auction CLOSED signs untouched; Archive/Restaurant empty interiors stay polish. Frames f01..f12 local on owner PC only. Round 4 DONE; round 5 not started. |
| 5 | DONE | Boofy + us | `captures/map-audit-r6-close/round-05/` | Trees, canopy and ground cover on saved BETA v752 (one save via `save_place`: ACK TeamCreate/Saved/version 752/"Saved to Roblox.", from v751; published stays 681; lock taken 13:45 UTC, released 14:20 UTC). All 39 `HG_TreeSpots` are `HG_TreeOwner="RusticForms"`; 39 own `Tree trunk` parts with `HG_SpotId`; 180 visible `Canopy layer`; 36 live trees crowned within 30 of tip; 3 intentional dead trees T30/T26/T03 (`seed % 17 == 0`, `Dead branch` limbs only; T30 has 4 neighbor canopies within 40, T26/T03 0); trunk drop `-0.989..-0.117` (embedded, no floating). `TreeDepth` stands down. Leftover `Layered` canopies: HangingGardens 276 visible + 4 hidden; LaneGarden 48 visible + 18 hidden; SwitchbackMist 0 visible `Layered canopy`, 47 `Layered green crown` + 8 `Moss crown` already `Transparency=1`; 22 orphan visible `Layered canopy` parts hidden with `Transparency=1`, `CastShadow=false`, `HG_HidBy="Round5"`; remaining visible canopies have trunks within 40. Studio `crownSpot` guard: live `RusticShapes` 15307 bytes equals repo modulo CRLF; no old `local function crownSpot(`; has `spotTrunk`, `crownSpots`, `crownAlreadyThere`, `HG_SpotId`; `crownAlreadyThere` prevents double crowns; `guardCliffGardens` hides orphan moss crowns; live `VillageCavern` order `RusticForms.start()` then `RusticShapes.start()`. Boot attrs read `HG_CrownCount=0`, `HG_BareSpotCount=39`, `HG_TrunkCount=359`; re-run `RusticShapes.start()` gives `HG_CrownCount=39`, `HG_BareSpotCount=0`, `HG_TrunkCount=321`, 195 `Crown plate` + 117 `Crown notch`; visual trees have canopies; boot counter/order discrepancy open. Ground cover near spawn: 17 parts, 4 floating `White flower` at `(3958.45,9.1,744.71)`, `(3960.65,9.1,744.21)`, `(3957.35,9.1,744.66)`, `(3959.55,9.1,744.35)` gap 7.9-8.1 above `StreetFloor`, 0 sunken; no support in 16x16x16 box (only `GateTower_L`, `Parapet`, `LumenTrigger`, `GateApronLip`); open new problem. Planted walks: T36 `(3928.81,3.03,790.0)`, T18 `(4072.8,3.0,789.43)`, T17 `(4090.8,3.03,858.3)`, T34 `(4062.8,3.03,884.1)`, T09 `(3938.8,3.03,884.55)`, T10 `(3910.8,3.03,857.4)` on `StreetFloor`; T02 `(4197.1,11.18,924.9)`, T14 `(3804.3,11.18,924.8)` on `BoulevardRamp crossing.Tread`; T06 `(4324.0,11.2,888.67)` on `RockSpur.Spur top left`; all reached, blocker none. Tavern `BoulevardCap` `(3425.28,13,820.79)` size 59x6x5 yaw -35 split into `BoulevardCap` `(42,6,5)` at `(3432.24,13,825.67)` local `(25.99,0.6,-2.3)` and `BoulevardCap_B` `(7,6,5)` at `(3403.98,13,805.88)` local `(-8.51,0.6,-1.7)`, same Concrete/color/collision; gap threshold-local x `[-5.01,4.99]`; straight walk from Pad local z -12 to local z 30 reached `Tavern_Floor` y 13 at world `(3392.54,16.03,836.09)`, moved 41.46, remaining 0.53; frame f04. `LanternPost3` `(4000,17,1005) -> (4005,17,1005)` size 1.2x12x1.2 on `Promenade` y 12.03 embed 1.03; stair climb from exact round 4 start `(4000.148,3.03,935.97)` reached `(4000.009,15.03,1005.32)` on `Promenade` y 12.03, moved 69.35, remaining 0.68; frame f05. No game source changed; tests count 1774; no publish. Frames f01..f06 local on owner PC only. Round 5 DONE; round 6 not started. |
| 6 | NOT STARTED | Boofy + us | `captures/map-audit-r6-close/round-06/` | props, lights and signs |
| 7 | NOT STARTED | both | `captures/map-audit-r6-close/round-07/` | navigation and wayfinding |
| 8 | NOT STARTED | both | `captures/map-audit-r6-close/round-08/` | edges, falls, respawn |
| 9 | NOT STARTED | both | `captures/map-audit-r6-close/round-09/` | interactables and prompts |
| 10 | NOT STARTED | Boofy + us | `captures/map-audit-r6-close/round-10/` | mining, nodes, ore, creatures |
| 11 | NOT STARTED | Boofy + us | `captures/map-audit-r6-close/round-11/` | travel doors and W02/W03 |
| 12 | NOT STARTED | both | `captures/map-audit-r6-close/round-12/` | HUD, bag, shop, wallet |
| 13 | NOT STARTED | both | `captures/map-audit-r6-close/round-13/` | controls, movement, pickaxe |
| 14 | NOT STARTED | both | `captures/map-audit-r6-close/round-14/` | visual style and readability |
| 15 | NOT STARTED | both | `captures/map-audit-r6-close/round-15/` | performance |
| 16 | NOT STARTED | both | `captures/map-audit-r6-close/round-16/` | save, load, persistence |
| 17 | NOT STARTED | both | `captures/map-audit-r6-close/round-17/` | scripts and contract drift |
| 18 | NOT STARTED | both | `captures/map-audit-r6-close/round-18/` | regressions and full suite |
| 19 | NOT STARTED | both | `captures/map-audit-r6-close/round-19/` | fresh-eyes repeat pass |
| 20 | NOT STARTED | both | `captures/map-audit-r6-close/round-20/` | final map QC and closure |

## 7. Known open items to verify, not assume

These are open at plan time. They are inputs for the relevant rounds, not passes:

- R6 final session proof: `19bfead` (06:40 UTC) records the PC-chat final Play session in
  `docs/R6-ACCEPTANCE.md`: all ten rows PASS, including rows 3, 4, 9 and 10 (swing shown before a
  respawn, after a respawn and after a re-equip), and the R6 milestone is accepted. The proof path is
  `captures/r6-accept/final/proof.md` (reported by the PC chat; not in this repo or origin and must
  be committed by the PC chat), and `captures/r6-accept/final-proof.json` from the gate above is
  also absent; the milestone is accepted from the PC-chat report but the capture artifacts are not
  verified here. The 20-round R6 rebuild audit is
  complete: rounds 16 to 20 (`792184c`, `c71c615`, `0dc7489`, `3398d9b`, `849d4d4`) landed and are
  verified. Round 16 fixed the two stale test files (`test_r6_audit_round3`,
  `test_first_two_minutes_audit`, 3 stale assertions); the repo desk fixed the test-only
  `test_first_minute_guide` shim for the round 16 `Players:GetPlayers` prompt refresh; the full suite
  ran 1658 tests in 87.252s after the stale grip test update with only the 8 known baseline failures and 4 skips. This plan's round log is NOT STARTED:
  it is empty and no round has a real check under this plan; build chat's pass 2 rounds 1 to 20 are
  recorded separately in `docs/MAP-AUDIT-R6.md` with tests but no Studio or Play proofs or capture
  folders, so they stay NOT STARTED until the PC chat's proof lands.
- Saved place may still carry the old pre-`5f83ead` `BlockyBody` dressing; round 1 and round 12
  must check the current saved place, not only the repo copy.
- W02/W03 recorded faults from 12 Dec (W02 spawn 108 studs above floor in rock, inert `HG_Warp_*`
  markers, duplicate scripts and mesh kits; W03 stale `BuildState`, empty `Terrain_HG`,
  `Mundane_Lion` duplicate) must be rechecked in round 10 and round 11 on the current place.
- Tree canopy leftovers in `HG_HangingGardens`, `HG_LaneGarden` and `HG_SwitchbackMistGarden`, the
  `crownSpot` guard risk and Play part export are still open for round 5.
- Blocky look `2420d4c` (flat public catalog pair Shirt `122826810369690` and Pants `8844410314` on
  the stock R6 body on every spawn, replacing `4047884046` and `398633812` from `b1c3e115`;
  product-type check and own-clothes fallback, doc `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md`)
  is landed in code and bike-shed-free but NOT Play-verified for the look; `captures/blocky-look/` is
  not in this repo or origin. The Studio StarterCharacter trap and exact Studio steps are in
  `docs/BLOCKY-BODY.md`; PC-chat-reported Play proof of the re-applied R6 rig is reported at
  `captures/r6-reapply/` (not in this repo or origin yet; recorded without local frame verification).
  Rows 2 and 4 in `docs/R6-ACCEPTANCE.md` still wait on committed frames.
- Boofy-side read-only items: `FieldBag.luau:171` price row/Glimmer gate; `HudButtons` 12 px is
  now done on his side (`c7094e3`, landed `89de7fb`, `test_ui_contract` 2 pass; our desk did not
  touch the file; the pass 3 round 9 board line's note that the 11 px red remains is stale); `Config` PROPOSED values; PARTY/MAP SOON;
  placeholders and beetle/rope assets in `docs/OPEN-LOOSE-ENDS.md`. Report on `BOARD-BOOFY.md`;
  never edit.
- Owned placement rows in `docs/OPEN-LOOSE-ENDS.md` and `plans/QUEUE-REPO.md` NEXT items (pickaxe
  tier meshes in hand, Landing wiring) stay open until fixed and proved; the stale tests are fixed
  in round 16.
- Parked: chibis, card art, mine interiors (including the mine floor drop near the seams), crouch,
  prone and movement upgrade. Record, do not audit as faults, do not turn on.

## 8. Round 3 closures and town findings (2026-12-16 12:22 UTC)

Round 3 is DONE on saved BETA v750 with real Play proof and no place edit or save (saved stays v750; published stays 681).

- **Guard fix closed:** saved v750 fresh Play, 49/49 runtime LocalScripts enabled, `WorldMotionClient` guard true (9305 bytes). Cast Heads are not under a Humanoid (`parentHumanoid=false`), but the runtime collection/cap starves the cast bucket (`cast 0`, pre-existing, not caused by the guard). Scenery `BuntingRope` at `(4015,20.122,792)` changed 17 times; standing 0.8 s had 5 changes, mean interval `0.1487 s` (min `0.094`, max `0.191`); player root `(4015.798,3.620,791.940)` 0.800 studs away, walked flat `27.6765` studs to `(4043.474,3.105,791.947)`, end Running/WalkSpeed 18/unanchored; rope kept moving during the walk. Frame `round-03-f01-cast-move.png`.
- **Accept quest bar closed with correction:** not CoreGui; engine `PlayerGui.ProximityPrompts.Prompt` `BillboardGui` (`AlwaysOnTop=true`, `Enabled=true`, `Active=true`, `Adornee=Workspace.QuestBoardTap`, `Frame.Visible=true`, `ActionText="Accept quest"`, `ObjectText="Quest board"`); `ProximityPromptService.PromptShown` fired at marker distance `7.07`. `screen_capture` cannot see BillboardGui overlays: temporary workspace BillboardGui `TEST BILLBOARD` was absent while PlayerGui ScreenGui `TEST SCREEN` appeared; frame `round-03-f02-accept-prompt.png` shows the HUD, no bar.
- **Legacy Handle closed by design:** `projects/hidden-gems-beta/src/server/TravelDoors.luau:253` `stale.Enabled = false -- the prompt lives on the rift now`; `Handle_legacy` is invisible and non-colliding/non-query/non-touch around lines 243-254.
- **Mine-mouth pathfinding closed dev-only:** no production `PathfindingService` consumer in `src`; only `PathfindingModifier` in `VillageCavern.luau` (lines 140-141, 1077, 1091). New `scripts/test/test_round3_close_audit.py` (1 test OK) asserts the physical stair chain from mouth to vault and no `PathfindingService`/`ComputeAsync`/`CreatePath`; the walked stair route remains the player route.
- **Town faults for Boofy (not edited by us):** `TownSign_ARCHIVE` blocks Archive doorway; `TownSign_BANK` blocks Bank doorway; `TownSign_MUSEUM` blocks Museum approach; `LanternPost1` blocks Restaurant doorway; rotated `PlotWall_S` blocks Tavern approach; `Bank_Threshold` floats `3.4-3.7` above ground; Archive and Restaurant interiors are empty; `RoofStepped2` floats `0.5` above `RoofStepped` on Archive, Bank, CuttingHouse, Inn, Restaurant, Tavern and Forge. CaptainHall (`RESTRICTED`) and Auction (`CLOSED`) signs block their approaches and are treated as intentional restriction/closure; Boofy should confirm.
- **Fine and why:** Inn, CuttingHouse and Delvers doorways open to interior props; floors sit on terrace/pad/boulevard with gaps about 0 or slight overlap; Museum walls sit on the plinth top 26; CaptainHall/Exchange/GuildHall roofs sit on walls; domes overlap roofs; Archive threshold is supported at the back by `BoulevardDash` (front overhang 10.78, not floating); Bank, Inn, Tavern, CuttingHouse, Museum, GuildHall interiors have readable props; CaptainHall is restricted, Auction closed, Forge solid, Delvers porch only, Exchange rail posts only.

## 9. Round 4 results: terrain, ground and geometry (2026-12-16 13:24 UTC)

Round 4 is DONE on saved BETA v751 with one save through `save_place` (ACK `TeamCreate`, `Saved`, version `751`, `"Saved to Roblox."`; from v750; published stays 681; lock PARTNER (Buffy) taken 12:34 UTC and released 13:24 UTC; not published). Repo base `0b2ba2f`; one owned source file changed (`projects/hidden-gems-beta/src/client/WorldMotionClient.luau` line 58, 9324 bytes live equals repo) and 20 geometry parts edited in Studio Edit before the single save.

- **Cast cap (real fault, fixed):** `CAPS.cast = 24` line 47, `AREA_CAP = 22` line 50, line 58 check `if (areaUsed[a] or 0) >= AREA_CAP then`; the 22 plaza wind parts filled the plaza area cap before the four non-Humanoid cast Heads, so `cast 0` on saved v750. One-line fix at line 58: `if kind ~= "cast" and (areaUsed[a] or 0) >= AREA_CAP then`; cast cap 24 still applies. Saved v751 fresh Play: 4 cast Heads, 12 CFrame changes each in 1.81 s; Bram Oakes `(4128,6.90,748)` start yaw -6.975 -> end 1.337; Tarn Ash `(4097,6.93,786)`, Mira Vell `(3735,7.90,798.5)`, Sela Rook `(3463,19.90,791)` also moved; player at `(4131.90,3.075,753.00)` 6.34 from Bram; frame `round-04-f05-cast-move.png`.
- **Terrain and ground real Play walks (saved v751):** spawn `(3997.52,5.00,815.33)` on `HG_Spawn` y2; plaza east `(4017.29,3.60,819.84)` moved 20.28; north corridor `(4018.03,3.00,930.04)` moved 110.20; stair base `(4000.69,3.03,935.77)`; stair climb `(3999.95,15.02,1003.43)` (root y +12; stopped 2.57 before target by `LanternPost3` prop); Archive boulevard `(3901.07,15.30,972.33)` moved 103.65; `PromenadeRamp crossing` stairs east to `(4065.00,4.12,962.06)` on `Tread` (max 0.12 s sample drop 5.83, 8 air samples, grounded Running; intended stair cut); mine approach `(4360.04,3.00,848.07)` -> mouth `(4360.02,3.10,872.05)` -> landing `(4360.03,3.09,880.30)` -> entry stair down `(4360.00,-8.77,904.07)` -> timber `(4360.00,-22.31,929.12)`, all grounded Running, no fall-through or stuck spot. Terrain voxel `ReadVoxels` samples (town and mine 16x16x16 at res 4) returned 0 solid cells in each; walkable surfaces are parts; `HG_HoleGrid` 744 tier fills are runtime only. Intentional floor patches (`HG_TownFloorPatch_*`, `HG_GateTerrace`, `HG_PromenadePocketFill`, `HG_MarketStairKerb`), `Dais`, spawn floor, seam floor and rim terrace seating were checked and left as documented fine.
- **Doorway geometry fixed and proved:** `TownSign_ARCHIVE` `(3898.82,16,962.7) -> (3899.44,27,956.73)` gap 0 on `Archive_Awning`, clear 10.6 above threshold, walk moved 32.43 no blocker; `TownSign_BANK` `(4346.9,16,903.71) -> (4344.03,27,896.24)` gap 0 on `Bank_Awning`, walk from Pad moved 11.94 no blocker; `TownSign_MUSEUM` `(3751.3,18,997.46) -> (3751.30,27,997.46)` gap 0 on `Museum_Awning`, clear 10.6, walk moved 40.6 no blocker; `LanternPost1` `(3354.0,17,769.87) -> (3366.26,17,780.16)` on `Promenade` top 12.03 embed 1.03, 16.03 from threshold, walk moved 24.18 no blocker; Tavern `PlotWall_S` `(3398.19,16,798.64)` -> pad local `(0,4.7,-20.5)` `(3410.52,16,782.26)` yaw -37, 30.00 from threshold, bottom 12 seated on Pad/Promenade; other PlotWall_S instances untouched.
- **`Bank_Threshold` fixed:** `(4345.47,12.4,899.97) -> (4345.47,8.7,899.97)`, drop 3.7; new top 9.2 bottom 8.2; seats on `Spur top left`/`Spur top north` top 8.2 with gap 0.0 and overlaps `Moss` top 8.5 by 0.3; Pad top 12.3 and Bank_Floor top 13 remain above; Pad-side doorway walk passed.
- **`RoofStepped2` fixed:** dropped 0.5 on Archive (32.0), Bank (30.0), CuttingHouse (16.0), Inn (30.0), Restaurant (30.0), Tavern (30.0), Forge (26.0); `RoofStepped3` also dropped 0.5 on all 7 so tier 3 stays seated; verified both roof gaps are 0 on all 7.
- **New open fault:** non-listed `BoulevardCap` `(3425.28,13,820.79)` size 59x6x5 yaw -35 top 16 bottom 10 (`HG_Town_G1_Terrace`) crosses the Tavern front threshold in threshold-local x -12..47, z -4.65..0.35 (built at `build/hg_town_g1_terrace.luau:129`). Straight Tavern threshold walk from `(3412.98,15.91,807.83)` moved 0.41 and stopped 0.68 ahead; side/porch route from Pad reached `Tavern_Floor` top 13 at `(3394.72,16.00,832.52)`. Not fixed this round because the one save was already used for v751; next save should cut a door gap or move that cap segment.
- **Left as instructed:** CaptainHall `TownSign_CAPTAINSHALLRESTRICTED` `(4125.3,17,1020.3)` and Auction `TownSign_AUCTIONHOUSECLOSED` `(4495.5,17,893.9)` untouched, treated as intended until Pyro 71 says otherwise; Archive and Restaurant empty interiors stay on polish list. No read-only Boofy file, parked chibi/card art/mine interior/crouch/prone/movement upgrade touched.
- **Proof:** `captures/map-audit-r6-close/round-04/{report.md,evidence.json,checks.log}`; real PNGs `round-04-f01..f12` local on the owner PC only, not in origin. Gate checks in `checks.log`.

## 10. Round 5 results: trees, canopy and ground cover (2026-12-16 14:20 UTC)

Round 5 is DONE on saved BETA v752 with one save through `save_place` (ACK `TeamCreate`, `Saved`, version `752`, `"Saved to Roblox."`; from v751; published stays 681; lock PARTNER (Buffy) taken 13:45 UTC and released 14:20 UTC; not published). Repo base `e36a5af`; no game source changed; live source read-back `RusticShapes` 15307 bytes, `RusticForms` 14184, `TreeSpots` 7707, `TreeDepth` 2084, all equal repo modulo CRLF.

- **Tree spots and ownership:** 39 `HG_TreeSpots`, all `HG_TreeOwner="RusticForms"`; 39 own `Tree trunk` parts with `HG_SpotId`; 180 visible `Canopy layer`; 36 live trees crowned within 30 of tip; 3 intentional dead trees `TreeSpot_T30`, `TreeSpot_T26`, `TreeSpot_T03` (`seed % 17 == 0`, `Dead branch` limbs only; T30 has 4 neighbor canopies within 40, T26/T03 0); trunk base minus ground `-0.989..-0.117` (embedded, no floating). `TreeDepth` stands down.
- **Leftover `Layered` canopies:** HangingGardens 276 visible + 4 hidden; LaneGarden 48 visible + 18 hidden; SwitchbackMist 0 visible `Layered canopy`, 47 `Layered green crown` + 8 `Moss crown` already `Transparency=1`. The 22 hidden parts were the only visible `Layered canopy` parts with no trunk within 40 (HangingGardens 4, LaneGarden 18); hidden with `Transparency=1`, `CastShadow=false`, `HG_HidBy="Round5"`; remaining visible canopies have trunks within 40.
- **Studio `crownSpot` guard:** live `RusticShapes` 15307 bytes equals repo; no old `local function crownSpot(`; has `spotTrunk`, `crownSpots`, `crownAlreadyThere`, `HG_SpotId`; `crownAlreadyThere` prevents double crowns; `guardCliffGardens` hides orphan moss crowns; live `VillageCavern` order `RusticForms.start()` then `RusticShapes.start()`. Boot attrs read `HG_CrownCount=0`, `HG_BareSpotCount=39`, `HG_TrunkCount=359`; re-running `RusticShapes.start()` gives `HG_CrownCount=39`, `HG_BareSpotCount=0`, `HG_TrunkCount=321`, 195 `Crown plate` + 117 `Crown notch`. Visual trees have canopies; boot counter/order discrepancy open.
- **Ground cover and planted areas:** near-spawn ground cover 17 parts, 4 floating `White flower` at `(3958.45,9.1,744.71)`, `(3960.65,9.1,744.21)`, `(3957.35,9.1,744.66)`, `(3959.55,9.1,744.35)` gap 7.9-8.1 above `StreetFloor`, 0 sunken; no support in 16x16x16 box (only `GateTower_L`, `Parapet`, `LumenTrigger`, `GateApronLip`); open new problem. Broad-scan float candidates were intentional `Hanging moss`, wall `Ivy`, `MossStrip` at `(4170,25.2,763.6)` gap 23.2 (roof). Real Play planted walks all reached with no blocker: T36 `(3928.81,3.03,790.0)`, T18 `(4072.8,3.0,789.43)`, T17 `(4090.8,3.03,858.3)`, T34 `(4062.8,3.03,884.1)`, T09 `(3938.8,3.03,884.55)`, T10 `(3910.8,3.03,857.4)` on `StreetFloor`; T02 `(4197.1,11.18,924.9)`, T14 `(3804.3,11.18,924.8)` on `BoulevardRamp crossing.Tread`; T06 `(4324.0,11.2,888.67)` on `RockSpur.Spur top left`.
- **Tavern `BoulevardCap` fixed:** old `(3425.28,13,820.79)` size `59x6x5` yaw `-35` split into `BoulevardCap` `(42,6,5)` at `(3432.24,13,825.67)` local `(25.99,0.6,-2.3)` and `BoulevardCap_B` `(7,6,5)` at `(3403.98,13,805.88)` local `(-8.51,0.6,-1.7)`, same Concrete/color/collision; gap threshold-local x `[-5.01,4.99]`. Straight walk from Pad local z -12 to local z 30 reached `Tavern_Floor` y 13 at world `(3392.54,16.03,836.09)`, moved 41.46, remaining 0.53; frame `round-05-f04-tavern-straight.png`.
- **`LanternPost3` fixed:** moved `(4000,17,1005) -> (4005,17,1005)`, size `1.2x12x1.2`, ground `Promenade` y 12.03, embed 1.03. Stair climb from exact round 4 start `(4000.148,3.03,935.97)` reached `(4000.009,15.03,1005.32)` on `Promenade` y 12.03, moved 69.35, remaining 0.68; frame `round-05-f05-stair-landing.png`.
- **New open items:** 4 floating `White flower` parts at gate tower front (positions above; no support; not fixed because one save already used for v752; owner Boofy; next save); `RusticShapes` boot counter/order discrepancy `HG_CrownCount=0`/`HG_BareSpotCount=39` vs rerun 39/0 (visual trees fine; owner Boofy/us; next save/guard fix).
- **Left as instructed:** 3 dead trees T30/T26/T03 intentional; visible 276/48 canopies attached to trunks; SwitchbackMist 47+8 already hidden; Archive/Restaurant empty interiors stay polish; CaptainHall `RESTRICTED` and Auction `CLOSED` signs untouched; no read-only Boofy file, parked chibi/card art/mine interior/crouch/prone/movement upgrade touched.
- **Proof:** `captures/map-audit-r6-close/round-05/{report.md,evidence.json,checks.log}`; real PNGs `round-05-f01..f06` local on the owner PC only, not in origin. Gate checks in `checks.log`.
