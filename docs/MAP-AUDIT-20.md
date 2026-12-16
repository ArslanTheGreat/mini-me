# MAP-AUDIT-20 - evidence base for rounds 1 to 20

**R6-close pass:** the mandatory 20-round whole-map audit that starts after the R6 milestone closes
is planned in `docs/MAP-AUDIT-R6-CLOSE.md`. It is NOT STARTED until all 10 final-session rows pass;
this file stays the evidence base for the initial pass.

Built 2026-12-15 22:50 UTC from repo records only; updated 2026-12-16 01:05 UTC with the repo-desk
check after round 2. No Studio read, no Play run and no game code. The rule, round format and fix
order are in `docs/MAP-AUDIT-LOOP.md`. This page gives the rounds the real inputs the repo holds and
marks what the repo cannot show.

## 1. Scope

**Boofy's split answer (22:32 UTC, `SAVE-LOCK.md`).** Boofy adopted the rule as permanent on his
side. He logs rounds on `BOARD-BOOFY.md` as `map audit round N of 20` with the same four parts.

| owner | areas |
| --- | --- |
| **Boofy's map work - read-only to us** | map structure, terrain and geometry; the town (buildings, streets, plaza, interiors, ceilings); trees and ground cover; props, lights and signs; the pit, the mine, the seams and the ore nodes; the travel doors and their prompts; placement, clipping, collision and navigation of all of those. His reports list positions and numbers, never "looks fine". Anything wrong on his side goes on `BOARD-BOOFY.md`; we do not edit his files. |
| **Ours to touch** | our scripts and the look of what our scripts draw: HUD and panels, cards, wind, footsteps and FootDust, stamina, the pickaxe, the ultimates and the movement upgrade. Repo-desk work is the log, tests, docs and evidence on this side. |
| **Shared checks, both sides write their own result** | clean Play, no script errors on boot, `ShopRemotes` present, all main buttons open and close, ten breaks give about 3 cores with no old core toast, the bag wallet matches the HUD, and one phone frame at 720x1280. |

Fix order inside every cycle is the rule in `docs/STANDING-RULES.md`: critical bugs, then
gameplay/navigation, visual quality, performance, polish. A visual fix never wins over a broken
function. Each Boofy round changes something in the place or says why nothing needed to change.

**Read-only list from Boofy (20:32 UTC, `SAVE-LOCK.md`).** Never push or edit these 13:
`HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`,
`HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`. `HudLayout` and `Shop` are
synced into `src` but stay read-only. `FootDust` is ours alone per Boofy (20:32 and 21:34), not
read-only; `c5469fa` moved it out of the place-only table in `docs/SAVE-SAFETY.md` and
`scripts/test/test_save_safety.py`, and that guard passes. `FieldBag.luau:171`
(the SHOP price row and Glimmer gate) is Boofy's fix.

**Parked - do not touch or audit as faults.** `mine-parked` and `chibis-parked`: the chibis, all
card art and the mine (riser, floating parts, rock skirt, seams, cave light, deep halls) wait for
the owner's word. Boofy's 22:32 note also says crouch, prone and the movement upgrade are not
audited as faults and are never turned on by an audit. The latest push `7e721656` carries the
movement upgrade, the C stance key and the real R6 avatar; round 1 records that fact and switches
nothing. The mine floor near the seams is a known parked fault and stays untouched.

## 2. Evidence sources

| source | what it tells us about the map |
| --- | --- |
| `SAVE-LOCK.md` | Boofy's 22:32 UTC split answer and shared checks; 20:32 UTC read-only list, `FootDust` ownership and runtime travel doors; 18:02 UTC map sweep rules and v678 totals. Lock is `HOLDER: nobody`; BETA saved v683, published v681. |
| `BOARD-BUFFY.md`, `BOARD-BOOFY.md` | the permanent audit rule, the proposed split, previous map sweep verdicts and every dated round heading. Boofy's answers are in `SAVE-LOCK.md`, not in `BOARD-BOOFY.md` (our outbound board). |
| `docs/PLACE-CONTRACT.md`, `scripts/test/test_place_contract.py` | 18 locked map/game rows with agreed numbers, code lines and evidence; the evidence table names the place version or says no capture exists. |
| `docs/SAVE-ACKS.md`, `docs/day/2026-12-15.md`, `docs/WHERE-WE-ARE.md`, `plans/STATE-2026-12-14.md` | v683 and v678 save records, map sweep counts, runtime doors, open gaps, known reds and the last repo/place script count (133 of 135). |
| `docs/TREE-CANOPY-FAULT.md`, `scripts/test/test_tree_canopy.py`, `scripts/tree_canopy_check.py` | the tree canopy fault, 39 tree spots, code fixes `a2198d5` and `3b69dc1`, the studio `crownSpot` caveat, and the Play part-export check. |
| `docs/W02-W03-INVENTORY.md` | 2026-12-12 read-only survey of Hollow Lanterns W02 and Lost Meridian W03: parts, lights, scripts, spawns and seven broken-on-sight items. |
| `captures/p122/`, `captures/p125/`, `captures/p141/` | BETA/W02/W03 audits and photos, W02-W03 survey, and rift door read (`captures/p141/RIFT.md`). |
| `captures/p143/`, `captures/p144/`, `captures/p145/`, `captures/p152/`, `captures/p153/` | reconstructed capture notes for saves/leftovers, ore play and node/creature numbers; these files exist in the repo. |
| `plans/MAP-SWEEP-BETA.md`, `plans/GEOMETRY-SWEEP.md` | map sweep ownership and rules, v678 removal totals, old `Workspace.Props` read, and four finder categories. `scripts/geometry_sweep.py` is not in the repo; the plan only names it. |
| `captures/snapshots/beta-v393.rbxl`, `captures/snapshots/beta-v394.rbxl` | the only place snapshots in the repo, both from 12 Dec. There is no current BETA snapshot, `parts.json` or v670/v678/v683 backup here, and no v678 dump to re-check the removals. |
| `docs/OPEN-LOOSE-ENDS.md`, `scripts/test/test_parked_items.py` | the loose-ends sweep and the guard that keeps parked words out of NOW/NEXT. |
| `docs/SAVE-SAFETY.md`, `scripts/test/test_save_safety.py` | read-only and place-only script rules, backup gate, and the `FootDust` ownership fix from `c5469fa`. |
| `docs/MAP-AUDIT-LOOP.md`, `docs/STANDING-RULES.md`, `scripts/test/test_map_audit_loop.py` | audit rule, four-part round format, priority order and queue item type. |
| `docs/CARD-UI-RULES.md`, `docs/PICKAXE-SWING-BLOCKER.md`, `docs/WEEK-2026-12-07.md` | card measurements and current UI gaps; pickaxe arm fault; corrected capture references. |
| `docs/VERSION-HISTORY.md`, `scripts/place_snapshot.py`, `scripts/place_scripts.py` | safe-version rule and repo tools to compare scripts and parts. |

**What the repo cannot show.** No live Studio or Play read; no current part dump; no v678 or v683
before/after pictures; no draw-call or triangle numbers; no v635 movement snapshot
(`baseline/movement-v635` holds only `README.md`); no second sweep or delete from our side.

## 3. Round log

One heading per round on `BOARD-BUFFY.md`; Boofy logs his own rounds on `BOARD-BOOFY.md`. Round 1
ran 2026-12-15 22:58 UTC; later rounds fill as they run.

| round | Roasted | Fixed | Verified | New problems |
| --- | --- | --- | --- | --- |
| 1 | R6 pickaxe arm frozen while attributes and C0 read back moved (fixed `1ef6947`); `FootDust` wrongly listed as Boofy place-only, `test_save_safety` red; cards still 9 px rarity word and one gold frame (`CardArt` / read-only `HudLayout`); W02/W03 faults and parked mine floor unchanged | `MoveFeel` no longer resets `Right Shoulder.C0` while idle or carrying a tool; `PickaxeSwing` writes R6 shoulder `Transform` in `BindToRenderStep` at `Character + 10` after the Animator; `FootDust` moved out of Boofy place-only table and guard | `test_save_safety` 14, `test_pickaxe_grip_swing` 6, `test_pickaxe_combo` 5, `test_movement_upgrade` 7, `test_one_play_driver` 10, `test_bare_hands` 4, `test_map_audit_loop` 9 pass; Luau parse 0 syntax errors; no Studio/Play proof here | none from these edits; local chat to clip visible chop and R6 avatar; round 2 inspects card label size and frame colour plus missing map evidence |
| 2 | G key double-owned by QualityClient and GearPanel; Q double-owned by ToolInput, card rotation and TakePrompt; LOW quality never restored part shadows, flipped originally disabled lights and stopped at 4,000 parts; VillageReveal delayed hides could close a newer toast; corrupted middle dots in RushHud, VillageReveal, CardArt, Claim, GirlCards and Pickaxe comments; fixed-width phone panels and read-only card/Boofy map faults remain open | GearPanel moved to K and both key handlers ignore focused text boxes; ToolInput HG_Use keeps right click and ButtonY only; QualityClient snapshots and restores exact light/shadow state, handles new parts/lights while LOW and restores on HIGH/player removal; VillageReveal hides use a toast token and cancel old fades; mojibake replaced with ASCII dashes; new `test_round2_audit.py` guards the rules | test_round2_audit 5, test_stance_pose 5, test_c_stance_key 5, test_climb_crouch 11, test_finish_repair 5, test_deploy_nonascii 3, test_lighting_writers 10, test_bare_hands 4, test_first_two_minutes_audit 7, test_ultimate 12, test_card_pictures 18, test_card_plate 19 pass; Luau parse 140 files 0 syntax errors; known baseline reds test_ui_contract and test_module_contract; no Studio/Play proof | Q still overlaps party rotation and TakePrompt; fixed-width phone panels and read-only card frame/label remain; round 3 inspects phone-width panels and remaining round 1 findings |
| 3 | Q still rotated the party in GirlCardsClient while the world TakePrompt used Q; GearPanel, DeepWellClient, RushHud, PickaxeJuiceClient, QualityClient and VillageReveal had fixed panel widths of 352/600/566/520/320 px that overran a 320 px phone or touched its edges; GearPanel tabs, FIT and bottom buttons were 22-34 px high and DeepWell tab/gear buttons were 34-40 px; DeepWell result card overlapped its GEAR button and skip label and summary foot had full-card label sizes; card toasts and banners had no text truncation or wrapping | GirlCardsClient party rotation moved from Q to R with a focused-textbox guard, leaving Q to PhysicalMining TakePrompt; GearPanel clamps to min(352, screen-24) with 44 px tabs, FIT and bottom buttons and dynamic row/tab layout; QualityClient and VillageReveal clamp to min(320, screen-24); RushHud lines clamp to min(566/430, screen-24) with truncation and it, PickaxeJuiceClient banner and all six panels relayout on viewport changes; DeepWellClient reflows banner, pull buttons, cards and toast to the screen, raises tap targets to 44 px and fixes the result-card overlap and label sizes; new scripts/test/test_round3_audit.py guards key ownership and viewport clamps; no Boofy read-only files touched | test_round3_audit 5 pass, test_round2_audit 5 pass, test_c_stance_key 5 pass, test_all_luau_parse 140 files 0 syntax errors; test_ui_contract still only fails on the known read-only HudButtons 11 px row; no Studio or Play visual proof here | DeepWell card reflow and the new 410 px GearPanel need a Play look at 320x568; SprintBar still uses 11 px text and the card skip connection still leaks; round 4 inspects SprintBar text size and the reveal skip leak |
| 4 | SprintBar drew its seconds label with HudLayout.Font at 11 px against the 12 px UI contract floor and a 34 px label width; the GirlCardsClient full-screen reveal created a local skip InputBegan handler that only disconnected itself, so every auto-ended or skipped reveal could leave a stray handler behind, and the reveal skip ignored nothing while a text box was focused; the UI contract font check only scanned BagClient and HudButtons | SprintBar CONFIG.textSize raised from HudLayout.Font (11) to 14 px, label widened from 34 to 44 px and height 16 to 18 px; GirlCardsClient keeps skipConn beside cinemaConn, disconnects and clears it in endReveal and before a new reveal, and ignores skip input while a text box is focused; test_ui_contract font-size check now includes SprintBar and test_stamina checks the new size and width; new scripts/test/test_round4_audit.py guards both fixes; no Boofy read-only files touched | test_round4_audit 3 pass, test_stamina 16 pass (1 skipped), test_c_stance_key 5 pass, test_round3_audit 5 pass, test_all_luau_parse 140 files 0 syntax errors; test_ui_contract still only fails on the known read-only HudButtons 11 px row; no Studio or Play proof here | SprintBar label text is measured by source only and needs a Play look beside the character; ToolInput still scans and rewrites tool state every Heartbeat; round 5 inspects ToolInput per-frame work |
| 5 | ToolInput ran a permanent Heartbeat that called equippedTool() (walking the character's children), rewrote the lantern PointLight Enabled/Brightness, camera FieldOfView and shield handle Color every frame even when nothing changed; tools added after the one-time scan were never hooked; unequipping a spyglass while the server attribute stayed on could leave the zoomed FieldOfView in place; the two use branches both printed the same debug line | ToolInput is now event driven with no Heartbeat: character ChildAdded/ChildRemoved, tool ToolId and BaseColour attribute signals, character added/removing and the three player attribute signals call one sync(); lantern light is created only while on and destroyed on off, spyglass base FOV is restored on off/unequip/character removal, shield colour is written only when it differs, and each property is guarded by a change check; tools are hooked when added and duplicate use log branch removed; new scripts/test/test_round5_audit.py guards the event wiring; no Boofy read-only files touched | test_round5_audit 3 pass, test_round2_audit 5 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Tool equip/use paths through ContextActionService and Activated need a Play check with each of the five tools; RushHud still rewrites text and colours every RenderStepped; round 6 inspects RushHud per-frame work |
| 6 | RushHud ran a permanent RenderStepped that read five player attributes, formatted the countdown string and wrote line visibility, label text, spark colour, carry visibility and carry text every frame while hidden or unchanged; the countdown repainted layout up to 60 times a second for a once-per-second change | RushHud replaced its RenderStepped loop with one refresh() driven by attribute-changed signals for Rush_Open, Rush_Left, Rush_Name, Rush_Carry and Rush_CarryText; every visibility, text and colour write is guarded by a cached last value so only changes touch the GUI; one bounded 0.25 s tick runs only while the banner is open and only writes when the whole-second text changes; removed the unused RunService require; new scripts/test/test_round6_audit.py guards it; no Boofy read-only files touched | test_round6_audit 2 pass, test_round3_audit 5 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Seam Rush open/close and carry banner still need a Play check; PlayerMoves still probes vault and climb every frame while forward is held; round 7 inspects PlayerMoves probes |
| 7 | PlayerMoves allocated a new RaycastParams and ran up to five vault raycasts every Heartbeat while forward was held with no jump intent, then in the same frame allocated another RaycastParams and ran climb raycasts plus a bounding-box pcall on any wall hit at 60 Hz while walking around town | PlayerMoves keeps one cached RaycastParams per character in paramsFor(character) and both probes reuse it; stepSprint probes a vault only on jump intent while grounded and moving forward; the climb probe runs at most 10 times a second, is keyed by facing direction so a turn clears a stale hit, and is cleared on spawn and character removal; jump-path vault probing is unchanged; new scripts/test/test_round7_audit.py guards all of it; no Boofy read-only files touched | test_round7_audit 3 pass, test_vault_wire 7 pass, test_movement_upgrade 7 pass, test_climb_crouch 11 pass, test_c_stance_key 5 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Vault on jump and the 10 Hz climb probe need a Play check to confirm no late climb start feels wrong; PickaxeJuiceClient still allocates a Sound per hit, prints every impact and scans the whole workspace per core pop; round 8 inspects PickaxeJuiceClient |
| 8 | PickaxeJuiceClient created and destroyed a Sound instance on every pickaxe impact and could run two debug prints per hit; on every CorePop it walked all workspace descendants (about 25k parts) to find a GemCore within 6 studs and could repeat that walk 0.2 s later; there was no short list of dropped cores to read | PickaxeJuiceClient now pools two Sound instances on the character root in ensureHitSounds and replays one with TimePosition=0 and a fresh pitch, with no per-hit allocation or delayed destroy; the per-impact event and blade prints sit behind DEBUG=false; PhysicalMining tags every spawned GemCore with CollectionService and the client finds the nearest core from GetTagged/added/removed tag signals with a short table, pruning destroyed entries; the first-two-minutes audit harness stubs CollectionService; new scripts/test/test_round8_audit.py guards it; no Boofy read-only files touched | test_round8_audit 3 pass, test_pickaxe_juice 8 pass, test_round3_audit 5 pass, test_first_two_minutes_audit 7 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | CollectionService tags need replication confirmed in Play so the rare-core banner still shows on a fresh drop; GirlCompanions still rebuilds every card and draws art twice per refresh with a growing smoothed table and a hidden RenderStepped loop; round 9 inspects GirlCompanions |
| 9 | GirlCompanions destroyed and rebuilt every floating card on every server refresh and respawn, drew CardArt once in makeCard and then cleared the holder and drew it again in refreshCardArt; the smoothed trail table was keyed by card object and never cleared so destroyed cards stayed in it forever; the RenderStepped trail loop kept breathing and moving cards while cards were off; the B toggle ignored no focused text box | GirlCompanions builds cards only when the party key changes, draws CardArt once in refreshCardArt and only when a card's met/bond signature changes, keys the smoothed trail table by card slot and clears it on rebuild, returns early from the RenderStepped handler when cards are off or no root exists, starts through one refresh(), and ignores B while a text box is focused; new scripts/test/test_round9_audit.py guards it; no Boofy read-only files touched | test_round9_audit 4 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Floating card art and the B toggle need a Play check after the reuse change; HGFootIK still runs a permanent RenderStepped with dead flags and FootIK.luau is not required by any client; round 10 inspects foot IK |
| 10 | HGFootIK connected RenderStepped forever, looking up workspace.HG_MoveRig and two ReplicatedStorage flags every frame while nothing in src, docs or tests ever sets HG_RigIK or HG_FootIK, so the loop could never do useful work; the flag BoolValues were never watched for creation or removal and the per-frame flow read both flags twice; FootIK.luau is an unwired library with no caller in src | HGFootIK no longer starts a RenderStepped at load: syncLoop connects the loop only while HG_RigIK or HG_FootIK is true and disconnects it when both are false, watches the two BoolValues on value change plus DescendantAdded/DescendantRemoving, and stepAll reads the flags once per active tick; FootIK stays an unwired pure library as docs/FOOT-IK.md says, with its start/stop cleanup verified; new scripts/test/test_round10_audit.py guards both; no Boofy read-only files touched | test_round10_audit 2 pass, test_foot_ik 8 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | FootIK remains unwired until an owner decides it should run; WorldMotion, WorldMotionClient and CreatureIdle still run three overlapping loops and repeated full-workspace scans; round 11 inspects WorldMotion and CreatureIdle scans |
| 11 | WorldMotion ran its whole effect set on every Heartbeat at 60 Hz and rescanned all workspace descendants every time the camera moved 50 studs; WorldMotionClient did a full descendant scan in collect and a second full scan for humanoid models in collectCast and never picked up later streamed parts; CreatureIdle rescanned all workspace descendants every 8 s on a timer | WorldMotion now ticks at about 8 Hz, no longer rescans the workspace on movement and only retries the falls and smoke builders while their source is missing, relying on the existing DescendantAdded consider(); WorldMotionClient merges creature discovery into its one startup scan, adds streamed parts through DescendantAdded via addPart() and caps them by the existing per-kind and per-area limits; CreatureIdle collects once at startup and recounts only when a wanted creature model is added, with acc -= TICK for steady timing; new scripts/test/test_round11_audit.py guards it; no Boofy read-only files touched | test_round11_audit 3 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | At 8 Hz the waterfall, water wash and core sparkle now step more coarsely and need a Play look; WorldMotion and WorldMotionClient still claim overlapping wind parts and WorldMotionClient still rotates every Head while CreatureIdle also moves creature parts; round 12 inspects motion ownership |
| 12 | WorldMotionClient swayed wind parts named crown plate, canopy layer, hanging moss, banner and rope even when they sit inside a plant model that WorldMotion already moves with PivotTo, so two client writers fought over the same part with different base CFrames; WorldMotionClient could also claim parts inside WorldMotion's own WorldFX folder and turned every model Head including creature heads whose bodies and joints CreatureIdle already moves | WorldMotionClient now skips every part under workspace.WorldFX, skips wind parts inside a plant-named model so WorldMotion keeps whole-model ownership, and skips Head parts of bat, moth, beetle and lion creature models so CreatureIdle keeps them; the existing caps and incremental DescendantAdded path stay; new scripts/test/test_round12_audit.py guards the ownership rules; no Boofy read-only files touched | test_round12_audit 3 pass, test_round11_audit 3 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Wind sway on loose banners and ropes and plant sway need a Play look after removing the overlap; several other client scripts still run permanent per-frame loops or full scans, which round 13 will inspect |
| 13 | PhotoModeClient toggled on P without ignoring focused text boxes, hid Humanoids and restored every one to Viewer instead of the distance they had before, and never hid billboards, prompts or GUIs that streamed in or opened while photo mode was on; UltimateBar fired the ultimate on V while typing in a text box and rewrote fill size, colour, label text and label colour every 0.2 s even when nothing changed | PhotoModeClient now ignores P while a text box is focused, stores each hidden Humanoid's own DisplayDistanceType and restores it, watches workspace DescendantAdded and PlayerGui ChildAdded while on to hide late billboards, prompts and GUIs, and disconnects those watchers on show; UltimateBar ignores V in text boxes and caches share, family, text and ready colour so it writes only on change; new scripts/test/test_round13_audit.py guards all of it; no Boofy read-only files touched | test_round13_audit 3 pass, test_ultimate 12 pass, test_verdant_roots, test_gale_long_wind, test_radiant_dawn_hold pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Photo mode restore on streamed objects and the ultimate bar countdown need a Play check; MineLifeClient still runs a RenderStepped health loop and its health bar is fixed 250 px wide at a 320 px phone; round 14 inspects MineLifeClient HUD geometry and loops |
| 14 | MineLifeClient polled the Mine_Health attribute from a permanent RenderStepped loop every frame just to update a 100 value bar; every pickup created a new 360 px wide TextLabel at screen centre, which overruns a 320 px phone by 40 px, tweened it and destroyed it 1 s later with no cancellation if a second pickup arrived | MineLifeClient's health bar now updates from the Mine_Health attribute-changed signal through drawHealth() with the same change guard and no RenderStepped; the pickup hint is one persistent label clamped to min(360, screen-24), relayouts on viewport change and uses a pickup token so an earlier hide cannot close a newer hint; removed the per-pickup label creation and destroy; new scripts/test/test_round14_audit.py guards it; no Boofy read-only files touched | follow-up fix: test_round14_audit 2 pass after correcting one guard assertion; the first round 14 push 5055cf0 had that guard red; test_mine_light, test_pickaxe_combo, test_bare_hands, test_no_action_buttons and test_pickaxe_grip_swing pass; test_pickaxe_assets has 4 pre-existing SwingTest failures in recovered files, not from round 14; test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | The persistent pickup hint needs a Play look for position and token timing; CorePop still creates and destroys a Part on every core drop and several other client files hold fixed-width HUD pieces; round 15 will audit the remaining HUD geometry and hot-path allocations |
| 15 | TreeDepthClient ran a permanent Heartbeat every frame, swishing every canopy and walking CollectionService:GetTagged("TreeCanopy") while moving, leaked destroyed canopy entries in its sway list, created and destroyed up to 18 leaf Parts on every rustle, and parented its one rustle Sound to the current canopy so a destroyed canopy took the sound with it | TreeDepthClient now ticks at 0.12 s, tracks canopies in a cached table updated by added and removed tag signals with dead-entry pruning, pools 18 persistent leaf Parts in a workspace folder instead of creating and destroying parts, and plays the rustle Sound from its own persistent invisible host part moved to the canopy; new scripts/test/test_round15_audit.py guards the tick, cache, pool and host; no Boofy read-only files touched | test_round15_audit 3 pass, test_tree_canopy 25 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Leaf sway and pool positions still need a Play look under a real canopy; SprintWind still polls three player attributes from a permanent Heartbeat, which round 16 will make event-driven |
| 16 | SprintWind ran a permanent Heartbeat every frame reading three player attributes and the character even while the wind was idle, and kept a permanent per-frame follow loop for a burst that is off most of the time | SprintWind now reacts to HG_SprintBurst, HG_GaleUntil and HG_GaleVisualUntil attribute-changed signals and CharacterAdded through evaluate(), schedules evaluate() at the gale expiry timestamp so a silent attribute expiry still turns the wind off, and connects the Heartbeat follow loop only from startBurst() to stopBurst(), disconnecting it in stopBurst() and clearHost(); the follow, gale rate and attribute read code are unchanged; new scripts/test/test_round16_audit.py guards it; no Boofy read-only files touched | test_round16_audit 3 pass, test_sprint_wind, test_gale_long_wind, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Sprint wind start, gale expiry and host follow need a Play look; MineLifeClient CorePop still makes and destroys a Part per core drop and PickaxeJuice still runs combo timing on a permanent loop, which round 17 inspects |
| 17 | MineLifeClient made a new Neon Part and destroyed it on every CorePop with no cancellation if two drops overlapped, ran its comboStep clock from a permanent Heartbeat every frame even when the combo was idle, and added a new Backpack ChildAdded tool hook on every respawn without disconnecting the old one | MineLifeClient now pools two CorePop flash Parts in HG_CorePool with per-slot tokens and cancelled tweens, connects the combo Heartbeat only from startStrike and disconnects it when the stage returns to 0 or the character resets, and replaces the Backpack ChildAdded connection on each watchTools instead of stacking one per respawn; new scripts/test/test_round17_audit.py guards all three; no Boofy read-only files touched | test_round17_audit 3 pass, test_pickaxe_combo, test_bare_hands, test_mine_light, test_no_action_buttons, test_first_two_minutes_audit pass (39 tests total), test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | The pooled flash and active-only combo clock need a Play look; UndergroundLight still rebuilds tweens on every enter and leave and re-measures areas every 10 s while outside, which round 18 inspects |
| 18 | UndergroundLight started a fresh Lighting, Atmosphere and grade tween on every enter and leave without cancelling the old ones, so fast boundary crossing left two tweens fighting and an old Completed callback cleared fading early while the new fade still ran; freshAreas re-measured the whole map every 10 s even after a good published box list, burning a full cave scan on an outside player | UndergroundLight now owns one fade at a time through fade.light, fade.atmos and fade.grade, cancels the old tweens before creating new ones, and only clears fading when Completed belongs to the current Lighting tween while disconnecting that connection; freshAreas keeps a good box list for good, rebuilds only when an HG_<area>_Min or HG_<area>_Max workspace attribute changes, and backs off 10 s only after a failed measurement; new scripts/test/test_round18_audit.py guards it; no Boofy read-only files touched | test_round18_audit 3 pass, test_day_cycle, test_hud_and_zones, test_lighting_writers, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | Fade cancellation on fast cave boundary crossings needs a Play look; PhotoHelper still finds shot parts with a full workspace descendant walk and leaves a permanent RenderStepped camera connection after first use, which round 19 inspects |
| 19 | PhotoHelper's header documented _G.HG_SHOT but the script never defined it, findPart walked all workspace descendants and every model's descendants on every shot, and the first shot connected a permanent RenderStepped handler that forced Scriptable camera and rewrote CFrame every frame forever with no way to stop | PhotoHelper now defines _G.HG_SHOT and _G.HG_CAM_RELEASE, caches the found part per name while it is parented, uses FindFirstChildWhichIsA for a model with no PrimaryPart instead of a nested descendant loop, reads workspace.CurrentCamera each frame, writes CameraType only when it is not already Scriptable, and release disconnects the RenderStepped handler and returns the camera to Custom; new scripts/test/test_round19_audit.py guards it; no Boofy read-only files touched | test_round19_audit 4 pass, test_all_luau_parse 140 files 0 syntax errors; no Studio or Play proof here | HG_SHOT framing and HG_CAM_RELEASE still need a Play check; final round 20 will sweep remaining client hot loops and then run final QC |
| 20 | QualityClient kept a task.spawn while-true loop waking every 0.5 s for the whole session just to repaint a settings row that only changes on open, on tap or on G, walked all workspace descendants twice on LOW, and drew its 120 x 40 quality button below the 44 px tap floor with a fixed 130 px label that overlaps it on a narrow panel | QualityClient now has no polling loop: setLow repaints the row only when it is visible and the row also repaints on open, on tap and on G; LOW collects lights and drops part shadows in one workspace walk instead of two; the quality button is 120 x 44 and the label uses a -176 px scale width so it never overlaps the button on the narrowest panel; new scripts/test/test_round20_audit.py guards it; no Boofy read-only files touched | test_round20_audit 3 pass, test_round3_audit 5 pass, test_all_luau_parse 140 files 0 syntax errors; test_ui_contract still has only the known read-only HudButtons 11 px row, QualityClient adds no contract break; no Studio or Play proof here | The final assessment heading and final QC follow now; settings row layout still needs a phone Play look |

## Repo-desk final check after rounds 2 to 20 and final QC (2026-12-16 01:30 UTC)

Static repo check of rounds 2 to 20 and the final assessment (`18fbc0e` through `6dc44bf3`) on
`origin/main`. No game code changed, no Studio read and no Play run. The round log above has all 20
rows filled; the board has 20 round headings plus the final assessment.

| round 1 finding | final state | evidence |
| --- | --- | --- |
| A1 G key double-owned | fixed in round 2 | `client/QualityClient.luau:125` owns G; `client/GearPanel.luau:304` now owns K; both handlers return on `UserInputService:GetFocusedTextBox() ~= nil`; `test_round2_audit` checks G/K owners and focus guards |
| A2 Q key three owners | fixed in rounds 2-3 | round 2 removed Q from `ToolInput`; round 3 moved party rotation from Q to R in `client/GirlCardsClient.luau:547` with a focused-textbox guard, leaving Q to `server/PhysicalMining.luau:584` TakePrompt; `test_round3_audit` checks key ownership |
| A3 LOW quality restore | fixed in round 2 | `client/QualityClient.luau`: saved shadow/light tables, exact `Enabled` restore, late part/light tracking, no 4,000-part cutoff, restore on HIGH and player removal; `test_round2_audit` checks saved tables, restore and `DescendantAdded`; round 3 also clamps the settings panel to `min(320, screen - 24)` |
| A4 toast hide race | fixed in round 2 | `client/VillageReveal.luau`: `toastToken`, tokenized `hide(token)`, `cancelFades`, token check in the delayed hide; no engine timing test exists yet; round 3 clamps the toast to `min(320, screen - 24)` |
| A5 reveal skip leak | fixed in round 4 | `client/GirlCardsClient.luau`: `skipConn` sits beside `cinemaConn`, disconnects and clears in `endReveal` and before a new reveal, and skip input ignores a focused text box; `test_round4_audit` guards it |
| B1 PlayerMoves per-frame probes | fixed in round 7 | `client/PlayerMoves.luau`: one cached `RaycastParams` per character, vault probed only on jump intent while grounded and moving forward, climb probe at most 10 Hz keyed by facing direction and cleared on spawn/removal; `test_round7_audit` guards it |
| B2 ToolInput per-frame rewrites | fixed in round 5 | `client/ToolInput.luau`: event-driven `sync()` with no Heartbeat, hooks added tools, restores spyglass FOV on off/unequip/removal, writes shield colour only on change; `test_round5_audit` guards the wiring |
| B3 dead HGFootIK loop and unwired FootIK | fixed in round 10 | `client/HGFootIK.luau` connects its loop only while `HG_RigIK` or `HG_FootIK` is true, watches those BoolValues and reads them once per active tick; `FootIK.luau` stays an unwired pure library per `docs/FOOT-IK.md` with start/stop cleanup; `test_round10_audit` guards both |
| B4 three world-motion loops and scans | fixed in rounds 11-12 | `client/WorldMotion.luau` ticks about 8 Hz and no longer rescans on movement; `client/WorldMotionClient.luau` merges creature discovery into one startup scan, adds streamed parts through `DescendantAdded` and skips `WorldFX`, plant wind parts and creature `Head` parts; `client/CreatureIdle.luau` collects once at startup and recounts on an added wanted creature; `test_round11_audit` and `test_round12_audit` guard it |
| B5 PickaxeJuice hot path | fixed in round 8 | `client/PickaxeJuiceClient.luau` pools two Sounds on the character root, gates impact prints behind `DEBUG = false`, and reads CollectionService-tagged GemCores through a short table; `server/PhysicalMining.luau` tags spawned cores; `test_round8_audit` guards it |
| B6 RushHud per-frame rewrites | fixed in round 6 | `client/RushHud.luau`: RenderStepped replaced by attribute-driven `refresh()`, cached change checks, bounded 0.25 s tick only while open; `test_round6_audit` guards it |
| B7 GirlCompanions rebuild and leak | fixed in round 9 | `client/GirlCompanions.luau` reuses cards by party key, draws art only when the signature changes, keys `smoothed` by slot and clears it on rebuild, returns early from RenderStepped when cards are off and guards B while a text box is focused; `test_round9_audit` guards it |
| C1 fixed-width phone panels | fixed in round 3 | `GearPanel` clamps to `min(352, screen - 24)` with 44 px targets; `QualityClient`, `VillageReveal`, `RushHud`, `PickaxeJuiceClient` and `DeepWellClient` reflow to the viewport; `test_round3_audit` checks clamps |
| C2 mojibake text | fixed in round 2 | no U+00C2 or U+FFFD in `projects/hidden-gems-beta/src/**/*.luau`; ASCII dashes in `RushHud`, `VillageReveal`, `CardArt`, `Claim`, `GirlCards` and `Pickaxe`; `test_round2_audit` guards |
| C3 SprintBar 11 px | fixed in round 4 | `client/SprintBar.luau:34` is 14 px, label 44 x 18 px; `scripts/test/test_ui_contract.py` font check now includes SprintBar; `test_round4_audit` guards both; the read-only `HudButtons` 11 px row is still the only UI contract red |

Also landed before round 2: `60af8a8` at 23:14 UTC adds `shared/StancePose.luau` and
`client/StancePoseRunner.luau` so C stance visibly poses the stock R6 body; `test_stance_pose.py`
passes, and there is no Play proof in this workspace.

**Final QC (round 20, `6dc44bf3`).** Full suite at 01:30 UTC (`python3 -m unittest discover -s
scripts/test`): **Ran 1510 tests in 81.185s, FAILED (failures=22, skipped=4)**. The 22 failures are
the known baseline: movement baseline note drift (`test_backward_walk`, `test_baseline`), clip-spec
numbers (`test_clip_spec`), count mirror (`test_count_mirror`; fixed in this repo-desk pass),
crater guard (`test_crater_guard`), heading history (`test_every_push_posts`: 23 earlier commits),
`test_module_contract` (Mining differs from the recovered file), pickaxe tests
(`test_pickaxe_assets`, `test_pickaxe_ik`, `test_pickaxe_motor_chain`), `test_project_tree`, and
`test_ui_contract` (read-only `HudButtons` 11 px). No import error in this run; 4 skips. The count
mirror now reads 1510 in README and the feed, and `maintain.py --check` passes.

**Still Play-only, not verified here:** phone-width panels, card reveal, cave fade crossing,
sprint/gale wind start and stop, pooled flashes and leaves, PhotoHelper framing and release, and
the QualityClient settings row. The parked mine floor fault, missing captures, card UI sizes and
the read-only `HudButtons` 11 px font stay with their owners. No Studio and no Play run happened
here, so no visual, audio, touch or frame-rate claim is verified.

## Post-audit build round after round 20 (2026-12-16 01:36 UTC, `5553469`)

The local chat's Play finding: the place still loads the avatar as R15, so the R6-only pickaxe swing and
stance pose did nothing on an R15 rig. `5553469` adds one shared R15 route beside the R6 route and keeps
`playR6` and the R6 stance mapping unchanged:

- `shared/PickaxeClip.luau`: one `sampleKeysInto` sampler behind `sampleInto` and the new `sampleStrikeInto`
  for the three combo strikes; the base R6 sampler and five keys are unchanged.
- `shared/PickaxeSwing.luau`: `r15JointsOf` finds `RightShoulder`, `RightElbow` and `Waist`; `playR15`
  drives their `Transform` values in the existing `BindToRenderStep` writer after the Animator, samples
  the base or combo keys each frame, publishes `HG_SwingRig`, and restores every base Transform on
  release; `play` selects R15 by `Humanoid.RigType` with a joint fallback; `playR6` is unchanged.
- `client/StancePoseRunner.luau`: `JOINT_KEYS_R15` maps `Root`/`RootJoint`, `Waist`, `Neck`,
  `LeftHip` and `RightHip`; both rigs are accepted, `HG_StancePoseRig` is published and every captured
  C0 is restored exactly on stand; the R6 mapping and lines stay.
- Guard: `scripts/test/test_r15_rig_support.py` (3 tests) guards both routes, the shared sampler and
  the R6 lines. Focused run 32 tests pass; `test_all_luau_parse` reads 140 files with 0 syntax errors.
- Suite: full discover at 01:40 UTC ran **1511 tests** (`FAILED (failures=30, errors=1, skipped=8)`;
  known baseline reds plus the count mirror, which this repo-desk pass fixes with `maintain.py --write
  --ack-source --tests 1511`). Focused run 32 tests pass; `test_all_luau_parse` reads 140 files with 0
  syntax errors.

**No Studio or Play proof here for `5553469`.** The R15 pose look, contact timing, stance heights and
the `AnimationConstraint` (Avatar Joint Upgrade) joint kind still need a Play read from the local
chat; the local chat's own R15 fallback stays the one fallback to keep in sync rather than duplicate.

## R6-only Play proof (2026-12-16 01:45 UTC)

The owner's Play report: the avatar loads as R6, the look matches, the pickaxe swing shows, and
crouch and prone show. R6 is the only player rig.

- `BlockyBody` keeps the R6-only body guard: it removes the black starter rig, leaves a stock R6
  body alone, and swaps any loaded R15 body to stock R6 with the player's own look. `ServerGuard`
  already sets R6.
- The R6 swing and stance paths are the ones proven in Play; the R15 paths in `PickaxeSwing`,
  `StancePoseRunner`, `StancePose` and the clip sampling are removed by the R6-only follow-up.
- **R6-only follow-up (2026-12-16 02:05 UTC):** `PickaxeSwing` writes only the R6 `Right Shoulder`
  Motor6D on `Right Arm` and sets `HG_SwingRig` R6; `StancePoseRunner` accepts only R6
  `RootJoint`/hips, restores every C0 exactly and sets `HG_StancePoseRig` R6; `PickaxeClip` keeps
  only the R6 samplers; `BlockyBody.swap` converts a loaded R15 body to stock R6 with the player's
  own look. `test_r6_only_rig.py` guards the removal and `test_blocky_body.py` guards the swap;
  focused run 61 tests pass and `test_all_luau_parse` reads 140 files with 0 syntax errors. No
  Studio or Play proof of the swap exists here yet.
- **Landed at `373db14` (repo-desk check, 2026-12-16 02:15 UTC):** static check confirms no R15
  path or joint name remains in `StancePoseRunner`, `StancePose`, `PickaxeSwing` or `PickaxeClip`;
  `BlockyBody.swap` converts a loaded R15 body to stock R6 with `GetAppliedDescription` and
  `CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)` and never writes face, body
  or `HipHeight`; 154 focused tests across rig, body, stance, swing, clip and movement pass;
  `test_all_luau_parse` reads 140 files with 0 syntax errors; README and the feed read 1513 and
  `maintain.py --check --tests 1513` passes.
- **Contract rows:** `docs/CONTROLS.md` records R6-only crouch, prone and swing. `docs/PLACE-CONTRACT.md`
  names the five Ninja-pack `locomotion-clips` as animation ids unchanged by this R6-only pass; that
  row stays locked until a Play check shows how they read on R6.
- **Count:** full suite at 01:48 UTC ran **1513 tests** (`FAILED (failures=22, skipped=4)`); README
  and the feed read 1513.

## R6-only avatar hardening landed (2026-12-16 02:20 UTC, `cb4c835`)

The build chat's follow-up `cb4c835` makes the R6-only avatar hold on every spawn and respawn and
removes the remaining R15 player paths. Repo-desk static check at 2026-12-16 02:36 UTC; no game code
changed here, no Studio read and no Play run.

- **Early start and idempotent hook:** `UltimateBoot` starts `BlockyBody` before the rest of server
  boot; `GirlCards.start()` keeps its call and `BlockyBody.start()` returns early on `_started`.
- **StarterCharacter removed:** `BlockyBody.start()` destroys `StarterPlayer.StarterCharacter` when
  present and hooks `Players.PlayerAdded` and each player's `CharacterAdded`. Both Rojo projects
  (`projects/hidden-gems-beta/default.project.json`, `projects/hidden-gems/default.project.json`)
  ship no `StarterCharacter`.
- **Every non-R6 body swaps inside `CharacterAdded`:** `BlockyBody.swap` leaves stock R6 alone, reads
  `Humanoid:GetAppliedDescription()` (user-id fallback, then a stock R6 description), builds stock R6
  with `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`, keeps the root
  CFrame and destroys the old body. No branch keeps the loaded non-R6 body.
- **R15 player paths removed:** static scan finds no `R15`, `RightHand`, `LowerTorso`, `UpperTorso`
  or `AnimationConstraint` player path in `Pickaxe.luau` (grip on `Right Arm`), `PickaxeMotorChain.luau`
  and `PickaxeIK.luau` (disabled R6-only stubs), `RigPart.luau` (`Motor6D`), `MovePoseRunner.luau`
  (`Motor6D` only), `MineLife.luau` (`Right Arm`), `PickaxeSwing.luau`, `PickaxeClip.luau`,
  `StancePoseRunner.luau` or `StancePose.luau`.
- **Guards:** `scripts/test/test_blocky_body.py` and `scripts/test/test_r6_only_rig.py` guard the early
  start, idempotent hook, no `StarterCharacter` manifest, look-preserving swap and R6-only player
  paths; focused run 67 tests pass and `test_all_luau_parse` reads 140 files with 0 syntax errors.
- **Count and suite:** full suite at 02:33 UTC ran **1516 tests** (`FAILED (failures=34, skipped=4)`);
  README and the feed read 1516 and `maintain.py --check --tests 1516` passes. Eight of the 34 reds
  are new from `cb4c835`'s R6-only stubs and path removal: `test_pickaxe_ik` 4,
  `test_pickaxe_motor_chain` 3 and `test_pickaxe_retime` 1 (the tests still expect the removed
  `PickaxeIK.PATH` and chain writers). `test_standing_rules.test_the_boards_are_not_silent` was red
  because `BOARD-BOOFY.md` was 46 minutes old; the reply in this pass clears it. The rest are known
  baseline reds named in the final QC section.
- **Still Play-only:** the early start and the `CharacterAdded` swap are source/test proof only; the
  saved BETA place still needs its own `StarterPlayer.StarterCharacter` check on the next save (our
  script removes it at runtime). NPC and creature R15 rigs in `People`, `TownFolk`, `DeepWell`,
  `CastRigs`, `TownDresser`, `GirlGear` and `CreatureLife` and the parked `WalkClip`/`FootIK`/
  `MovePose` R15-era helpers were left alone because they are not player stance, swing or swap code.

## Final R6-only state (2026-12-16 02:43 UTC; corrected 02:48 UTC)

**Corrected 2026-12-16 02:48 UTC:** the owner played the build and found real faults (see the open
faults section below). The earlier "R6-only done" claim was code-and-test checked only, not live-Play
proven. The body decision below stays the agreed target; the build is not finished.

The owner's agreed target R6-only state: the saved place keeps the real R6 `StarterCharacter`,
`StarterPlayer.LoadCharacterAppearance = false`, `BlockyBody.swap` stays as the fallback for any
loaded non-R6 body, and the stance and pickaxe swing stay R6-only. The owner reports R6 is the only
player rig, the look matches, and the swing and crouch/prone show in Play.

- **Final body decision:** keep the real R6 `StarterCharacter`; do not delete it from the saved
  place. `LoadCharacterAppearance = false` switches off the Roblox avatar appearance loader;
  `BlockyBody.swap` remains the fallback if a non-R6 body still loads.
- **Repo check at `e251344` (2026-12-16 02:43 UTC):** `origin/main` still carries `cb4c835`'s body
  code: `BlockyBody.start()` removes `StarterPlayer.StarterCharacter`, sets
  `StarterPlayer.LoadCharacterAppearance = true`, and both Rojo projects ship no `StarterCharacter`.
  The build chat's fix that keeps the real R6 `StarterCharacter` and sets
  `LoadCharacterAppearance = false` is not on `origin/main` yet. This page records the owner's final
  state and the gap; the body code lines are not statically verified as final. `docs/BLOCKY-BODY.md`,
  `docs/CONTROLS.md` and `docs/PLACE-CONTRACT.md` carry the same caveat.
- **R6-only pose and swing code stays:** static scan at `e251344` finds no `R15`, `RightHand`,
  `LowerTorso`, `UpperTorso` or `AnimationConstraint` player path in `Pickaxe`, `PickaxeMotorChain`,
  `PickaxeIK`, `RigPart`, `MovePoseRunner`, `MineLife`, `PickaxeSwing`, `PickaxeClip`,
  `StancePoseRunner` or `StancePose`; `PickaxeSwing` writes the R6 `Right Shoulder` Motor6D,
  `StancePoseRunner` poses the R6 `RootJoint`/hips and restores every C0, and `UltimateBoot` starts
  `BlockyBody` early.
- **Eight reds open until the build chat's fix lands:** `test_pickaxe_ik` 4,
  `test_pickaxe_motor_chain` 3 and `test_pickaxe_retime` 1 still expect the removed R15-era
  `PickaxeIK.PATH` and chain writers. They stay open until the build chat's fix lands (or the guards
  move to the R6-only stubs). Full suite at 02:33 UTC ran **1516 tests**
  (`FAILED (failures=34, skipped=4)`); README and feed read 1516; `maintain.py --check --tests 1516`
  passes; the remaining reds are the known baseline named in the final QC section.
- **Contracts:** `docs/CONTROLS.md` and `docs/PLACE-CONTRACT.md` record the owner's final R6-only
  state with the `e251344` caveat. The `locomotion-clips` row stays locked with its five Ninja-pack
  animation ids, unchanged by the R6-only pose and swing code.

## Owner Play faults in the R6-only build (2026-12-16 02:48 UTC; fixed in repo 03:16 UTC and follow-ups 03:29 UTC, Play check pending)

The owner played the build and found real faults. **The earlier "R6-only done" claim was
code-and-test checked only, not live-Play proven.** The four faults were fixed in the repo at
03:16 UTC (`5f83ead`) and the two follow-up Play-read faults at 03:29 UTC (`516f77c`); this
workspace has no Studio or Play, so they stay open until the owner and PC chat check Play again.

| fault | files | what the owner found | state |
| --- | --- | --- | --- |
| Avatar is a mashup, not a pure stock R6 blocky body | `projects/hidden-gems-beta/src/server/BlockyBody.luau` | Fixed in repo 03:16 UTC: the repo `BlockyBody.luau` has no fixed `COLOURS` paint, no `HG_Collar`, no `HG_Hair` and no welded fake blocks; the owner-played build must be cleaned in Studio by the PC chat. Tests now refuse any dressing or rig repaint/resize and verify stock R6 part sizes. | fixed in repo; Play check pending |
| Legs lift up through the torso when running | `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` | Fixed in repo 03:16 UTC: `MovePoseRunner` and `MovePose` write no Hip, Shoulder or RootJoint C0 or Transform; stock R6 `Animate` walk and run clips drive the limbs. Only turn, step lift, walk reverse, FOV and attributes remain. | fixed in repo; Play check pending |
| Yellow swing trail still present | `projects/hidden-gems-beta/src/client/MineLifeClient.luau`, `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` | Fixed in repo 03:16 UTC: the `SwingTrail` pool is gone from `swingArm`; `HG_TrailA`, `HG_TrailB`, `HG_Slash`, the aura and all trail/aura builders and cleanup are gone from `PickaxeJuiceClient`. No leftover parts or attachments. | fixed in repo; Play check pending |
| Pickaxe never swings in live play | `projects/hidden-gems-beta/src/client/MineLifeClient.luau`, `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau`, `projects/hidden-gems-beta/src/shared/PickaxeSwing.luau` | Fixed in repo 03:16 UTC: `startStrike` called `startComboLoop()` and `stopComboLoop()` before those local functions existed, so the click threw a nil-global error before `PickaxeSwing.play`. The two are forward-declared before `startStrike` and assigned later; the client `hasPickaxe` gate is gone; any left click with the pickaxe plays the 3-hit R6 right-arm swing. | fixed in repo; Play check pending |

The 8 pickaxe reds from `cb4c835` were fixed in the R6-only test update at 02:53 UTC (`bf3381e`).
The four rows above were fixed in the repo at 03:16 UTC (`5f83ead`) and the two follow-up Play-read
faults at 03:29 UTC (`516f77c`); repo-desk check at 03:34 UTC: focused 198 tests pass,
`test_all_luau_parse` reads 140 files with 0 syntax errors, full suite ran 1518 tests in 82.226s
with 8 known baseline failures and 4 skips, and `maintain.py --check --tests 1518` passes. The PC
chat still owes the frame-by-frame Play check; no Studio or Play proof exists here. Full discovery
in this VM still has pre-existing unrelated reds (missing DejaVu fonts for `test_card_render`, stale
proof hashes, crater guard, clip-spec, module contract, read-only `HudButtons` 11 px).

## Repo-desk check of `5f83ead` and `516f77c` (2026-12-16 03:34 UTC, no row passed)

- **Code (`5f83ead` + `516f77c`):** `BlockyBody.luau` has no `COLOURS`, `HG_Collar`, `HG_Hair`,
weld or part paint/resize; only `ApplyDescription` at line 119. `test_blocky_body.py` now guards the
stock R6 body and fails if a beta `src` file writes `Color`/`BrickColor`/`Size` on a rig part.
`MineLifeClient.luau:185` calls `PickaxeSwing.play(ch, "swing", onImpact)`; `startComboLoop`,
`stopComboLoop` are declared at line 290 before `startStrike` at line 292; no
`SwingTrail`/`HG_TrailPool`/`TOOL_TRAIL`; `PickaxeJuiceClient.luau` has no
`HG_Slash`/`HG_Aura`/Trail/PointLight object or builder. `516f77c` makes `PickaxeClip.comboTap`
start strike 1 and ignore extra taps, `comboStep` auto-advances `1 -> 2 -> 3` through `nextStage`
and rests at stage 0, and `MineLifeClient` calls `PickaxeClip.comboReset(combo)` and
`stopComboLoop()` on tool `Unequipped` (lines 556-562) and on `CharacterAdded` (lines 608-610).
`test_pickaxe_juice` scans every respawn and tool re-bind block in `PickaxeJuiceClient` and
`MineLifeClient` for Trail/PointLight/Attachment/Beam/instance creation (lines 199-211) and fails
on a synthetic rebuilt trail. `MovePose`/`MovePoseRunner` write no limb `C0` or `Transform`.
- **Still in repo from the leftovers sweep:** beta `PickaxeJuice.luau` config/profile values,
`tools/juice_shots.py` and three tests still expect trail/aura data (the `test_pickaxe_juice`
no-object and respawn/re-bind guards at lines 84-91, 171-172 and 199-211 pass); `MoveFeel.luau`
still writes sprint shoulder `C0`; `HGFootIK.luau:89` writes hip `C0` only if its test BoolValue is
on (no creator found, so off by default); `PickaxeSwing.luau:152` restores shoulder `C0`; old
project `MotionJuice.luau` still resizes the player rig, old/NPC rigs paint or weld fake blocks, old
`PartyTrail`/`SwingTrail`/`PickaxeGlow`/`Beam` objects remain; root binary
`Ultimate R6 Movement System.rbxm` has old head-size/C0/weld script strings. Full file-and-line list
is in `docs/R6-ACCEPTANCE.md` "Leftovers to clear".
- **Count and tests:** focused 198 tests pass at 03:33 UTC (including `test_blocky_body`,
`test_r6_only_rig`, `test_move_pose`, `test_move_pose_runner`, `test_pickaxe_juice`,
`test_pickaxe_assets`, `test_pickaxe_combo`, `test_bare_hands`, `test_mine_light`,
`test_round17_audit`, `test_standing_rules`, `test_map_audit_loop`, `test_place_contract`,
`test_claim_heading`, `test_day_page`, `test_queue_check`). Full suite at 03:34 UTC: `Ran 1518 tests
in 82.226s`, `FAILED (failures=8, skipped=4)` - `test_clip_spec` 4, `test_crater_guard` 1,
`test_every_push_posts` 1, `test_module_contract` 1, `test_ui_contract` 1, all known baseline reds.
`test_all_luau_parse` passes in the suite. README and feed read 1518 and
`maintain.py --check --tests 1518` passes.
- **Gate:** the owner's Play proof came back on 2026-12-16 and is recorded row by row in
`docs/R6-ACCEPTANCE.md` with capture folder `captures/r6-accept/`: rows 1, 2, 5, 6 and 8 PASS;
row 7 FAILS and stays open (three stages and three contacts logged, pickaxe swing not visible, arm
idle every frame, likely `Right Shoulder.Transform` overwritten by the Animator); rows 3, 4, 9 and
10 remain open. The milestone is not accepted. The repo holds no current v700 place description,
only 12 Dec binary snapshots; the dressing could still live in the saved place's old `BlockyBody`
script or an older saved/published version.


## R6-only real StarterCharacter landed (2026-12-16 03:05 UTC, `bf3381e`)

The build chat's `bf3381e` replaces `cb4c835`'s remove-`StarterCharacter` /
`LoadCharacterAppearance = true` body with the Play-proven R6 copy. Repo-desk static check at 03:05
UTC; no game code changed here, no Studio read and no Play run.

- **Real R6 StarterCharacter:** `projects/hidden-gems-beta/default.project.json` builds
  `StarterPlayer.StarterCharacter` from `projects/hidden-gems-beta/src/world/StarterCharacter.rbxmx`
  (stock R6 model: 7 parts, 6 linked `Motor6D` joints, Humanoid RigType 0, HipHeight 0, no R15 parts)
  and sets `StarterPlayer.LoadCharacterAppearance = false`. The older
  `projects/hidden-gems/default.project.json` is not changed.
- **BlockyBody watcher/fallback:** `BlockyBody` no longer destroys the starter; it sets appearance
  false, hooks `PlayerAdded` and `CharacterAdded`, copies the player's look (shirt, pants, skin,
  torso, accessories) onto the R6 body with `Humanoid:ApplyDescription` from the user-id
  `HumanoidDescription` (applied and stock description fallbacks), and swaps any loaded non-R6 body
  for stock R6 with `CreateHumanoidModelFromDescription` while keeping the root CFrame. The repo
  `BlockyBody.luau` has no `HG_Collar`, `HG_Hair`, fixed-colour paint or weld lines.
- **Pickaxe tests realigned:** `test_pickaxe_ik.py`, `test_pickaxe_motor_chain.py` and
  `test_pickaxe_retime.py` now guard the R6-only disabled stubs and R6 clip keys; `test_project_tree.py`
  declares the three hand-placed proof values. Focused run 61 tests pass and `test_all_luau_parse`
  reads 140 files with 0 syntax errors.
- **Count and suite:** full suite at 03:02 UTC ran **1516 tests** (`FAILED (failures=17, skipped=4)`).
  The 8 pickaxe reds from `cb4c835` and the `test_project_tree` red are cleared; the 17 remaining
  reds are the known baseline (movement baseline, clip spec, crater guard, heading history, module
  contract, pickaxe assets and UI contract `HudButtons` 11 px). README and feed read 1516 and
  `maintain.py --check --tests 1516` passes.
- **Four owner-Play faults fixed in repo 03:16 UTC:** no mashup dressing in `BlockyBody` (the
  saved place must still be cleaned in Studio by the PC chat), no limb joint writes in
  `MovePoseRunner`/`MovePose`, no yellow trail or aura, and the combo clock is declared before
  `startStrike` so every pickaxe click reaches the 3-hit R6 right-arm swing. The PC chat still owes
  the Play check.
- **Two follow-up Play-read faults fixed in repo 03:29 UTC:** no trail or aura builder exists in
  the respawn or tool re-bind paths of `PickaxeJuiceClient` or `MineLifeClient`, and
  `test_pickaxe_juice` fails if one returns. `PickaxeClip.comboTap` starts strike 1 and
  `PickaxeClip.comboStep` auto-advances 2 -> 3 then rests at stage 0 (extra taps during the chain
  are ignored); `MineLifeClient` resets the chain and stops its loop on `CharacterAdded` and on tool
  `Unequipped`, so one click still runs all three strikes after a respawn or re-equip.
  `test_pickaxe_combo` covers the full chain and both resets on the R6 right arm. Focused tests pass,
  `test_all_luau_parse` reads 140 files with 0 syntax errors, beta `rojo build` passes, and
  `maintain.py --check --tests 1518`, `day_page.py --check` and `queue_check.py` pass. The PC chat
  still owes the Play check.

## R6 acceptance gate for the R6 milestone (2026-12-16 03:07 UTC; owner Play proofs recorded 2026-12-16)

The owner's real-play checklist is in `docs/R6-ACCEPTANCE.md`. The R6 milestone is accepted only
when all 10 rows below pass in one real Play session by the owner, including one respawn. The
owner Play proofs of 2026-12-16 are recorded in the last column: the final Play session report,
recorded by `19bfead` at 06:40 UTC with proof `captures/r6-accept/final/proof.md` reported by the PC
chat, marks all ten rows PASS and accepts the R6 milestone. The capture folder is not present in
this workspace; row 7 passed on the second proof after the `Right Shoulder.C0` swing fix and rows 5
and 6 were confirmed by the re-measurement.

| # | check in real Play | pass looks like | result (owner Play, 2026-12-16, `captures/r6-accept/`) |
| --- | --- | --- | --- |
| 1 | Stock R6 body with stock blocky sizes | The player is the stock R6 character: `HumanoidRootPart`, `Torso`, `Head`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg` at stock blocky sizes, `Humanoid.RigType = R6`, no R15 parts and no extra welded parts. | **PASS** - stock R6 body: `RigType R6`, 7 stock parts, no extra blocks. |
| 2 | Owner's own look (shirt, pants, skin, real accessories) | Shirt, pants, skin tone and real Roblox accessories match the owner's Roblox avatar on spawn and after respawn; nothing falls back to a default placeholder look. | **PASS** - owner's own look: shirt, pants and both accessories, same after respawn. |
| 3 | No fake hair or collar blocks | No `HG_Collar`, no `HG_Hair` model and no other fake welded hair, collar or dressing blocks appear on the rig in Edit or Play. | **PASS** - final Play session frames show no fake hair, collar or welded dressing blocks on the stock R6 body. |
| 4 | No fixed jacket or white glove or shoe colours | Torso, arms, hands, legs and feet show the owner's own avatar colours; no painted fixed jacket torso, blue trousers, white gloves or white shoes. | **PASS** - final Play session frames show the owner's own colours with no fixed jacket, white gloves or white shoes. |
| 5 | Legs never pass the torso in walk or sprint | During a walk and a full sprint, every leg part stays below the torso; no leg lifts through or clips into the torso on any frame. | **PASS** - legs never pass the torso in walk or sprint. Movement re-measured in the second Play proof: sprint lean 31.6 mean / 32 peak, hips +-6, torso +-10, stride separation walk 3.48 and sprint 3.83. |
| 6 | Stock R6 walk and run visible | The stock R6 idle, walk and run animations show in Play; the legs and arms move in the stock R6 walk and run and do not look frozen or hand-posed. | **PASS** - walk and sprint show with real stride frames. Second Play proof movement re-measure: real walk speed 17.0, sprint 26.1. |
| 7 | Pickaxe swings three hits on a click | One click (or tap) starts strike 1 and runs strikes 1 -> 2 -> 3 by itself, with all three arm swings visible on `Right Arm` and no extra clicks needed. | **PASS** (second Play proof, after the `970bd20` `Right Shoulder.C0` fix) - one click ran strikes 1 to 3 with contacts logged, the arm raised at each contact, pickaxe in hand, no trail. Frames are in `captures/r6-accept/frames-fix/` and the clip is `swing-fix.mp4` (reported; not present in this workspace). |
| 8 | No yellow trail or aura | No yellow swing trail, no `SwingTrail` part, no `HG_Slash` ribbon and no bright pickaxe aura or glow appear during or after a swing, after a respawn or after an unequip/re-equip. | **PASS** - no trail and no aura. Also no trail in the row 7 second Play proof. |
| 9 | Pickaxe stays in the right hand | The pickaxe stays gripped in the R6 right arm (`Right Arm`) through idle, walk, sprint and swing; it never drops, floats or jumps to the left hand or back. | **PASS** - pickaxe stays in the right hand through idle, walk, sprint and swing before and after a respawn and after a re-equip. |
| 10 | Swing works after a respawn | After one death and respawn, and after an unequip/re-equip, the next single click still plays the full three-hit swing 1 -> 2 -> 3 with the pickaxe in the right hand; no missing arm motion, no yellow trail and no aura. | **PASS** - after a respawn and after a re-equip, one click runs the full 1 -> 2 -> 3 swing with the pickaxe in the right hand, arm raised at each contact, no trail or aura. |

Final Play session (2026-12-16, `captures/r6-accept/final/proof.md`): all ten acceptance rows PASS and the R6 milestone is accepted. The PC chat re-pulled the frames at the exact contact times; the swing rows pass before a respawn, after a respawn and after a re-equip, with the arm raised at each contact. Proof path reported by the PC chat; not in this workspace at this update.

Second Play proof (2026-12-16): row 7 PASS after the `970bd20` `Right Shoulder.C0` fix - one click ran
strikes 1 to 3 with contacts logged, arm raised at each contact, pickaxe in hand, no trail; frames in
`captures/r6-accept/frames-fix/` and clip `swing-fix.mp4` (reported; not present in this workspace).
Movement re-measured PASS: sprint lean 31.6 mean / 32 peak, hips +-6, torso +-10, stride separation
walk 3.48 and sprint 3.83, real walk speed 17.0 and sprint 26.1. Six rows pass in Play (1, 2, 5, 6, 7
and 8); rows 3, 4, 9 and 10 remain open; milestone not accepted until all 10 pass in one real Play
session with a respawn. Proof saved at `captures/r6-accept/proof-fix.md` and `proof-fix.json`.
Two stale tests (`test_r6_audit_round3`, `test_first_two_minutes_audit`) are fixed in round 16 (3 stale assertions gone).

Dressing note: no fake hair, collar or painted-colour objects existed in the place copy, so the
mashup on the owner's screen must have come from the build script that ran before `5f83ead`. The
repo `BlockyBody.luau` and `StarterCharacter.rbxmx` are clean. The repo holds no current v700 place
description or export; `captures/snapshots/` has only the 12 Dec binary snapshots `beta-v393.rbxl`
and `beta-v394.rbxl`, so the saved place could not be read here. `SAVE-LOCK.md` records BETA saved
v700 at 03:21 UTC, not published (published stays v681). The dressing could still live in the
saved place's old `ServerScriptService.BetaServer.BlockyBody` script source, in an older
saved/published version (v681 is from 2026-12-15 19:01 UTC, before `5f83ead`), or in an old
Studio/Team Create window or version history/backup of that old script.

Rounds 4 to 20 landed at 04:08 to 06:24 UTC (`0c107c6`, `4dc0e64`, `9516ca8`, `b532360`, `f52a938`,
`ae6dc65`, `58a4cea`, `c0b5389`, `549f006`, `7c29585`, `0e00785`, `accd749`, `792184c`, `c71c615`, `0dc7489`, `3398d9b`, `849d4d4`) and the
PC Play swing fix `970bd20` landed at 04:32 UTC; all are verified in `docs/R6-REBUILD-AUDIT-20.md`. Row 7
is now PASS in the second Play proof. The final Play session report (`19bfead`, 06:40 UTC) records
all ten rows PASS, including rows 3, 4, 9 and 10, and accepts the R6 milestone; the reported proof
path is `captures/r6-accept/final/proof.md` (not present in this workspace or origin). Round 16 fixed
the two stale test files (`test_r6_audit_round3`, `test_first_two_minutes_audit`); the full suite runs
1619 tests with only the 8 known baseline failures and 4 skips. The 20-round R6 rebuild audit is
complete; the map-wide 20-round plan is in `docs/MAP-AUDIT-R6-CLOSE.md` and its round log is NOT
STARTED (empty; proof artifacts confirm before round 1). Build chat's map pass 2 rounds 1 to 11 landed
in `docs/MAP-AUDIT-R6.md` (`530e8b2`, `8a84028`, `05d90a9`, `a3691d5`, `428cc59`, `7adf87f`, `74b22f1`,
`7e04648`, `6c06e10`, `7e8cc2c`, `0432c0a`) with tests but no Studio/Play proofs or capture folders.

### Play proof protocol (2026-12-16 04:14 UTC)

Every Play proof for this R6 acceptance gate follows `docs/PLAY-PROOF-PROTOCOL.md`: one Studio call
at a time; one Play pass per proof; pull only 5 frames per clip; stop and report
"Studio not answering" after two timeouts instead of retrying; never run two chats in Studio at
once; save every proof under `captures/<name>/` with the clip name, frame names and a short JSON of
what was seen. No acceptance row passes without that saved proof.


## Round 1 starting points

These are real repo records, not new findings or guesses.

**Repo-desk round 1 inputs:** the static code findings with file, line, why and fix, plus the
last-20-commit open-record check, are in `docs/MAP-AUDIT-20-ROUND-1-INPUTS.md` (2026-12-15 23:05
UTC). The build chat owns the round 1 heading and fixes.

- **Base is BETA v683, not published.** Saved 21:01 UTC, confirmed 21:38 UTC; published stays v681
  at 19:01 UTC; next save makes v684. Four `HG_Cast` townsfolk restored from v674 (Sela Rook, Bram
  Oakes, Mira Vell, Tarn Ash), each 8 parts. Runtime doors build in `Workspace.HG_TravelDoors` at
  `(4022, 0.6, 802)` and `(4022, 0.6, 816)`, both with `TravelPrompt`; 0 script errors in 292
  console lines. No current part list or snapshot here.
- **Map sweep totals are v678 only.** Parts 25,930 -> 25,847 and enabled lights 509 -> 502 after
  removing old `Workspace.Props` (old snapshot: 50 parts, 7 PointLights, about 3,910 studs from
  spawn), one orphan giant crown and two stray figurines. v683 restored four `HG_Cast` townsfolk
  after the v678 removal; no newer part or light total is recorded. We have no evidence on the
  orphan crown or the figurines in this repo; the board asks Boofy for paths or before pictures.
- **Tree canopy fault is fixed in code, open until the owner's eyes.** 39 spots in `TreeSpots.luau`
  are owned by `RusticForms`; old 20-tree loss and sideways moves were fixed at `3b69dc1`; 23
  leftover `Layered` canopy parts in `HG_HangingGardens`, `HG_LaneGarden` and
  `HG_SwitchbackMistGarden` remain wrong; no Play part export check has run here. The studio
  `crownSpot` guard can put a crown over a leftover trunk or any pole named "trunk" because it does
  not read `TreeSpots`.
- **W02/W03 recorded open faults from 12 Dec, not rechecked here.** W02 spawn floats 108 studs above
  the floor and sits inside a rock face; all 8 `HG_Warp_*` markers are inert; W03 `BuildState` is
  stale ("Link skeleton. Map not built."); W03 `Terrain_HG` is an empty folder; `Mundane_Lion`
  (17 parts, unanchored) with Health, Animate and 1918-line Freecam remains in both places; W02 has
  three duplicate `HG_Hollow_Sway` scripts, mesh kit stored three places and duplicate 499-line
  build modules. These are recorded, not confirmed in a newer save.
- **Place contract: 18 locked rows, but evidence gaps.** All 18 rows in the main table are `locked`;
  the evidence table covers 12. Ten of those 12 name no capture file, and `bare-hands-mine` says
  "not saved in the place yet". Pass 153 also says the `OreNodes.start()` requirement does not stand
  for W02 and W03 until the owner rules on `SeamTier`.
- **Missing captures and missing current evidence.** `captures/p90/07-cards.jpg` is not in the repo;
  `captures/p148/bar.jpg` is absent; the p155 pose pictures and `captures/p159` are absent; the
  v683 proof frames named `captures/cast-restore-*.png` have no file in the repo; only old v393/v394
  snapshots exist. The map sweep before/after pictures are not here.
- **Pickaxe arm fault is fixed in code but has no Play clip here.** `1ef6947` makes the R6 shoulder
  swing visible after the Animator; `PickaxeMotorChain.ENABLED = false` at
  `shared/PickaxeMotorChain.luau:55` and pass 159's motor-chain reading remain history. Our scope
  includes the pickaxe look and motion, not Boofy's geometry.
- **Card UI gaps are measurable.** `docs/CARD-UI-RULES.md` records every card frame is the same gold
  so rarity does not read; our card is 58 x 70 with a 9 px rarity word and 13 px name, against the
  page's 72 x 88 target, 16 px name and 12 px minimum label. Card art itself is parked.
- **Parked mine floor fault.** The mine floor near the seams still drops the character
  (`docs/day/2026-12-15.md`, `crater-no-hole`); the mine is parked, so round 1 records it and leaves
  it alone. Known repo reds not counted as map faults: `test_every_push_posts` historical heading
  misses, `test_ui_contract` font-size row (`HudButtons` 11 px against a 12 px floor), and the
  final QC baseline reds named above (`test_module_contract`, movement baseline, clip-spec,
  crater guard, project tree and pickaxe tests). The `test_save_safety` FootDust shadow red is
  closed by `c5469fa`, and the count mirror is fixed in this pass.
