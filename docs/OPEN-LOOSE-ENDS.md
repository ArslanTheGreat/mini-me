# OPEN LOOSE ENDS - the sweep queue

Ranked build-chat list by what a player notices: `plans/STATE-2026-12-14.md`, under `Tomorrow`.

Sweep on 2026-12-15 of tracked files. Ignored: `captures/`, `extracted/`, and the older
`projects/hidden-gems` project. Searched for `TODO`, `FIXME`, `HACK`, `XXX`, `PARKED`,
`DISABLED = true`, flags set false with a comment, and comments that say a pass, button or
module was skipped, not built or not wired. Intentional runtime skips and guard tests are not
loose ends. Counts after the R6-only follow-up (2026-12-16 02:15 UTC): **Master 4 open**,
**Boofy 6 open**, **build chat 9 open** (2 closed by MAP-AUDIT-20, 1 closed by the Landing wiring),
**repo desk 0 open and 9 closed**. Total **19 open, 12 closed**.

## Master (4 open - shortest list)

| file:line | what it says | status | the one step that closes it |
| --- | --- | --- | --- |
| `plans/QUEUE-BUILD.md:55` (also `QUEUE-BOOFY.md:57`, `QUEUE-STUDIO.md:96`, `QUEUE-REPO.md:152`) | Chibis, all card art and the mine are parked for the owner's word. | open | Master unparks a named item, or sends the new card images. |
| `projects/hidden-gems-beta/src/shared/Config.luau:168` (values at `198`, `207`, `214`, `220`) | Economy keys marked PROPOSED wait for the owner's word. | open | Master gives or approves each value; build chat removes the PROPOSED mark. |
| `plans/QUEUE-BUILD.md:52` | Draw calls and triangles wait on one minute of the owner's phone with the performance overlay. | open | Master sends the two overlay numbers. |
| `plans/STATE-2026-12-14.md:47` | The rejoin save proof waits on a published test place and Master's word. | open | Master follows `docs/PUBLISH-AND-REJOIN.md`: says publish, publishes, then says go. |

## Boofy (6 open)

| file:line | what it says | status | the one step that closes it |
| --- | --- | --- | --- |
| `projects/hidden-gems-beta/src/client/HudButtons.luau:7` (also `357-361`) | PARTY and MAP are not built, so they are drawn disabled and say SOON. | open | Boofy builds the two panels, or Master says remove the buttons; remove the `disable` calls. |
| `projects/hidden-gems-beta/src/client/VillageSnipeHud.luau:287` | A button that is not built yet shows SOON in place of its icon. | open | Remove the last `Soon` button after PARTY and MAP are real or gone. |
| `projects/hidden-gems-beta/scripts/make_hud_atlas.py:4` | Until the atlas is uploaded, the client uses a Roblox placeholder texture for the four currency icons. | open | Upload `assets/hud/currency-atlas.png` and give its asset id to the client. |
| `projects/hidden-gems-beta/src/client/HudClient.luau:34` | `ICON_IMAGE` is still `GuiImagePlaceholder.png`. | open | Set `ICON_IMAGE` to the uploaded atlas id; the rects already match. |
| `docs/ASSET-REGISTER.md:74` (row at `25`) | No free beetle body was found; the row says look again next pass for beetle, stag beetle and insect. | open | Run that toolbox search and record the result, or keep the 11-part shell. |
| `docs/ASSET-REGISTER.md:76` (row at `34`) | No free rope was found; the row says build our own or reshape the 36-triangle bridge. | open | Search rope coil and rope railing, then record a pick or build our own rope. |

## Build chat (9 open, 3 closed)

| file:line | what it says | status | the one step that closes it |
| --- | --- | --- | --- |
| `projects/hidden-gems-beta/src/shared/WalkClip.luau:3` | PASS 187: PARKED; do not tune this file and do not require it. | open | Remove the parked module and its references and tests after checking no require, or move it out of `src` as a record. |
| `projects/hidden-gems-beta/src/shared/PickaxeMotorChain.luau:55` | `PickaxeMotorChain.ENABLED = false`; the motors did not move the arm in this build. | open | Find a build where the motor moves the arm, set `ENABLED = true` with Play proof, or delete the chain and its docs. |
| `projects/hidden-gems-beta/src/shared/Config.luau:234` | `Config.savePlots = false`; claim plots live in session memory only. | open | With DataStore on for a published place, set `true` and prove plot save and restore once. |
| `projects/hidden-gems-beta/src/server/Claim.luau:452` | Plot persistence is behind `Config.savePlots`; it is false for now so Studio works without DataStore. | open | Same step: flip `Config.savePlots` after publish, prove restore, and update this comment. |
| `projects/hidden-gems-beta/src/shared/Ultimate.luau:69-71` | Verdant, Gale and Radiant have `wired = false` and say "Not wired yet." | closed `6dc44bf` | All six families are `wired = true`; `Ultimate.WIRED_FAMILIES = 6`; `test_ultimate` and `test_verdant_roots` guard it. |
| `plans/SAVE-REJOIN.md:45` (functions at `src/server/Save.luau:280,290`) | No file calls `Save.leave`; `Save.flush` is now bound once to `game:BindToClose` from `VillageCavern.start()` through `Save.bindShutdown()`, so a player who leaves without an action write still keeps only the old save until PlayerRemoving is wired. | open | Connect `Players.PlayerRemoving:Connect(Save.leave)`, then prove the no-action leave and the shutdown flush in Studio Play. |
| `plans/SAVE-REJOIN.md:70` | The DataStore key has no session lock; two servers can load the same revision before either writes. | open | After Master's word, add a metadata lock inside `UpdateAsync` with an expiry, then test the second-server rejoin. |
| `docs/LANDING.md:85` | Landing rules were not wired into a client and never ran in the engine. | closed | `VillageCavern.start()` calls `Landing.start(player)` for every player and on join; `BetaClientLink` calls `Landing.client(player)` on join; `test_landing_wire.py` guards both. Real Play proof is still owed: small/medium/heavy tiers, fall damage, `HG_HealthFlash` attributes, 4.0 s respawn, `profile.deaths`. |
| `docs/PARKOUR.md:110` | Parkour is not wired into a client and never ran in the engine; no pose or picture. | closed `6dc44bf` | `PlayerMoves` requires `Parkour`, makes one `Parkour.new()` state and calls `Parkour.step` once; `test_vault_wire`, `test_climb_crouch` and `test_stance_pose` guard the call site. Play proof is still owed. |
| `projects/hidden-gems-beta/src/shared/Roster.luau:156` | A comment calls the colours placeholders until the operator's table lands, but the table below says it is already copied from `research/cards/palettes.json`. | open | Delete or update the stale sentence after one check that the palette table is final. |
| `projects/hidden-gems-beta/src/shared/LocomotionSet.luau:80` | A comment says a later pass can recheck the measured ground-speed rates. | open | Re-measure walk and run ground speed in Play, then update the table or remove the note. |
| `plans/STATE-2026-12-14.md:46` | The v635 movement source snapshot is still owed; the repo file is older than the place. | open | Build chat exports the six v635 files into `baseline/movement-v635`; `baseline.py restore` and the backward-walk test then pass. |

## Repo desk (0 open, 9 closed)

These rows are kept as the record; the fixes landed today and none was deleted.

| file:line | what it said | status | what closed it |
| --- | --- | --- | --- |
| `README.md:86` and `projects/hidden-gems/progress.json` | The count mirror still read 1510 after `test_r15_rig_support.py` made the suite 1511. | closed 2026-12-16 01:42 | `maintain.py --write --ack-source --tests 1511`; README and the feed read 1511 and `maintain.py --check --tests 1511` passes. |
| `README.md:86` and `projects/hidden-gems/progress.json` | README and the feed said 1269 tests while the suite ran 1510. | closed 2026-12-16 01:30 | `maintain.py --write --ack-source --tests 1510`; README and the feed read 1510 and `maintain.py --check` passes. |
| `docs/DEPLOY.md:1` | The deploy doc named bare folders and lacked setup and build steps; old lines called nine place scripts later work not yet in the repo. | closed `2cff9a4` | Rewritten as 8 numbered steps with full paths and `test_deploy_doc.py`. |
| `projects/hidden-gems-beta/default.project.json:20` | The client folder key was `Client`, while the place and guards name `BetaClient`. | closed `f2306e4` | Renamed to `BetaClient`; `test_project_tree.py` now guards the tree. |
| `scripts/place_scripts.py:1` | There was no tool to read scripts out of an `.rbxlx` place and compare them with `src`. | closed `4e7dffd` | Added the comparison tool and 6 tests; repo build reads `126 scripts: 126 same`. |
| `scripts/test/test_all_luau_parse.py:1` | There was no Luau parse guard on the 126 source files. | closed `d249b4f` | Added the parser guard and 3 tests; it catches a reserved table key and scans 126 files with 0 syntax errors. |
| `scripts/test/test_day_page.py:64` | The relative `--write` test hardcoded the 2026-12-14 page and would rewrite it when a newer page existed. | closed `a4c65a4` | The test now writes the newest day page, so older pages stay untouched. |
| `scripts/src_sync.py:1` | Build-chat code could not reach this repo, so `src` lagged the place. | closed `1ca0595` | Added the all-or-nothing patch bridge under `src` and 4 temp-tree tests. |
| `docs/PUBLISH-AND-REJOIN.md:1` | The publish gate and rejoin proof had no runbook. | closed `ce1c996` | Added the 65-line numbered runbook; only Master publishes. |
