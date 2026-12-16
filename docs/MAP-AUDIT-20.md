# MAP-AUDIT-20 - evidence base for rounds 1 to 20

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
| 15 |  |  |  |  |
| 16 |  |  |  |  |
| 17 |  |  |  |  |
| 18 |  |  |  |  |
| 19 |  |  |  |  |
| 20 |  |  |  |  |

## Repo-desk check after rounds 2 to 11 (2026-12-16 01:14 UTC)

Static repo check of rounds 2 to 11 (`18fbc0e`, `60af8a8`, `4c82fa3`, `04885bb`, `e4d83b9`, `db6a057`,
`040d13a`, `920ef36`, `d3d04e2`, `495e803`, `a7c1c1b`, `e0d5b84`) on `origin/main`. No game code
changed, no Studio read and no Play run.

| round 1 finding | state after round 7 | evidence |
| --- | --- | --- |
| A1 G key double-owned | fixed in round 2 | `client/QualityClient.luau:125` owns G; `client/GearPanel.luau:304` now owns K; both handlers return on `UserInputService:GetFocusedTextBox() ~= nil`; `test_round2_audit` checks G/K owners and focus guards |
| A2 Q key three owners | fixed in rounds 2-3 | round 2 removed Q from `ToolInput`; round 3 moved party rotation from Q to R in `client/GirlCardsClient.luau:547` with a focused-textbox guard, leaving Q to `server/PhysicalMining.luau:584` TakePrompt; `test_round3_audit` checks key ownership |
| A3 LOW quality restore | fixed in round 2 | `client/QualityClient.luau`: saved shadow/light tables, exact `Enabled` restore, late part/light tracking, no 4,000-part cutoff, restore on HIGH and player removal; `test_round2_audit` checks saved tables, restore and `DescendantAdded`; round 3 also clamps the settings panel to `min(320, screen - 24)` |
| A4 toast hide race | fixed in round 2 | `client/VillageReveal.luau`: `toastToken`, tokenized `hide(token)`, `cancelFades`, token check in the delayed hide; no engine timing test exists yet; round 3 clamps the toast to `min(320, screen - 24)` |
| A5 reveal skip leak | fixed in round 4 | `client/GirlCardsClient.luau`: `skipConn` sits beside `cinemaConn`, disconnects and clears in `endReveal` and before a new reveal, and skip input ignores a focused text box; `test_round4_audit` guards it |
| B1 PlayerMoves per-frame probes | fixed in round 7 | `client/PlayerMoves.luau`: one cached `RaycastParams` per character, vault probed only on jump intent while grounded and moving forward, climb probe at most 10 Hz keyed by facing direction and cleared on spawn/removal; `test_round7_audit` guards it |
| B2 ToolInput per-frame rewrites | fixed in round 5 | `client/ToolInput.luau`: event-driven `sync()` with no Heartbeat, hooks added tools, restores spyglass FOV on off/unequip/removal, writes shield colour only on change; `test_round5_audit` guards the wiring |
| B3 dead HGFootIK loop and unwired FootIK | fixed in round 10 | `client/HGFootIK.luau` connects its loop only while `HG_RigIK` or `HG_FootIK` is true, watches those BoolValues and reads them once per active tick; `FootIK.luau` stays an unwired pure library per `docs/FOOT-IK.md` with start/stop cleanup; `test_round10_audit` guards both |
| B4 three world-motion loops and scans | fixed in round 11 | `client/WorldMotion.luau` ticks about 8 Hz and no longer rescans on movement; `client/WorldMotionClient.luau` merges creature discovery into one startup scan and adds streamed parts through `DescendantAdded`; `client/CreatureIdle.luau` collects once at startup and recounts on an added wanted creature; `test_round11_audit` guards it; round 12 inspects residual overlapping wind/Head writers |
| B5 PickaxeJuice hot path | fixed in round 8 | `client/PickaxeJuiceClient.luau` pools two Sounds on the character root, gates impact prints behind `DEBUG = false`, and reads CollectionService-tagged GemCores through a short table; `server/PhysicalMining.luau` tags spawned cores; `test_round8_audit` guards it |
| B6 RushHud per-frame rewrites | fixed in round 6 | `client/RushHud.luau`: RenderStepped replaced by attribute-driven `refresh()`, cached change checks, bounded 0.25 s tick only while open; `test_round6_audit` guards it |
| B7 GirlCompanions rebuild and leak | fixed in round 9 | `client/GirlCompanions.luau` reuses cards by party key, draws art only when the signature changes, keys `smoothed` by slot and clears it on rebuild, returns early from RenderStepped when cards are off and guards B while a text box is focused; `test_round9_audit` guards it |
| C1 fixed-width phone panels | fixed in round 3 | `GearPanel` clamps to `min(352, screen - 24)` with 44 px targets; `QualityClient`, `VillageReveal`, `RushHud`, `PickaxeJuiceClient` and `DeepWellClient` reflow to the viewport; `test_round3_audit` checks clamps |
| C2 mojibake text | fixed in round 2 | no U+00C2 or U+FFFD in `projects/hidden-gems-beta/src/**/*.luau`; ASCII dashes in `RushHud`, `VillageReveal`, `CardArt`, `Claim`, `GirlCards` and `Pickaxe`; `test_round2_audit` guards |
| C3 SprintBar 11 px | fixed in round 4 | `client/SprintBar.luau:34` is 14 px, label 44 x 18 px; `scripts/test/test_ui_contract.py` font check now includes SprintBar; `test_round4_audit` guards both; the read-only `HudButtons` 11 px row is still the only UI contract red |

Also landed before round 2: `60af8a8` at 23:14 UTC adds `shared/StancePose.luau` and
`client/StancePoseRunner.luau` so C stance visibly poses the stock R6 body; `test_stance_pose.py`
passes, and there is no Play proof in this workspace.

Full suite on `origin/main` at 01:11 UTC (through round 7, `python3 -m unittest discover -s
scripts/test`): **Ran 1471 tests in 83.269s, FAILED (failures=21, skipped=4)**. Rounds 8 to 11
landed after that and their focused guards pass (`test_round8_audit` 3, `test_round9_audit` 4,
`test_round10_audit` 2, `test_round11_audit` 3); the full suite was not rerun after round 11 in
this pass. The 21 failures at 01:11 are movement baseline note drift (`test_backward_walk`,
`test_baseline`), clip-spec numbers (`test_clip_spec`), count mirror (`test_count_mirror`: README
says 1269, suite ran 1471), heading history (`test_every_push_posts`: 23 earlier commits),
`test_module_contract` (Mining differs from the recovered file), pickaxe tests
(`test_pickaxe_assets`, `test_pickaxe_ik`, `test_pickaxe_motor_chain`), `test_project_tree`, and
`test_ui_contract` (read-only `HudButtons` 11 px). They are recorded here, not fixed in this pass.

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
  round 2 baseline reds named above (`test_module_contract`, movement baseline, clip-spec and
  pickaxe tests). The `test_save_safety` FootDust shadow red is closed by `c5469fa`.
