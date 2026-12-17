# NPC audit - pass 1 on the restored v794 baseline (2026-12-17, BUCK)

**Status: TEST ONLY - 0 Studio Play frames, 0 rounds marked done.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Fix commit `28ffe30f` on `origin/main` base `99b0e966`
(v794 restore plus Lost Meridian lock-marker cleanup); close-out commit on top of `28ffe30f`.
Research is in `docs/NPC-RESEARCH.md` (rewritten for the fresh v794 start; the 13 classic clothing
ids were checked live on 2026-12-17).

## Why this pass restarted from v794

Master's order: BETA and repo main are a complete restore of saved version v794 (`cdca180f`, docs
`7ee64fc4`). Every post-v794 NPC, lighting, pickaxe, map, movement and card-look change was
overwritten by that restore, so no earlier pass work is assumed here. The old pre-restore pass 1
notes (`b12bcfc7`) are historical only; `docs/NPC-AUDIT.md` now points here at the top.

## Inventory (every NPC in the BETA play path)

| # | Person / model | Role | Builder | Own talk line | Classic shirt + pants (asset ids) |
| --- | --- | --- | --- | --- | --- |
| 1 | Marlow (`Person_shopkeeper`) | shop / merchant | `TownFolk` -> `People.build` | "Tools, lanterns and a fair price in Shards." | 6728405745 + 11199196921 |
| 2 | Ida (`Person_queue_one`) | Cutting House queue | same | "The Cutting House opens early. I queue early." | 80479989846578 + 6185594263 |
| 3 | Nell (`Person_queue_two`) | Cutting House queue | same | "One lantern and a handful of Glimmer." | 15731673609 + 11199196921 |
| 4 | Sedge (`Person_well_keeper`) | Deep Well keeper | same | "Lumen opens the Deep Well." / "Girls come out and stand beside you." | 12814588593 + 4128128295 |
| 5 | Bram (`Person_smith`) | forge / smith | same | "Cut your cores at the bench. I take the rest." | 987696890 + 6185594263 |
| 6 | Toby (`Person_walker_one`) | walker (loop 4100..4140 x 770..800) | same | "Fine day in Wellmouth. Dry, for once." | 23784268 + 5346881935 |
| 7 | Rowe (`Person_walker_two`) | walker (loop 4000..4060 x 782..806) | same | "The falls are loud over Wellmouth today." | 6714776044 + 4128128295 |
| 8 | Pip (`Person_sweeper`) | sweeper | same | "Somebody keeps this Wellmouth street clean. Me." | 121992352935793 + 5346881935 |
| 9 | Ottilie (`Person_sitter`) | watcher / sitter (stands on spot, no stool) | same | "Good spot to watch the Deep Well." | 112878033548602 + 5346881935 |
| 10 | Mica Vale (`Girl_miner`) | hidden Deep Well card girl | `DeepWell.buildGirl` -> `People.build` | hidden card line ("miner" look) | 23784268 + 6185594263 |
| 11 | Pippa Posy (`Girl_fighter`) | hidden Deep Well card girl | same | hidden card line ("fighter" look) | 6714776044 + 4128128295 |

Other NPC-facing systems checked:

| File | Fault on v794 | Pass 1 fix |
| --- | --- | --- |
| `People.luau` | Built R15, R15 animation ids/`LoadAnimation`, welded hair/hat/apron/props/stool/gem, `NameBoard`/`BubbleBoard`, humanoid name/health display, static legs | Stock blocky R6 through `CreateHumanoidModelFromDescription(..., Enum.HumanoidRigType.R6)`, stock scale, public classic `Shirt`/`Pants` ids, no part/weld/board/prop, `DisplayDistanceType.None` + name/health distances 0, R6 face on stock Head, R6 joint `C0` only idle sway/head yaw/body turn/walk gait, robust `place` using stock `Left Leg`/`Right Leg` |
| `TownFolk.luau` | 7 models bunched in one portal box, Ida/Nell 4.0 studs apart, Bram on the lane; no classic clothing; blind `floorAt(...) or 0`; `findSpot` fell back to start coordinates | 9 rows with classic ids and de-bunched coords/faces (7 standers >= 10 studs apart; closest Marlow-Ottilie 14.9; Ida-Nell 18.0); walkers clear of standers; `floorAt` `RespectCanCollide`, finite/NaN guards; `findSpot` returns `nil, nil`; start skips a person with no floor or no clear spot; no blind `y = 0` fallback |
| `NpcTalk.luau` | Prompt showed person name (`ObjectText`), box sent raw model name (`Person_shopkeeper`), hidden `Girl_`/`DeepWellGirls` got prompts, manual close left server `last[player]` set, generic role line, unnormalized/old prompt, wrong-class remote not replaced | Generic `PROMPT = "Villager"` in `ObjectText`; real name from `PersonName`/DisplayName/cleaned model name sent only through `FireClient` after talk; skips `Girl_` and `DeepWellGirls`; own TownFolk line via `PersonLine`/`customLinesFor`; `closed` clears `last[player]`; existing `HG_TalkPrompt` normalized (`Talk`, hold 0, reach 10, no LOS, E, enabled); wrong-class `HG_Talk` remote replaced |
| `TownDresser.luau` | Old R15 welded sash, held props (`buildProp`), paint and facing loop on top of People | Clean no-op boot hook; starts once after folder check, counts people, prints `no welded parts added` |
| `CastRigs.luau` | Old worker-prop builder looked for R15 hands and welded fake tool parts with `WorkShoulder` | Retired R6-safe no-op; prints `[Cast] 0 rigs built: stock R6 folk carry no welded tools`, builds no folder/part/weld, returns 0 |
| `WorldMotionClient.luau` | Client cast collected R6 People models and wrote joint `.Transform` (including shoulders) | Skips People (`PersonId` / `HG_TalkDressed`), reads joint `C0` bases and writes only `joint.C0`, no `.Transform` |
| `DeepWell.luau` | `buildGirl` welded a chest gem with R15 `UpperTorso` reference | Girls use `People.build` stock R6 with classic Miner/Tunic ids, no gem/UpperTorso weld; `Girl_` name and `GirlName` attribute kept for hidden card code |
| `TalkBox.luau` | Manual close hid locally but did not notify the server, so next E press hit the second-press close branch; a humanoid appearing after opening was frozen without its walk speed saved | `hide()` sends `FireServer("closed")` on `HG_Talk` inside `pcall` with a function check; late-arriving humanoid's `WalkSpeed` is saved in `watch()` and restored on hide |
| `Guidance.luau` (BETA) | Quest prompts on Marlow/Sedge/Bram revealed their names | All three quest-giver prompt labels changed to `"Villager"`; map Guidance copy already had `"Villager"` and stays as is; quest accept flow unchanged |

Not changed / open for later passes:
- `projects/hidden-gems/src/server/RegionNPCs.luau` (legacy map-only abyss region NPCs, not in the
  BETA play path) still has old part-built welded models and speech bubbles; queued for pass 2.
- Buying gear remains the existing SHOP HUD / FieldBag path (Boofy read-only files untouched);
  Marlow's dialog hook is his own short lines only, recorded as a pass 2 question.
- Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched. No new `.luau`
  files added in BETA or map.

## Placement (de-bunched)

| Person | New (x, z) | Face target | Note |
| --- | --- | --- | --- |
| Marlow | 4232, 791 | 4200, 791 (plaza path) | stays by stall/plaza, faces path |
| Ida | 4200, 790 | 4232, 795 (Cutting House side) | 18.0 from Nell |
| Nell | 4200, 808 | 4232, 798 | 18.0 from Ida |
| Sedge | 4188, 776 | 4195, 782 (well) | faces well |
| Bram | 4170, 785 | 4148, 764 (forge) | off the old lane cluster, faces forge |
| Toby (walk) | 4100, 800 start | waypoints 4100..4140 x 770..800 | loop clear of standers |
| Rowe (walk) | 4000, 800 start | waypoints 4000..4060 x 782..806 | loop clear of standers |
| Pip | 4176, 812 | 4140, 800 | 24.3 from Nell |
| Ottilie | 4218, 786 | 4240, 800 (Deep Well) | faces portal, 14.9 from Marlow |
| Mica Vale (hidden) | portal + (-9, 7) | spot + (0, 0, 10) | hidden, no prompt |
| Pippa Posy (hidden) | portal + (9, 7) | spot + (0, 0, 10) | hidden, no prompt |

Seven standers are all >= 10 studs apart in the focused placement test; walker loop points are
>= 10 studs from every stander. `findSpot` still checks a 2.4 x 4.2 x 2.4 footprint with
CanCollide/visible part exclusion and now refuses to place blind when no clear spot/floor exists.

## 20 fresh rounds (each test failed first on old v794 source)

Initial fail-first command on the unmodified v794 source:
`for n in $(seq -w 1 20); do python -m unittest scripts.test.test_npc_pass1_round$n; done`
-> every round returned `rc=1` with `FAILED (failures=1)` (20/20 failed first).
After the source fixes: all 20 tests together -> `Ran 20 tests in ... OK`.

| Round | Test file | Fault on old v794 | Real fix |
| --- | --- | --- | --- |
| 1 | `test_npc_pass1_round01.py` | `People.luau` built `HumanoidRigType.R15` and TownFolk prints said R15 | Stock `Enum.HumanoidRigType.R6` builder; TownFolk prints `rig R6` |
| 2 | `test_npc_pass1_round02.py` | `NameBoard`, `BubbleBoard`, name/health display, welded parts existed | Removed all boards/boards text and weld builders; humanoid `NameDisplayDistance = 0`, `HealthDisplayDistance = 0`, `DisplayDistanceType = None` |
| 3 | `test_npc_pass1_round03.py` | TownFolk had no classic `shirtId`/`pantsId` on all 9 folk; People did not set `desc.Shirt`/`desc.Pants` | Added 9 verified classic shirt/pants pairs; `desc.Shirt = math.floor(cfg.shirtId)` and `desc.Pants = math.floor(cfg.pantsId)` |
| 4 | `test_npc_pass1_round04.py` | DeepWell welded a chest gem with `UpperTorso`; no classic ids on girls | DeepWell `GIRL_LOOK` ids -> `People.build`; no gem/UpperTorso weld; map copy mirrored |
| 5 | `test_npc_pass1_round05.py` | TownDresser welded old R15 sash/props and ran paint/facing loops | Clean no-op boot hook with `started` guard and no welded parts |
| 6 | `test_npc_pass1_round06.py` | CastRigs still contained dead R15 tool builder/folder/parts | Retired no-op; prints 0 rigs/no welded tools, returns 0; no folder/part/weld |
| 7 | `test_npc_pass1_round07.py` | 9 folk bunched (Ida/Nell 4 studs apart; 7 in one portal box); no face targets | De-bunched coords/faces; 7 standers >= 10 studs apart; walkers >= 10 from standers |
| 8 | `test_npc_pass1_round08.py` | TownFolk `floorAt` lacked finite guards and `findSpot` returned start coords; start used `or 0` | `RespectCanCollide = true`; finite/NaN guards in `floorAt`/`clearAt`; `findSpot` returns `nil, nil`; start skips missing floor/spot; no `or 0` |
| 9 | `test_npc_pass1_round09.py` | `People.place` used R15/torso assumptions without leg-foot or finite/ray guards | Place uses `"Left Leg"`/`"Right Leg"`, `IsA("BasePart")`, finite `fx/fy`, ray guard `abs(hitY - fy) <= 4`, `RespectCanCollide = true`; headless root Y=8 on floor Y=5 |
| 10 | `test_npc_pass1_round10.py` | Idle used `LoadAnimation`/R15 animation ids and `.Transform` writes | `animateIdle` drives head/shoulders/hips through `joint.C0` only; no `LoadAnimation`/`.Transform` |
| 11 | `test_npc_pass1_round11.py` | `walkLoop` accepted bad waypoints/speeds and used R15 gait | Guard `if type(waypoints) ~= "table" or #waypoints < 2 then`; duplicate first-two refusal warn; `safeWalkSpeed`; `animateWalk` via `joint.C0` only |
| 12 | `test_npc_pass1_round12.py` | Prompt `ObjectText` was the person name; open sent raw `model.Name` | `PROMPT = "Villager"`; `local displayName = nameFor(model)`; `remote:FireClient(player, displayName, lines)`; `PersonName` attribute read |
| 13 | `test_npc_pass1_round13.py` | Hidden `Girl_` models in `DeepWellGirls` got talk prompts | `isPerson` skips `string.sub(model.Name, 1, 5) == "Girl_"` and `parent.Name == "DeepWellGirls"` |
| 14 | `test_npc_pass1_round14.py` | Manual TalkBox close did not notify server; next E press closed instead of reopening | Q15. `TalkBox` has `local remote = nil` before `hide()`, hide calls `remote:FireServer("closed")` inside `pcall(function()`; NpcTalk `OnServerEvent(function(player, action)` with `if action == "closed" then last[player] = nil` |
| 15 | `test_npc_pass1_round15.py` | Humanoid appearing after box opened was frozen because walk speed not saved | `watch()` captures late `hum` with `if hum and not savedHumanoid then` and `savedWalk = hum.WalkSpeed`; restored on hide |
| 16 | `test_npc_pass1_round16.py` | Guidance quest prompts used `"Marlow"`, `"Sedge"`, `"Bram"` instead of generic label | All three labels `"Villager"`; BETA and map prompt tests both pass |
| 17 | `test_npc_pass1_round17.py` | `WorldMotionClient` wrote joint `.Transform` on People | Skips `PersonId` People, stores `C0` bases, writes `c.joint.C0 = c.base * CFrame.Angles(s * c.cfg.amp, 0, 0)` only; no `.Transform` |
| 18 | `test_npc_pass1_round18.py` | NpcTalk used only role fallback lines instead of each person's line | Reads `PersonLine` attribute, `customLinesFor(model)`, falls back to `NpcTalk.linesFor(model.Name, model)` |
| 19 | `test_npc_pass1_round19.py` | Existing `HG_TalkPrompt` was not normalized for E/tap reliability | Existing prompt is normalized: `ActionText = "Talk"`, `HoldDuration = 0`, `MaxActivationDistance = NpcTalk.REACH` (10), `RequiresLineOfSight = false`, `KeyboardKeyCode = Enum.KeyCode.E`, `Enabled = true` |
| 20 | `test_npc_pass1_round20.py` | A wrong-class `HG_Talk` remote in ReplicatedStorage was not replaced | `if remote and not remote:IsA("RemoteEvent") then remote:Destroy()` then creates a real `RemoteEvent`; wrong-class prompt/old `HG_LastLine` guarded too |

Harness notes (not source weakening): after the first post-fix run, 18/20 passed. Round 9's test
asserted the string `math.huge` inside the `place` function slice, but the source keeps its
`math.huge` check in the shared `finite()` helper; the test was corrected to assert the real
`finite(fx)`/`finite(fy)` calls and ray bound instead. Round 11's headless shim had no global
`warn` function when `walkLoop` calls its duplicate-waypoint refusal warning; `warn` was added to
the Luau test shim. Both rounds then passed. No source assertion was removed or skipped.

## Checks run

- All 20 new round tests: `python -m unittest scripts.test.test_npc_pass1_round01 ... round20`
  -> `Ran 20 tests in 0.696s`, `OK`.
- Related existing focused tests (`test_talk_box`, `test_one_play_driver`, `test_locomotion_owner`,
  `test_light_mood`, `test_light_pass2_round19`, `test_all_luau_parse`) -> `Ran 59 tests`, `OK
  (skipped=43)`; the skipped tests are the suite-wide `superseded by complete v794 restore`
  skips, not new failures.
- Old map/NPC pins (`test_map_pass10_round10`, `pass13_round1`, `pass17_round14`,
  `pass20_round10`, `pass11_round19`, `pass11_carry_round19`, `pass12_repo_round12`,
  `pass19_round5`) -> `Ran 18 tests`, `OK (skipped=18)`; left skipped as recorded by the restore.
- Luau parse: all 17 changed BETA/map `.luau` files load cleanly through `.tools/luau.exe`
  `loadstring` (`parsed=17 ok=17 fail=0`) - this is a syntax parse only. `test_all_luau_parse`
  skipped 3 tests because `luau-analyze`/`luau-lsp` is not installed on this VM.
- BETA/map copy parity: `People`, `TownFolk`, `NpcTalk`, `TownDresser`, `CastRigs`, `DeepWell`,
  `TalkBox`, `WorldMotionClient` are byte-identical (`cmp` OK). Guidance BETA and map both have 3
  `"Villager"` prompt labels (map branch layout kept as-is).
- No `HumanoidRigType.R15`, `Right Shoulder.Transform`, or `LoadAnimation` in changed files.
- `python scripts/proof_ledger.py --check`: clean; `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 1094 rows`
  (includes the 20 new `npc pass 1 v794` `TEST ONLY` rows and 0 new `PLAY FRAME` rows).
- `python scripts/maintain.py --ack-source --write --tests 3817` then
  `python scripts/maintain.py --check --tests 3817`: `maintain: 3817 tests; progress feed, docs and links are consistent`;
  `test_count_mirror` 2 OK; README and progress feed mirror **3817 tests**.
- Full suite (close-out run): `python -m unittest discover -s scripts/test -p 'test_*.py'` -> `Ran 3817 tests in 72.278s`, `OK (skipped=1783)`. No failures or errors. The skipped tests are the recorded `superseded by complete v794 restore` / environment skips, not new NPC skips.

## Files changed (fix commit 28ffe30f)

BETA: `src/server/People.luau`, `TownFolk.luau`, `NpcTalk.luau`, `TownDresser.luau`,
`CastRigs.luau`, `DeepWell.luau`, `Guidance.luau`; `src/client/TalkBox.luau`,
`WorldMotionClient.luau`.
Map copies: `projects/hidden-gems/Server/{People,TownFolk,NpcTalk,TownDresser,CastRigs,DeepWell}.luau`
and `projects/hidden-gems/Client/{TalkBox,WorldMotionClient}.luau` byte-identical.
Tests/helper/research: `scripts/test/npc_v794_helpers.py`,
`scripts/test/test_npc_pass1_round01.py` ... `round20.py`, `docs/NPC-RESEARCH.md`.
No `SAVE-LOCK.md` edit; no Boofy read-only file edit; no protected R6 file edit; no save; no
publish; no Studio Play frames.

## Merged with origin/main (card pass 1, map round 13, pickaxe feel pass 1, world audit pass 1, TEST ONLY)

`origin/main` moved while pass 1 closed: first by 20 commits (card pass 1 rounds 1-14, map audit
round 13, progress guardian sweep), then by 5 more (card pass 1 rounds 15-19), then by 27 more
(pickaxe feel pass 1 rounds 1-20, card pass 1 round 20, progress guardian sweep 2), then by 16
more (world audit pass 1 rounds 1-20 and the guardian merge of NPC pass 1 v794 commit `28ffe30f`
via `bdc4f8aa`). Merges `19dec018`, `d26bc5bd`, `248d62eb` and `1272d084` combined the lanes:
card, pickaxe feel, world audit and NPC source/tests/docs are all present; conflicts in
`BOARD-BUFFY.md`, `docs/BUCK-HANDOFF.md`, `docs/WHERE-WE-ARE.md`, `README.md`,
`docs/PROOF-LEDGER.md` and `projects/hidden-gems/progress.json` were resolved by keeping every
lane's additive blocks in full (all 20 NPC rows, 20 pickaxe feel rows, world audit rows and card
rows remain; ledger check now has 1142 TEST ONLY rows). `BOARD-BUFFY.md` kept all 1177
headings. Final sync commit on top carries the **3933**-test mirror. The shared NPC Luau helper
now raises `unittest.SkipTest` when no `.tools`/PATH Luau binary exists, so clean checkouts skip
the 13 headless shims instead of erroring (as the world audit run saw); with the local binary
all 20 NPC tests still run and pass.

Merged-tree checks after the sync:

- `python scripts/maintain.py --ack-source --write --tests 3933` then `--check --tests 3933`:
  `maintain: 3933 tests; progress feed, docs and links are consistent`; `test_count_mirror` 2 OK.
- `python scripts/proof_ledger.py --check`: 0 PLAY FRAME, 4 PC ONLY, 1142 TEST ONLY (includes
  the 20 new NPC rows, 20 pickaxe feel rows, world audit rows and card rows).
- Merged full suite: `Ran 3933 tests in 75.331s`, `FAILED (failures=7, skipped=1783)`. All
  seven remaining failures are outside the NPC lane, card pass pinned tests unchanged from
  `origin/main`: `test_card_pass1_round03.test_name_is_drawn_in_the_title_bar_never_cut`,
  `test_card_pass1_round09.test_stat_label_uses_stat_rect_and_bond_format`,
  `test_card_pass1_round10.test_both_veil_lines_sit_centred_inside_the_art_window`,
  `test_card_pass1_round13.test_billboard_scale_comes_from_the_card_ratio`,
  `test_card_pass1_round20.test_clients_only_use_cardart_sizes_and_old_numbers_are_gone`,
  `test_card_pass1_round20.test_final_constants_and_map_parity` (HudLayout read-only pin), and
  `test_card_plate.TheType.test_the_smallest_label_is_12`. No NPC/People/TownFolk/NpcTalk/
  TalkBox/WorldMotionClient/Guidance, pickaxe-feel or world-audit test failed. The card lane owns
  those source/test pins; this lane did not edit them.
- The NPC-only 20 round tests still pass, map copies are byte-identical, and all pass 1 rows stay
  TEST ONLY with 0 Studio Play frames.

## What still needs Studio Play (0 Play frames used)

Studio was not opened or driven this pass: the bridge `/health` answered with 0 Studio windows,
and Play work belongs to the Studio queue/other chats; `SAVE-LOCK.md` stayed read only. When
Studio is free on TahaLaptop:

1. Open the BETA place (current synced `projects/hidden-gems-beta` source), start Play (F5), watch
   Output from boot. Do not save or publish.
2. Boot prints: 9 folk built on stock R6 (each line ends `rig R6`), 9 people have a `Talk` prompt
   with 3 lines at most, CastRigs `0 rigs built: stock R6 folk carry no welded tools`,
   WorldMotionClient NPC work loops 0, TownDresser `no welded parts added`; no errors from
   People/TownFolk/NpcTalk/TalkBox/WorldMotionClient/CastRigs/DeepWell.
3. Capture wide spawn/plaza and folk-spacing frames: 9 stock blocky R6 people with flat classic
   shirts/pants, no name/health text over heads, no boards, no welded hair/hat/apron/props/stool/
   gem, no R15 limbs. Verify 7 standers have clear walking room (>= 10 studs between them), face
   paths/landmarks, and walkers loop clear of standers.
4. Approach all 9 townspersons: prompt reads `Talk` / `Villager` (never a name); E/tap opens the
   box and shows the real name only after opening; short role-correct lines; close via X/outside/
   More; E again reopens fresh; quick second E closes with empty lines; 12 s auto close still
   works. Verify hidden Deep Well girls get no prompt near their spots.
5. Stand near each stander and walk past: verify subtle R6 shoulder sway, head/body turn toward
   the player and return to home facing; walkers swing hips/shoulders through `C0` and loop
   without sliding or freezing; Output clean of right-shoulder/Transform errors.
6. Capture Guidance quest prompts near Marlow/Sedge/Bram showing generic `Villager` while quest
   accept still works; verify HUD SHOP/FieldBag still opens/buys and Marlow talk gives his line
   only; confirm zero Output errors after 2 minutes of walking/talking.
7. Save frames under a fresh v794 folder (not old `captures/npc-pass1/` captions) only after Studio
   is free; mark ledger rows `PLAY FRAME <path>` only when real frames exist. Keep all rows
   `TEST ONLY` until then.

Pass 2 candidates (not done here): legacy map `RegionNPCs` abyss models/speech bubbles, Marlow
shop-dialog hook question, any Play-proven look/spacing adjustments from real frames.
