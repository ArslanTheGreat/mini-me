# QUEUE-REPO - this side's list

Three lists: DONE, NOW, NEXT. The first NEXT job starts the moment NOW finishes. Nothing here
waits on the owner's message or on `BOARD-BOOFY.md`.

The rules are one row each in `docs/STANDING-RULES.md`: never-stop, never-idle, two-clocks,
read-before-save, one-real-proof, builders-word, both-sides, every-push-posts. Read them there;
this file does not copy them. This side does not edit `src`: the build side owns the fix.

**Place facts from Boofy (2026-12-15 21:34 UTC) and SAVE-LOCK (21:38 UTC):** BETA saved **v683** at 21:01 UTC, confirmed 21:38 UTC (four `HG_Cast` townsfolk restored); published stays **v681**. The two travel doors are not saved objects: `Workspace.HG_TravelDoors` builds them at runtime at `(4022, 0.6, 802)` -> `107283362385679` and `(4022, 0.6, 816)` -> `86033568702773`, each with a `TravelPrompt`. Do not ask again. `FieldBag.luau:171` price and buy gate is Boofy's fix; our `Config` `pick_up` row (Stone Pickaxe, 250 Shards, 20 Glimmer) is agreed.

## DONE

- The place contract: `docs/PLACE-CONTRACT.md`, five rows, all locked.
- The UI contract: `docs/UI-CONTRACT.md`, fourteen rows, with `bag-starts-closed` and
  `pickaxe-required` green.
- The bag and pickaxe diagnosis: the bag is built closed, and `pickaxeInHand` refuses the cut with
  no pickaxe.
- The board posts: each push from this side lands as a heading on `BOARD-BUFFY.md`.
- The standing rules doc: `docs/STANDING-RULES.md`, one row per rule, with a check that fails on a
  missing rule or a silent board.
- Keep the boards true: `scripts/post_heading.py` posts a heading, and
  `scripts/test/test_every_push_posts.py` fails on a work push with none.
- The place-snapshot diff tool: `scripts/place_snapshot.py` takes a part snapshot and diffs two, so
  a wipe is seen before a save. `SAFE` and `WATCH` pass, `WIPE` exits 1.
- The four queue files: `plans/QUEUE-BUILD.md`, `QUEUE-STUDIO.md`, `QUEUE-REPO.md` and
  `QUEUE-BOOFY.md`, each with DONE, NOW and NEXT, each linking the standing rules.
- The queue check: `scripts/queue_check.py` fails on a missing queue file, a missing list, or an
  empty NOW beside work in NEXT. `scripts/test/test_queue_check.py` proves it can fail.
- The save gate: `scripts/place_snapshot.py gate` reads `SAVE-LOCK.md`, and acknowledges a save only
  when a snapshot was taken under that lock, an after snapshot exists, and the diff is not a wipe.
- The card build sheet: `docs/CARD-UI-SPEC.md`, every font and pixel the build side needs, the
  rarity cue in five rows, the bottom bar and the bag, and the seven-line done test.
- The card and bag reference study: `docs/CARD-UI-RULES.md`, nine Roblox screens and two non-Roblox
  ones, the numbers we can defend, the type scale (16 px name, 12 px label, BuilderSansBold), a
  rarity cue that is not gold, the bottom-bar layout and every place our cards break it.
- The claim-aware heading check: `scripts/test/test_claim_heading.py` fails while a claim is open and
  the newest heading does not name it in its first line; `scripts/post_heading.py` now refuses a
  topic that ignores the open claim before it writes, inserts above the first heading on the real
  board shape (no title block), and `scripts/test/test_post_heading.py` guards both. No game code.
- The asset register: `docs/ASSET-REGISTER.md`, 17 rows of things we build or need, each with two
  real Creator Store candidates checked against the toolbox API on 12 Dec 2026, free or paid, and a
  judgement. 15 of 17 rows have a usable free asset. Rule row `asset-first`.
- The daily one-page state file: `docs/day/2026-12-12.md`, one page, tables only - what each side
  did, what is running, the numbers, and what is not done.
- The claim on Boofy's half: `plans/BOOFY-CLAIM.md` takes the promenade riser, the floating parts and
  the rock skirt while his board is silent, posts it on `BOARD-BUFFY.md` before any edit, and names
  what not to touch and when it goes back. Rule row `take-his-half` with a check behind it.
- The report to Boofy: one heading above his 14:55 entry on `BOARD-BOOFY.md`, with our three saves
  (v365, v366, v367), the swing proof, the creature walks, his item 5 left open and our two
  questions repeated. Pushed `1e52668`; 18 headings, 0 older headings lost.
- The weekly roll-up: `docs/WEEK-2026-12-07.md`, one page, the week's eleven place versions and the
  commit that holds each, what changed for a player, what is still open, and the eight honest gaps
  (two closed on 2026-12-15).
- The save gate's missing half: `place_snapshot.py take` reads `<dir>/parts.json` when no `--parts`
  is given, and refuses with nothing stored when that export is absent; `gate` names a missing before
  or after snapshot, so no save can be called passed without a part list either side of it. The hole
  that lost the v369 proof is closed. `a4053b9`
- The proof contract: `docs/PROOF-CONTRACT.md`, four rows - the arm swing, the creature walk, the
  lion and the lantern-up-first rule - each with its reading, its commit and what it does not prove.
  `scripts/test/test_proof_contract.py` fails on a commit that is not in this repo, on a row with no
  number, and on an empty gap. `b7dc2eb`
- The CC0 pickaxe: `docs/ASSET-REGISTER.md` now records the grab3d file - CC0 1.0, 5,640 triangles,
  514 KB GLB, direct link - so nobody places it unrecorded. It is a source, not a landed job, and it
  waits for the grip and a Play reading. `b7dc2eb`
- One test count: README and the feed both said 781 while the suite ran 851; both now read the number
  the suite ran, and `maintain.py --ack-source --tests 851` recorded the build side's source and prose
  at `843add16e184`. No test was loosened. `960ecc2`
- The daily page for 13 Dec: `docs/day/2026-12-13.md`, the six versions saved today with their
  commits, what a player gets, the open list and the honest gaps - draw calls and triangles still
  unreadable, v369 with no ACK, and two capture folders the queues name but the repo does not hold.
- The freed lock: `scripts/lock_check.py` read the two times before the holder, so a released lock
  (`HOLDER: nobody`, a dash for each time) exited 2 on its normal end state. It now reads `nobody`
  first and prints `LOCK FREE`, with a check behind it.
- Pass 146 and pass 142 on the board: one heading with BETA v378, `bcf758d` and `b5cb28b`, the
  flicker list at 0, and one honest line each on what Play showed and what was Edit only.
- The pickaxe in the register: licence CC0 1.0, sha256, Model 90558398660798, MeshPart
  135832411190704, and BUFFY as the one who placed it at `b5cb28b` - recorded first at `b7dc2eb`.
- The daily page: `docs/day/2026-12-13.md` now carries BETA v378 and pass 142, and is updated every
  pass. Draw calls and triangles are marked as not available yet, with the reason, and no number.
- The count tool narrowed: `maintain.py --write` rewrites only the one mirror line it owns, and
  `test_maintain.py` proves an old feature line and an older check line keep their number.
- The lock cannot be taken twice: `lock_check.py take --holder NAME` refuses another name and
  refuses a second take by the same one; a stale lock is taken over with a line that says so.
- Pass 143 on the board: BETA v380 with all four hashes, and the `CreatureLife` spawn bug written in
  one line so it can be found again. A heading also went to `BOARD-BOOFY.md`, so no board is silent.
- The owner's bag rule in the page and the test: the bag is `min(340, screenWidth - 24)` (296 at
  320) and every close button, on every panel, is 100 x 26. Two rows are red on the build side
  with their real numbers: a fixed 340 with no clamp, and a 44 x 44 HUD close.
- The failure sort: 5 light tests, 1 HUD light row and 8 missing headings are not this side's; the
  two bookkeeping failures (claim naming, silent board) are fixed.
- The state page for 13 Dec with passes 141 to 147, nine place versions and the hash for each - and
  the finding that `captures/p145/FLICKER-ARCHITRAVES-SHOPFRONT.md` is not on `main` at `2eac75b`.
- Pass 148 on the board: BETA v381 and W02 v31 with both hashes, and the plain line that W03 was
  not saved, so the editor rebuild must never be read as the place.
- The W03 wall in the contract: four measured bands, two far slabs rebuilt, and the one number that
  is a copy - a depth of 10 from `WallN_E`, against the owner's 18 with a measured replace.
- The six light tests rewritten to the player's own screen, each new name saying what it proves,
  with no assertion loosened and no test silenced.
- The state page for 13 Dec with v381, v31, W03 at v35 and its uncertainty, pass 145's numbers from
  the board, and 3 red tests each named with whose they are.
- The heading check, honest about history: it starts at 13 Dec 03:06, and the eight 12 Dec misses sit
  in a closed, dated list that a test holds true.
- The UI contract with a `state` column, all 16 rows `locked` and green once the build side's shared
  `CloseButton` and screen-clamped bag landed.
- A five-line `docs/START-HERE.md`, so a new reader knows `src` is ours, the place is Boofy's and the
  day page is the one link to what is true.
- Pass 149 on the board and in the page: W03 v39 and W02 v32, and the two far wall slabs' depth as
  the one number the owner's word and the place disagree on - 18 against the measured 10.
- The place-file reader pinned and proved: `scripts/setup_tools.sh` (commit `76f20ef`) installs
  `rhr` 1.0.0rc1 beside `luau-lsp` 1.70.1, and `rhr layout` on the snapshot export
  `captures/snapshots/beta-v394.rbxl` read 54 roots, 26,836 instances, 0 unreadable, 0 unmapped,
  0 name collisions, 0 class mismatches (beta-v393 the same), with the built
  `Hidden Gems.rbxlx` at 6 roots and 192 instances; exit code 2 is only "no UI to draw";
  `scripts/test/test_place_reader_pin.py` guards the pin and the snapshot record.
- The parked-item check: `scripts/test/test_parked_items.py` fails when a mine word appears in a
  queue's DONE, NOW, NEXT or Later outside its PARKED section; built in `75f6fe7`, moved from NOW
  to DONE on 2026-12-15.
- The `luau-lsp` list: handed to the build chat on 2026-12-15 (it fixes our files and posts the
  list on `BOARD-BUFFY.md` if it is not there yet); not repo-desk work.
- The save-commit gap: five BETA saves now cite real commits already in this repo (v300 `30fd8b5`,
  v308 `9c83cd7` with board `273e0f0`, v332 `8e7e2b2` with source `cda8b36`, v365 `a788a5e`, v366
  `8c1bdca`); the missing capture notes `captures/p143/LEFTOVERS.md` and
  `captures/p144/LANTERNS-SEAMS-FLICKER.md` now exist, rebuilt from commits and board records;
  `docs/WEEK-2026-12-07.md` and `docs/SAVE-ACKS.md` cite them, and `scripts/test/test_save_gap.py`
  guards the links and the real commit hashes. No game code.
- The p145 capture record: `captures/p145/FLICKER-ARCHITRAVES-SHOPFRONT.md` now exists, rebuilt
  from `533763f`, the 00:38 and 01:19 board headings and the pass 146 capture; it marks the
  architrave reading as superseded by pass 146, records the cutting-house nudges as Edit only (the
  01:19 correction), and `docs/PLACE-CONTRACT.md` now points at it; `scripts/test/test_save_gap.py`
  guards it. No game code.
- The p148 bar capture reference: `docs/PLACE-CONTRACT.md` row `ultimate-cap` cited missing
  `captures/p148/bar.jpg`; the row now says no capture exists and keeps the Play-read text, and
  `scripts/test/test_place_contract.py` checks every explicit capture path in the contract evidence
  table and proves a missing path fails. No game code.
- The p155 and p159 swing capture references: `docs/PICKAXE-SWING-BLOCKER.md` no longer cites
  missing `captures/p155` pose pictures or `captures/p159`; it names the two markdown files that do
  exist in `captures/p155`, says the pictures are not in the repo, keeps the measured numbers, and
  `scripts/test/test_pickaxe_blocker_captures.py` checks every explicit capture path in that page
  and proves a missing path fails. No game code.
- The map-audit loop rule: Master's permanent 20-round whole-map audit rule is in
  `docs/STANDING-RULES.md` (`map-audit-loop`) and `docs/MAP-AUDIT-LOOP.md`, guarded by
  `scripts/test/test_map_audit_loop.py`; the log is one `map audit round N of 20` heading per round
  on `BOARD-BUFFY.md` with Roasted, Fixed, Verified and New problems, the queue item type is
  `MAP-AUDIT-20`, and `BOARD-BOOFY.md` carries the rule and the proposed audit split for Boofy. No
  game code.
- The p90 card capture reference: `docs/CARD-UI-RULES.md` and `docs/WEEK-2026-12-07.md` no longer
  cite missing `captures/p90/07-cards.jpg`; both keep the quoted card measurements and say the p90
  still is not in this repo, and `scripts/test/test_card_ui_rules_captures.py` checks every
  explicit capture path in `docs/CARD-UI-RULES.md` and proves a missing path fails. No game code.
- The MAP-AUDIT-20 evidence base: `docs/MAP-AUDIT-20.md` records Boofy's 22:32 UTC split answer,
  what is ours, his map work and parked-work boundaries, the evidence sources and missing evidence,
  the empty round 1..20 log table, and real Round 1 starting points; `docs/MAP-AUDIT-LOOP.md`
  records the agreed split. No game code.
- The MAP-AUDIT-20 round 1 repo-desk inputs: `docs/MAP-AUDIT-20-ROUND-1-INPUTS.md` lists 15
  static code findings in our files (file, line, why unacceptable, concrete fix) - `G` and `Q` key
  clashes, Quality LOW shadow/light restore bug, core toast race, skipped reveal connection leak,
  PlayerMoves per-frame probes, ToolInput per-frame rewrites, dead HGFootIK loop and unwired FootIK,
  duplicate world-motion loops and repeated full scans, PickaxeJuice per-hit sound/print and
  per-core-pop full scan, RushHud per-frame rewrites, GirlCompanions double rebuild/art draw and
  smoothed leak, fixed-width phone overflow, mojibake text, and the 11 px SprintBar label - plus the
  known open bugs and missing proof recorded across the last 20 commits; linked from
  `docs/MAP-AUDIT-20.md` Round 1 starting points. No game code, no Boofy files.
- The MAP-AUDIT-20 rounds 2 to 11 repo-desk record: checked `18fbc0e`, `60af8a8` and rounds 3-11
  (`4c82fa3`, `04885bb`, `e4d83b9`, `db6a057`, `040d13a`, `920ef36`, `d3d04e2`, `495e803`,
  `a7c1c1b`, `e0d5b84`) statically against the round 1 inputs - all round 1 findings A1-A5,
  B1-B7 and C1-C3 are addressed by round 11 (B3 leaves `FootIK` unwired by design; B4 has a
  residual overlapping wind/Head ownership note for round 12); recorded the check in
  `docs/MAP-AUDIT-20.md` and `docs/MAP-AUDIT-20-ROUND-1-INPUTS.md`, updated `docs/UI-CONTRACT.md`
  and `docs/CONTROLS.md`, opened `docs/day/2026-12-16.md`, and answered Boofy's 22:32 UTC and
  earlier notes on `BOARD-BOOFY.md`; no game code, no Boofy read-only files touched.
- The MAP-AUDIT-20 final QC repo-desk record: all 20 rounds and the final assessment are recorded in
  `docs/MAP-AUDIT-20.md`, `docs/MAP-AUDIT-20-ROUND-1-INPUTS.md`, `docs/UI-CONTRACT.md` and
  `docs/CONTROLS.md`; the count mirror reads the real 1510 tests and `maintain.py --check` passes;
  `BOARD-BOOFY.md` answers Boofy with his open rows. No game code and none of Boofy's 13 read-only
  files touched.
- The open-loose-ends reconciliation: `docs/OPEN-LOOSE-ENDS.md` closes the stale Ultimate and
  Parkour rows, keeps Landing and the v635 snapshot open, and records the count-mirror fix; counts
  now read 20 open and 8 closed. No game code.

- The MAP-AUDIT-20 follow-up for the R6/R15 Play finding round `5553469`: recorded the post-audit round in docs/MAP-AUDIT-20.md, updated docs/CONTROLS.md and docs/day/2026-12-16.md, refreshed the test count mirror with maintain.py and left no game code in this repo-desk pass.
- The R6-only Play proof record: the owner's Play report (rig R6, look matches, swing and
  crouch/prone show) is in `docs/MAP-AUDIT-20.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`,
  `docs/day/2026-12-16.md` and the feed; the count mirror reads 1513 and `maintain.py --check`
  passes; `BOARD-BOOFY.md` answers Boofy. The build chat's R6-only commit landed at `373db14` and
  the next entry records its static check. No game code and none of Boofy's 13 read-only files
  touched.
- The MAP-AUDIT-20 follow-up for the landed R6-only round `373db14`: verified no R15 path remains
  in `StancePoseRunner`, `StancePose`, `PickaxeSwing` or `PickaxeClip`; verified `BlockyBody.swap`
  converts a loaded R15 body to stock R6 with the player's own look; corrected the place contract,
  controls, day page, feed and loose-ends counts; 154 focused tests pass; count mirror reads 1513
  and `maintain.py --check --tests 1513` passes. No game code.
- The MAP-AUDIT-20 follow-up for the landed R6-only avatar hardening `cb4c835`: recorded the early
  `UltimateBoot` start, idempotent `BlockyBody.start`, `StarterCharacter` removal, `CharacterAdded`
  swap, no `StarterCharacter` in both Rojo projects and R15 player path removal from pickaxe grip,
  motor chain, IK, `RigPart`, `MovePoseRunner` and `MineLife`; README and feed read 1516 and
  `maintain.py --check --tests 1516` passes; answered Boofy; no game code.
- The final R6-only state record (2026-12-16 02:43 UTC): recorded the owner's Play-proven final state
  in `docs/MAP-AUDIT-20.md`, `docs/BLOCKY-BODY.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`,
  `docs/day/2026-12-16.md` and `BOARD-BOOFY.md` - real R6 `StarterCharacter` kept,
  `LoadCharacterAppearance = false`, `BlockyBody.swap` as fallback, R6-only pose and swing; noted
  that `origin/main` at `e251344` still has `cb4c835`'s remove-`StarterCharacter` code and the 8
  pickaxe reds stay open until the build chat's fix lands; README and feed read 1516 and
  `maintain.py --check --tests 1516` passes. No game code; none of Boofy's 13 files touched.
- The owner-Play fault record (2026-12-16 02:48 UTC): recorded the four open R6-only faults on
  `BOARD-BUFFY.md`, `BOARD-BOOFY.md`, `docs/MAP-AUDIT-20.md`, `docs/BLOCKY-BODY.md`,
  `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md` and `docs/day/2026-12-16.md` - `BlockyBody.luau`
  mashup dressing (`HG_Collar`, `HG_Hair`, fixed colours), `MovePoseRunner.luau` limb `C0` writes
  lifting legs through the torso, yellow swing trail in `MineLifeClient.luau` `swingArm` and
  `PickaxeJuiceClient.luau`, and pickaxe never swinging in live play; stated the earlier
  "R6-only done" claim was code-and-test checked only; no game code; none of Boofy's 13 files touched.
- The R6-only real StarterCharacter follow-up (2026-12-16 03:05 UTC, `bf3381e`): verified the beta
  project builds `StarterPlayer.StarterCharacter` from `src/world/StarterCharacter.rbxmx` (7 parts,
  6 linked `Motor6D`, no R15 parts), sets `LoadCharacterAppearance = false`, and `BlockyBody`
  copies the player's look and swaps any loaded non-R6 body as fallback; updated `docs/MAP-AUDIT-20.md`,
  `BOARD-BUFFY.md`, `BOARD-BOOFY.md`, `docs/BLOCKY-BODY.md`, `docs/CONTROLS.md`,
  `docs/PLACE-CONTRACT.md` and `docs/day/2026-12-16.md`; pickaxe tests realigned and the 8 pickaxe
  reds cleared; full suite 1516 tests with 17 failures and 4 skips; README and feed read 1516 and
  `maintain.py --check --tests 1516` passes; all four owner-Play faults stay open until the build
  chat's next push lands. No game code; none of Boofy's 13 files touched.
- The R6 acceptance gate (2026-12-16 03:07 UTC): new `docs/R6-ACCEPTANCE.md` lists the owner's 10
  real-play checks with what pass looks like; the same 10-row table is in `docs/MAP-AUDIT-20.md`
  as the acceptance gate for the R6 milestone; `BOARD-BOOFY.md` tells Boofy the gate so his work
  matches it; `docs/day/2026-12-16.md` records it. No row is passed in this workspace; the four
  owner-Play faults still block a clean pass until the build chat's next push lands. No game code;
  none of Boofy's 13 files touched.
- The repo-wide leftovers sweep (2026-12-16 03:20 UTC): swept all tracked code/text across
  `projects/hidden-gems`, `projects/hidden-gems-beta`, `toolbox`, `tools` and `scripts` plus root
  binaries for rig paint/resize, welded fake body blocks, `Trail`/`Beam`/`SwingTrail`/`HG_Slash`/aura
  objects and `.C0 =` writes; full file-and-line list is in `docs/R6-ACCEPTANCE.md` "Leftovers to
  clear" and on `BOARD-BUFFY.md`; old `MotionJuice.luau` still resizes the player rig, old and NPC
  rigs paint/weld fake blocks, old `PartyTrail`/`SwingTrail`/`PickaxeGlow`/`Beam` objects and tests
  expecting `HG_Slash`/`HG_Aura` remain, and player C0 writes outside `StancePoseRunner` remain. No
  game code; none of Boofy's 13 files touched.
- The MAP-AUDIT-20 follow-up for `5f83ead` (2026-12-16 03:28 UTC): verified the four owner-Play
  faults are fixed in the repo - `BlockyBody.luau` has only `ApplyDescription` line 119 and no
  dressing; `test_blocky_body.py` guards stock R6 and blocks beta `src` rig paint/resize;
  `MineLifeClient.luau:185` calls `PickaxeSwing.play(ch, "swing", onImpact)` with
  `startComboLoop`/`stopComboLoop` declared before `startStrike` and no `SwingTrail` pool;
  `PickaxeJuiceClient.luau` has no `HG_Slash`/`HG_Aura`/Trail/PointLight; `MovePose`/`MovePoseRunner`
  write no limb `C0`/`Transform`. Updated `docs/R6-ACCEPTANCE.md` status and post-`5f83ead`
  leftovers list, `docs/MAP-AUDIT-20.md` faults heading and 03:28 UTC repo-desk check,
  `BOARD-BUFFY.md`, `BOARD-BOOFY.md` and `docs/day/2026-12-16.md`. Focused 196 tests pass; full
  suite 1516 tests with 8 known baseline failures and 4 skips; `maintain.py --check --tests 1516`
  passes. No row passed; all 10 rows wait on the owner's one real Play run. No game code; Boofy's
  13 read-only files untouched.
- The MAP-AUDIT-20 follow-up for `516f77c` (2026-12-16 03:34 UTC): verified one click runs the
  3-hit combo `1 -> 2 -> 3` (`PickaxeClip.comboTap`/`comboStep`, `nextStage`, extra taps ignored),
  `MineLifeClient` resets on tool `Unequipped` (lines 556-562) and `CharacterAdded` (lines 608-610),
  and every respawn/re-bind block in `PickaxeJuiceClient`/`MineLifeClient` is guarded against
  rebuilding a trail or aura by `test_pickaxe_juice` (lines 199-211). Updated
  `docs/R6-ACCEPTANCE.md` status and post-`516f77c` leftovers list, `docs/MAP-AUDIT-20.md` faults
  heading and repo-desk check, `BOARD-BUFFY.md`, `BOARD-BOOFY.md` and `docs/day/2026-12-16.md`.
  Focused 198 tests pass; full suite 1518 tests with 8 known baseline failures and 4 skips;
  `maintain.py --check --tests 1518` passes. No row passed; all 10 rows wait on the owner's one real
  Play run with one respawn and an unequip/re-equip. No game code; Boofy's 13 read-only files
  untouched.
- The R6 rebuild audit round 1 repo-desk record (2026-12-16 03:42 UTC, `977be23`): verified the
  BlockyBody stale-character guards, direct R6 shoulders in `MoveFeel` and immediate `HG_Stance`
  clear in `PlayerMoves`; `test_r6_audit_round1.py` 3 tests and 81 focused tests pass; README and
  feed read 1521 and `maintain.py --check --tests 1521` passes; contract rows checked and updated
  with the round 1 note; `docs/R6-ACCEPTANCE.md` leftover `MoveFeel.luau` line refs updated to
  57,60,179,182,185 with no leftover marked cleared; `docs/R6-REBUILD-AUDIT-20.md` repo-desk
  record added; `BOARD-BUFFY.md`, `BOARD-BOOFY.md` and `docs/day/2026-12-16.md` updated. No row
  passed; rounds 2 and 3 landed at `e2ba773` and `329f2c7` and rounds 4 to 20 wait on the PC Play
  proof. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit round 2 repo-desk record (2026-12-16 04:08 UTC, `e2ba773`): verified the
  `MovePoseRunner` turn-object cleanup, real-dt FOV, stale retry stop, R6-only `FootIK` and retired
  `HGFootIK` (no frame loop, no hip `C0`/`C1` write); `test_r6_audit_round2.py` 4 tests and 69
  round-2 focused tests pass; README/feed 1525 and `maintain.py --check --tests 1525` pass; cleared
  only the `HGFootIK.luau:89` leftover because the write is gone; updated `docs/FOOT-IK.md`,
  `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`, `docs/R6-ACCEPTANCE.md`,
  `docs/R6-REBUILD-AUDIT-20.md`, `BOARD-BUFFY.md`, `BOARD-BOOFY.md` and `docs/day/2026-12-16.md`.
  No row passed; no game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit round 3 repo-desk record (2026-12-16 04:08 UTC, `329f2c7`): verified the
  pickaxe-only tool activation guard, safe `PickaxeSwing` release/forget/stop and single global
  `PlayerRemoving` hook, and `PickaxeClient` stale-safe detach with one `pendingFit`; added
  `test_r6_audit_round3.py` 4 tests; 212 focused tests pass; full suite 1529 tests in 86.530s with
  8 known baseline failures and 4 skips; README/feed 1529 and `maintain.py --check --tests 1529`
  pass; no leftover cleared (PickaxeSwing lines updated to 153,155,287); updated
  `docs/R6-ACCEPTANCE.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`,
  `docs/R6-REBUILD-AUDIT-20.md`, `BOARD-BUFFY.md`, `BOARD-BOOFY.md` and `docs/day/2026-12-16.md`.
  No row passed; no game code; Boofy's 13 read-only files untouched.
- The Play proof protocol (2026-12-16 04:14 UTC): added `docs/PLAY-PROOF-PROTOCOL.md` with the six
  rules and the `captures/<name>/` proof shape (one Studio call at a time, one Play pass per proof,
  pull only 5 frames per clip, stop and report "Studio not answering" after two timeouts instead of
  retrying, never run two chats in Studio at once, save every proof under `captures/<name>/` with
  clip name, frame names and short JSON of what was seen); added the same rules to
  `BOARD-BUFFY.md` and next to the R6 acceptance gate in `docs/MAP-AUDIT-20.md`; updated
  `docs/day/2026-12-16.md`. No game code; Boofy's 13 read-only files untouched.
- The next work proposal (2026-12-16 04:20 UTC): fetched `origin/main` and found no R6 rebuild audit round 4 has landed (HEAD `196c701`), so no new round was recorded and no acceptance gate row was marked. Read the open faults and the queue and put the next three build-chat jobs in NEXT after the blocked acceptance follow-up: priority 1 movement matching the owner's clips, priority 2 pickaxe tiers visible in hand from the five owned Blender meshes, priority 3 wiring the Landing rules. Told Boofy on `BOARD-BOOFY.md`; updated NOW, `BOARD-BUFFY.md` and   `docs/day/2026-12-16.md`. Count mirror stays 1529; no game code; Boofy's 13 read-only files untouched.
- The upright R6 pickaxe grip check and map pass 2 rounds 17 to 20 proof-gap record (2026-12-16 09:55 UTC, `5945e65`): the owner played and sent a picture: the pickaxe was held flat across his chest; build chat rebuilt the grip from the R6 Right Arm's own 1 x 2 x 1 frame (handle along the arm, head above the fist, butt just below the hand, 8 degrees out and 12 degrees forward) and `test_pickaxe_upright_grip.py` pins it. Recorded as a fix awaiting one real Play look, NOT proven in Play; no acceptance row is newly passed. Verified focused grip/swing/rig tests 29 pass; updated only the stale `test_pickaxe_assets.py` grip literal to the new R6 basis (test code only, no game code); `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1658 tests in 87.252s after the test update with only the 8 known baseline failures and 4 skips. Map pass 2 rounds 17 to 20 landed with tests only (`65c9066`, `8fe6455`, `b6315fb`, `4a14f7b`); the plan's round log stays NOT STARTED for all 20 rounds until the PC chat's proof folders land; R6 final proof file `captures/r6-accept/final/proof.md` still not in the repo and must be committed by the PC chat; updated `docs/R6-ACCEPTANCE.md`, `docs/CONTROLS.md`, `docs/WHERE-WE-ARE.md`, `docs/MAP-AUDIT-R6-CLOSE.md`, boards, day page and this queue; no game code; Boofy's 13 read-only files untouched.
- The R6 proof gap, map audit log status and map pass 2 rounds 12 to 20 repo-desk record (2026-12-16 09:24 UTC, `f4797c8`, `5cc190c`, `73dce33`, `461162d`, `d935ab4`, `65c9066`, `8fe6455`, `b6315fb`, `4a14f7b`): recorded on `docs/R6-ACCEPTANCE.md` that the R6 milestone is accepted from the PC-chat report and the proof file `captures/r6-accept/final/proof.md` is not in this repo and must be committed by the PC chat; added the one-line status on `BOARD-BUFFY.md` that build-chat map pass 2 rounds 1 to 16, now with rounds 17 to 20 also landed, have tests but no Studio or Play proof, so the plan's round log stays NOT STARTED until the PC chat's proof lands; updated `docs/MAP-AUDIT-R6-CLOSE.md` (status, gate note, round 1 note, section 7) and told Boofy; verified focused map pass 2 rounds 12 to 16 tests 15 pass and rounds 17 to 20 tests 12 pass; fixed only the headless `test_first_minute_guide.py` shim to return a `Players` mock with `GetPlayers` for the round 16 Guidance prompt refresh (no game code); focused `test_first_minute_guide` and `test_map_pass2_round16` 8 pass; `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1646 tests in 85.857s with 8 failures (only the 8 known baseline failures) and 4 skips; `maintain.py --check --tests 1646`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; no round proof folder exists, so no map round counts as done; top NEXT items 2 to 4 have no repo-desk action without game code and item 5 waits on the PC proof; no game code; Boofy's 13 read-only files untouched.
- The map audit pass 2 rounds 7 to 11 repo-desk record (2026-12-16 07:44 UTC, `74b22f1`, `7e04648`, `6c06e10`, `7e8cc2c`, `0432c0a`): build chat's map audit pass 2 rounds 7 to 11 landed in `docs/MAP-AUDIT-R6.md` (DayCycle drift in every written channel; orphan water wash parts pruned; leaf fall missing tree base guard; Great Tree stair runs along Z to the lookout; hoverboard parts welded and jumps restored); focused `test_map_pass2_round7` through `test_map_pass2_round11` 15 pass; `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1619 tests in 82.892s with 8 failures (only the 8 known baseline reds) and 4 skips; README/feed 1619 and `maintain.py --check --tests 1619`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; no Studio/Play proof exists for these rounds and no `captures/map-audit-r6-close/round-NN/` folder exists, so the 20-round plan's round log stays NOT STARTED; no game code changed by this desk; Boofy's 13 read-only files untouched.
- The map audit pass 2 rounds 2 to 6 repo-desk record (2026-12-16 07:36 UTC, `8a84028`, `05d90a9`, `a3691d5`, `428cc59`, `7adf87f`): build chat's map audit pass 2 rounds 2 to 6 landed in `docs/MAP-AUDIT-R6.md` (travel door retry race and first-failure refusal; DeepWell portal pulse reading real parts; SeamRush carry speed and respawn clear; MineLife vitals reset on respawn; RusticShapes crown count calling canopy-covered trees bare); focused `test_map_pass2_round2` through `test_map_pass2_round6` 15 pass; `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1604 tests in 82.518s with 8 failures (only the 8 known baseline reds) and 4 skips; README/feed 1604 and `maintain.py --check --tests 1604`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; no Studio/Play proof exists for these rounds and no `captures/map-audit-r6-close/round-NN/` folder exists, so the 20-round plan's round log stays NOT STARTED; no game code changed by this desk; Boofy's 13 read-only files untouched.
- The map audit pass 2 round 1 repo-desk record (2026-12-16 06:52 UTC, `530e8b2`): verified `ServerGuard.fixSpawns` builds `HG_TestPad`, `HG_TestSlab`, `HG_TestLedge`, `HG_TestBar` and `HG_TestWall` only inside `if RunService:IsStudio() then`, while the `HG_SpawnFloor` plate, spawn levelling, dead-line move and `RespawnLocation` pin stay live; `test_map_pass2_round1.py` 3 pass; `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1589 tests in 87.755s with 8 failures (only the 8 known baseline reds) and 4 skips; README/feed 1589 and `maintain.py --check --tests 1589`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; recorded in `docs/MAP-AUDIT-R6.md`, `BOARD-BUFFY.md` and `docs/day/2026-12-16.md`; no Studio/Play proof exists for it and the plan's `captures/map-audit-r6-close/round-01/` folder is absent, so the plan round log stays NOT STARTED; no game code changed by this desk; Boofy's 13 read-only files untouched.
- The R6 final session closure repo-desk record (2026-12-16 06:45 UTC, `19bfead`): recorded the PC-chat final Play session report in `docs/R6-ACCEPTANCE.md` (all ten rows PASS, including rows 3, 4, 9 and 10; swing before a respawn, after a respawn and after a re-equip; pickaxe in the right hand; no trail or aura) and the R6 milestone acceptance; reported proof path `captures/r6-accept/final/proof.md` and the gate's `final-proof.json` are not present in this workspace or origin, so the report is recorded without local frame verification; full suite ran 1586 tests in 82.580s with 8 failures (only the 8 known baseline reds) and 4 skips; README/feed 1586 and `maintain.py --check --tests 1586`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; the 20-round R6 rebuild audit is complete; the map-wide plan `docs/MAP-AUDIT-R6-CLOSE.md` is ready and NOT STARTED with an empty round log; recorded in `docs/R6-ACCEPTANCE.md`, `docs/R6-REBUILD-AUDIT-20.md`, `docs/MAP-AUDIT-20.md`, `docs/MAP-AUDIT-R6-CLOSE.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`, `docs/day/2026-12-16.md` and boards. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit rounds 19 and 20 repo-desk record (2026-12-16 06:26 UTC, `3398d9b`, `849d4d4`): verified `MovePoseRunner.turn` eases `headingSigned` over 0.12 s with `MovePose.shortest` across the ±180 wrap, seeds on the first moving frame, resets to 0 on stop, and publishes `runner.heading` and `runner.headingAngle` from the blend (`test_r6_audit_round19.py` 3 pass); verified `PickaxeSwing.release` re-reads live `Sit`, `PlatformStand`, `WalkSpeed` and `JumpPower` before restoring so a stance change during a swing keeps its WalkSpeed, with the restore lines, `CameraOffset` reset, shoulder restore and single guarded WalkSpeed write unchanged (`test_r6_audit_round20.py` 3 pass); `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1586 tests in 82.580s with 8 failures (only the 8 known baseline reds) and 4 skips; README/feed 1586 and `maintain.py --check --tests 1586`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; the 20-round R6 rebuild audit is complete and no checklist row is passed; recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`, `docs/MAP-AUDIT-20.md`, `docs/MAP-AUDIT-R6-CLOSE.md`, `docs/day/2026-12-16.md` and boards. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit round 18 repo-desk record (2026-12-16 06:12 UTC, `0dc7489`): verified `TalkBox` tracks `savedHumanoid` with `savedWalk`, `giveWalkBack` restores only onto the same parented humanoid, `watch` closes the box when the saved humanoid differs instead of freezing a new body, and `CharacterRemoving` clears both saved fields and hides a visible box; `test_r6_audit_round18.py` 3 pass; focused `test_r6_audit_round18`, `test_talk_box` and `test_one_play_driver` 23 pass; `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1580 tests in 82.276s with 8 failures (only the 8 known baseline reds) and 4 skips; README/feed 1580 and `maintain.py --check --tests 1580`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`, `docs/MAP-AUDIT-20.md`, `docs/MAP-AUDIT-R6-CLOSE.md`, `docs/day/2026-12-16.md` and boards. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit rounds 16 and 17 repo-desk record (2026-12-16 06:05 UTC, `792184c`, `c71c615`): verified `PlayerMoves` keeps a crouch or prone request made during the 0.6 s respawn settle, ignores a stale settle callback (round 16) and round 16 fixed the two stale test files `test_r6_audit_round3` and `test_first_two_minutes_audit`; verified `FootIK.step` lifts the ray start to `to.Y + FootIK.STEP_UP` when a crouched or prone root sits below the next stair tread (round 17); focused tests 17 pass across rounds 16, 17, round 3 and first-two-minutes; `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1577 tests in 94.746s with 8 failures (only the 8 known baseline reds) and 4 skips; README/feed 1577 and `maintain.py --check --tests 1577`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`, `docs/MAP-AUDIT-20.md`, `docs/day/2026-12-16.md` and boards. No game code; Boofy's 13 read-only files untouched.
- The map-wide R6-close 20-round audit plan (2026-12-16 06:05 UTC): wrote `docs/MAP-AUDIT-R6-CLOSE.md` with the start gate (all 10 `docs/R6-ACCEPTANCE.md` final session rows PASS in one real Play run with one respawn halfway and one unequip/re-equip), the 20 rounds in order across the whole map, the proof contract `captures/map-audit-r6-close/round-NN/` (`report.md`, `evidence.json`, `checks.log`, named frames/still), the empty round log and the final QC checklist; no round counts as done without a real check and blocked rounds do not count. Checked origin and workspace: no final session proof arrived yet (six rows pass, rows 3, 4, 9 and 10 open, milestone not accepted) and no R6 rebuild audit round 16 or later landed; told Boofy the plan and open items on `BOARD-BOOFY.md`; linked from `docs/R6-ACCEPTANCE.md`, `docs/MAP-AUDIT-20.md`, `docs/day/2026-12-16.md` and this queue. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit rounds 14 and 15 repo-desk record (2026-12-16 05:50 UTC, `0e00785`, `accd749`): verified `ToolOwn.retireExtra` calls `Pickaxe.ungrip` for a retired pickaxe before reparenting and `Pickaxe.ungrip` clears `GripKind` only when destroying the matching `HGGrip` (`test_r6_audit_round14.py` 3 pass), and `PickaxeSwing.attach` keeps the first rest anchor while `playR6` releases prior state and restores the equip rest shoulder `C0` before capture (`test_r6_audit_round15.py` 3 pass); `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1571 tests in 80.522s with 11 failures (same 8 baseline plus 3 stale assertions) and 4 skips; README/feed 1571 and `maintain.py --check --tests 1571`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`, `docs/MAP-AUDIT-20.md`, `docs/day/2026-12-16.md` and boards. No game code; Boofy's 13 read-only files untouched.
- The R6 final session script and round 13 repo-desk record (2026-12-16 05:50 UTC, `7c29585`): wrote the "Final session" script in `docs/R6-ACCEPTANCE.md` and `BOARD-BUFFY.md` - one real Play run proves all ten rows with one respawn halfway, clips `captures/r6-accept/final-before-respawn.mp4` and `final-after-respawn.mp4`, clean still `final-row03-row04-clean-still.png` for rows 3 and 4, five exact frames per clip and exact frames per row, with rows 9 and 10 before and after respawn; told Boofy on `BOARD-BOOFY.md` that the script is ready and six of ten rows already pass. Verified round 13 (`7c29585`, 05:28 UTC): `PlayerMoves` gates the `Parkour.step` input speed on `sprintReady` so forced walk 18 does not report sprint speed 26; `test_r6_audit_round13.py` 3 pass; `test_all_luau_parse` 140 files 0 syntax errors; full suite ran 1565 tests in 82.299s, 11 failures (8 baseline plus 3 stale assertions in the two stale test files; round 13 adds `test_first_two_minutes_audit.test_step_2_move_and_sprint_wiring`), 4 skips; maintain/day/queue/truth pass; recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`, `docs/MAP-AUDIT-20.md`, `docs/day/2026-12-16.md` and boards. No game code; Boofy's 13 read-only files untouched.
- The second R6 acceptance Play proof record and movement re-measure (2026-12-16): recorded row 7 PASS after the `970bd20` `Right Shoulder.C0` fix - one click ran strikes 1 to 3 with contacts logged, the arm raised at each contact, pickaxe in hand, no trail; frames in `captures/r6-accept/frames-fix/` and clip `swing-fix.mp4` (reported; not present in this workspace); saved `captures/r6-accept/proof-fix.md` and `proof-fix.json`. Movement re-measured PASS: sprint lean 31.6 mean / 32 peak, hips +-6, torso +-10, stride separation walk 3.48 / sprint 3.83, real walk speed 17.0, sprint 26.1. Six rows now pass in Play (1, 2, 5, 6, 7, 8); rows 3, 4, 9 and 10 stay open; milestone not accepted until all 10 pass in one real Play session with a respawn. Updated `docs/R6-ACCEPTANCE.md`, `docs/MAP-AUDIT-20.md`, `docs/R6-REBUILD-AUDIT-20.md`, `BOARD-BUFFY.md`, `BOARD-BOOFY.md` and `docs/day/2026-12-16.md`. The two stale tests `test_r6_audit_round3` and `test_first_two_minutes_audit` are listed as build-chat work to fix, not this desk's. No game code; Boofy's 13 read-only files untouched.
- The R6 acceptance Play proof record (2026-12-16 04:45 UTC): recorded the owner's real Play proof row by row in `docs/R6-ACCEPTANCE.md`, `docs/MAP-AUDIT-20.md`, `BOARD-BUFFY.md`, `BOARD-BOOFY.md` and `docs/day/2026-12-16.md` with capture folder `captures/r6-accept/`: rows 1, 2, 5, 6 and 8 PASS; row 7 pickaxe swing FAILS and stays open (stages 1 to 3 and three contacts logged, swing not visible, arm idle in every frame, likely `Right Shoulder.Transform` overwritten by the Animator); rows 3, 4, 9 and 10 open; the milestone is not accepted. Dressing note recorded: place copy has no fake hair, collar or painted-colour objects, mashup likely old script before `5f83ead`; no current v700 place description in repo (only 12 Dec binary snapshots), so the saved place could not be read here. Rounds 4 to 12 landed after that record (`0c107c6`, `4dc0e64`, `9516ca8`, `b532360`, `f52a938`, `ae6dc65`, `58a4cea`, `c0b5389`, `549f006`) plus the swing fix `970bd20`, and are verified in the following DONE entries; row 7 stays open until a new Play proof; exact report saved at `captures/r6-accept/proof.md` and `proof.json`. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit rounds 4 and 5 repo-desk record (2026-12-16 04:45 UTC, `0c107c6`, `4dc0e64`): verified the stock R6 C0/C1 joint rotations and stock outer hip offsets in `StarterCharacter.rbxmx` (`test_r6_audit_round4.py` 3 pass) and the `FootIK` dead stop/fade tracking plus `StancePoseRunner` Character + 11 priority and death stand publish (`test_r6_audit_round5.py` 4 pass, `test_stance_pose.py` priority > 10); 40 focused tests pass; `test_all_luau_parse` 140 files 0 syntax errors; full suite ran `1536 tests in 83.426s` on the tree before round 6 landed, `FAILED (failures=8, skipped=4)` (same known baseline reds); README and feed read 1536 and `maintain.py --check --tests 1536`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; rounds 4 and 5 cleared no listed leftover and no contract row changed. Recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `BOARD-BUFFY.md` and `docs/day/2026-12-16.md`. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit round 6 repo-desk record (2026-12-16 04:45 UTC, `9516ca8`): verified `Pickaxe.gripOffset` defaults to `R6_HAND_OFFSET` with no arm, build/fit/grip publish `GripC0`/`GripC1`, fit refreshes an equipped `HGGrip`, `ToolOwn` delayed grip is stale-respawn safe and `Locomotion` drops the dead Animator loop (`test_r6_audit_round6.py` 4 pass; focused 107 tests pass, 1 skip; baseline verify OK); `test_all_luau_parse` 140 files 0 syntax errors; full suite ran `1540 tests in 82.251s`, `FAILED (failures=8, skipped=4)` (same known baseline reds); README and feed read 1540 and `maintain.py --check --tests 1540`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; round 6 cleared no listed leftover and added no trail, aura, fake block, limb C0 write or R15 player path. Recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `BOARD-BUFFY.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md` and `docs/day/2026-12-16.md`. No game code; Boofy's 13 read-only files untouched.
- The R6 swing fix and audit rounds 7 to 9 repo-desk record (2026-12-16 05:00 UTC, `970bd20`, `b532360`, `f52a938`, `ae6dc65`): verified `PickaxeSwing` drives `Right Shoulder.C0` with identity `Transform` (`test_r6_swing_c0.py` 3 pass), `Pickaxe.grip` requires the tool parented, `ToolOwn` only grips equipped tools and `Pickaxe.ungrip` clears HGGrip on unequip (`test_r6_audit_round7.py` 4 pass), `StancePoseRunner` pins `Neck` on every stance (`test_r6_audit_round8.py` 3 pass), and `FootIK` casts straight down under the foot (`test_r6_audit_round9.py` 3 pass); `test_all_luau_parse` 140 files 0 syntax errors; full suite ran `1553 tests in 80.605s`, `FAILED (failures=10, skipped=4)` (8 known baseline reds plus 2 new stale tests: `test_r6_audit_round3` expects the removed Transform line; `test_first_two_minutes_audit` expects the old `ToolOwn.sync` grip stub); README/feed 1553 and `maintain.py --check --tests 1553`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; swing fix landed but row 7 stays open until a new Play proof; recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `BOARD-BUFFY.md`, `BOARD-BOOFY.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md` and `docs/day/2026-12-16.md`. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit round 10 repo-desk record (2026-12-16 05:05 UTC, `58a4cea`): verified `Pickaxe.build` publishes `record.gap`, `Pickaxe.cooldown` reads the tier record, `PhysicalMining` builds all eight `TOOL` rows from `Config.economy.toolSwingGap`, and `MineLifeClient` clamps to `PickaxeTiers.MAX_TIER` (`test_r6_audit_round10.py` 3 pass; contact stays frame 7 through the C0 writer); `test_all_luau_parse` 140 files 0 syntax errors; full suite ran `1556 tests in 81.486s`, `FAILED (failures=10, skipped=4)` (8 known baseline plus the same 2 stale tests from swing fix/round 7); README/feed 1556 and `maintain.py --check --tests 1556`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; no listed leftover cleared, no trail, aura, fake block, limb C0 write or R15 path; recorded in `docs/R6-REBUILD-AUDIT-20.md`, `docs/R6-ACCEPTANCE.md`, `BOARD-BUFFY.md`, `BOARD-BOOFY.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md` and `docs/day/2026-12-16.md`. No game code; Boofy's 13 read-only files untouched.
- The R6 rebuild audit rounds 11 and 12 repo-desk record (2026-12-16 05:25 UTC, `c0b5389`, `549f006`): verified the fallback pickaxe head sits at the far -X end (`test_r6_audit_round11.py` 3 pass) and `FootIK` latches a planted foot on flat ground while weight > 0 and never plants while airborne or dead (`test_r6_audit_round12.py` 3 pass); `test_all_luau_parse` 140 files 0 syntax errors; full suite ran `1562 tests in 81.911s`, `FAILED (failures=10, skipped=4)` (same 8 baseline plus 2 stale tests from swing fix/round 7); README/feed 1562 and `maintain.py --check --tests 1562`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; no game code; Boofy's 13 read-only files untouched.
- The blocky look, map pass 3 rounds 4 to 9 and HudButtons 12 px repo-desk record (2026-12-16 10:48 UTC, `b1c3e115`, `53d8829`, `6ced9b9`, `02d0d2f`, `1f106dd`, `5c62e07`, `68ebef7`, `89de7fb`): recorded the blocky look landed but NOT Play-verified (`BlockyLook.luau` two public catalog classic clothing items: Shirt `4047884046` Guitar Tee with Black Jacket type 11, Pants `398633812` Black Jeans with White Shoes type 12; `BlockyBody.luau` applies them on every spawn with `GetProductInfo` product-type check and per-slot fallback to the player's own clothes; doc at `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md`), so R6 acceptance rows 2 and 4 now wait on the PC-chat frames in `captures/blocky-look/`; recorded map pass 3 rounds 4 to 6 and also rounds 7 to 8 with tests only (`test_blocky_look` 6 pass; map pass 3 rounds 4 to 8 tests 15 pass), with no Studio or Play proof and no plan proof folder, so `docs/MAP-AUDIT-R6-CLOSE.md` stays NOT STARTED; map pass 3 round 9 `68ebef7` also landed with tests only (`test_map_pass3_round9` 3 pass) and no proof folder, so the plan log stays NOT STARTED for it too; recorded Boofy's own read-only `HudButtons.luau` 12 px patch `c7094e3` landed at `89de7fb` (we did not touch the file; the round 9 board line that says the 11 px red remains is stale) and `test_ui_contract` 2 pass so the 11 px font-size red is clear; checked the top NEXT item's proof paths and all four (`captures/r6-accept/final/proof.md`, `captures/r6-accept/final-proof.json`, `captures/blocky-look/`, `captures/map-audit-r6-close/`) are absent from repo and origin; full suite last ran 1682 tests (README/progress feed count mirror updated from 1679 to 1682, clearing the two count-mirror reds) with the 7 known baseline failures and 4 skips; `maintain.py --check --tests 1682`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass; no game code; Boofy's 13 read-only files untouched.
- The blocky look flat pair, Studio StarterCharacter trap and top NEXT update repo-desk record (2026-12-16 11:48 board clock, `2420d4c`, `bf3381e`): recorded `BlockyLook.luau` flat public catalog pair Shirt `122826810369690` (Basic Black Jacket with White T-Shirt) and Pants `8844410314` (Black Pants White Shoes), replacing `4047884046` and `398633812` (`b1c3e115`), in `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md`, `docs/BLOCKY-BODY.md`, `docs/R6-ACCEPTANCE.md`, `docs/CONTROLS.md`, `docs/PLACE-CONTRACT.md`, `docs/WHERE-WE-ARE.md`, `docs/day/2026-12-16.md`, both boards and this queue as landed in code and bike-shed-free, still NOT Play-verified for the look; recorded the Studio trap in `docs/BLOCKY-BODY.md` (a script sync does not install a Studio `StarterCharacter` or set `StarterPlayer.LoadCharacterAppearance = false`, so Studio keeps spawning the owner's R15 avatar even though `bf3381e` shipped the stock R6 rig and the R6 acceptance proof passed; exact Studio steps put the R6 `StarterCharacter` from `src/world/StarterCharacter.rbxmx` under `StarterPlayer`, remove any old `StarterCharacter`, set `LoadCharacterAppearance = false`, then check in Play that `Humanoid.RigType` is `R6` and the body has 7 parts); verified `captures/r6-accept/final/proof.md`, `captures/r6-accept/final-proof.json`, `captures/blocky-look/` and `captures/r6-reapply/` absent from repo and origin, and `captures/map-audit-r6-close/round-01/` present but BLOCKED with no frames; updated top NEXT to real Play proof of the re-applied R6 rig (front, side, walk, one swing contact), frames kept in `captures/r6-reapply/`, plus the 20-round movement cycle on that rig, with map pass 3 rounds 16 to 20 after it; map pass 3 rounds 10 to 18 (`3e315f5`, `b749bcd`, `f8e5442`, `25a4d6f`, `ebed2c8`, `349e00e`, `04ebd0d`, `4adaa69`, `b99fb23`) landed with tests only and pass 3 is closed at 18 of 18 on the repo side; `tools/truth_check.py`, `queue_check.py` and `day_page.py --check` pass; no game code; Boofy's 13 read-only files untouched.


## NOW

R6 rebuild audit rounds 1 to 20 are recorded and verified (rounds 1 to 3 at 04:08 UTC; round 4 `0c107c6` at 04:08 UTC; round 5 `4dc0e64` at 04:16 UTC; round 6 `9516ca8` at 04:24 UTC; round 7 `b532360` at 04:40 UTC; round 8 `f52a938` at 04:48 UTC; round 9 `ae6dc65` at 04:56 UTC; round 10 `58a4cea` at 05:04 UTC; round 11 `c0b5389` at 05:12 UTC; round 12 `549f006` at 05:20 UTC; round 13 `7c29585` at 05:28 UTC; round 14 `0e00785` at 05:36 UTC; round 15 `accd749` at 05:44 UTC; round 16 `792184c` at 05:52 UTC; round 17 `c71c615` at 06:00 UTC; round 18 `0dc7489` at 06:08 UTC; round 19 `3398d9b` at 06:16 UTC; round 20 `849d4d4` at 06:24 UTC; PC Play swing fix `970bd20` at 04:32 UTC), and the Play proof protocol is written at 04:14 UTC. The first owner Play proof came back at 04:45 UTC with five gate rows passing (1, 2, 5, 6 and 8) and row 7 failing. The second owner Play proof (2026-12-16, after the `970bd20` C0 fix) recorded row 7 PASS: one click ran strikes 1 to 3 with contacts logged, the arm raised at each contact, pickaxe in hand, no trail; frames are in `captures/r6-accept/frames-fix/` and clip `swing-fix.mp4` (reported; not present in this workspace; proof saved at `captures/r6-accept/proof-fix.md` and `proof-fix.json`). Movement re-measured PASS: sprint lean 31.6 mean / 32 peak, hips +-6, torso +-10, stride separation walk 3.48 and sprint 3.83, real walk speed 17.0 and sprint 26.1. The final Play session report (`19bfead`, 06:40 UTC) records all ten gate rows PASS (frames re-pulled at exact contact times; swing rows pass before a respawn, after a respawn and after a re-equip with the arm raised at each contact; proof `captures/r6-accept/final/proof.md` reported by the PC chat and not present in this workspace or origin) and accepts the R6 milestone. The "Final session" script is ready in `docs/R6-ACCEPTANCE.md` and `BOARD-BUFFY.md`; the final report is recorded above. R6 audit rounds 13 to 20 landed at 05:28 to 06:24 UTC (stamina-aware Parkour input speed; HGGrip retired-tool cleanup; swing rest shoulder anchor; respawn settle keeps a late stance request; FootIK stair ray clears a lowered stance root; TalkBox respawn walk guard; eased heading on sharp direction changes; swing release keeps stance WalkSpeed), and all 20 rounds are verified below; the two stale tests `test_r6_audit_round3` and `test_first_two_minutes_audit` are fixed in round 16 and pass; final QC ran at 06:32 UTC: player path 356 tests pass (1 skipped), full suite in this VM 1584 tests with 18 failures, 1 error and 8 skips (missing DejaVu fonts plus pre-existing unrelated reds, no player-path failure), maintain/day/queue/truth/baseline/parse/beta build pass; the R6 rebuild is source/test complete and accepted in Play per the recorded final session; FootIK remains unwired. Full suite last ran 1658 tests in 87.252s after the stale grip test update with only the 8 known baseline failures and 4 skips; README/feed 1658 and `maintain.py --check --tests 1658`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass. The R6 milestone is accepted from the PC-chat report; the proof file `captures/r6-accept/final/proof.md` is not in this repo and must be committed by the PC chat, and `final-proof.json` is absent. The map-wide 20-round audit plan is `docs/MAP-AUDIT-R6-CLOSE.md`: its round log stays NOT STARTED for build-chat pass 2 rounds 1 to 20 because they have tests but no Studio or Play proof and no proof folder; no round counts as done until the PC chat's proof lands. Top NEXT item 1 follow-up is the proof-gap record; NEXT items 2 to 4 (movement PASS, pickaxe tier meshes and Landing wiring) have no repo-desk action without game code; item 5 map audit waits on the proof. The upright R6 pickaxe grip fix `5945e65` (owner picture: flat across the chest) is a fix awaiting one real Play look, not proven in Play; no acceptance row is newly passed. No Boofy read-only files touched. Map-wide 20-round pass after R6 acceptance (pass 2): round 20 of 20 landed at 09:20 UTC (SeamRush banked an old heavy core before a new one); every round has a real fix, a test, docs and a push; no Boofy read-only file touched. None of these has a Studio/Play proof or a `captures/map-audit-r6-close/round-NN/` folder, so the 20-round plan's round log stays NOT STARTED. Map pass 3 rounds 1 to 20: round 1 of 6 landed at 09:45 UTC (the five-seam guide step now starts at 0 of 5 after the starter rock and needs five real seams, with the line matching the goal); round 2 of 6 landed at 09:55 UTC (GearPanel now fits a 320 px phone with a 296 px panel, its header clears the CLOSE button, and it follows a late or replaced camera); round 3 of 6 landed at 10:01 UTC (Travel door rift blades now turn about the oval centre at the rim in all three places; PrimaryPart pivot snap removed); round 4 of 6 landed at 10:09 UTC (Regrown mine seams now reset their hit count, break face and paid flag, and restore their own fresh look, so they take three hits and pay again); round 5 of 6 landed at 10:17 UTC (The bag's CARDS page now wraps all seven family filters inside a 320 px screen and has the shared CLOSE button plus Escape, so a phone can reach every filter and leave the page); round 6 of 6 landed at 10:25 UTC (The town lion is no longer mistaken for a player with the same name, so it gets its neck rig and walk, flee and call behaviour when the owner account plays; the player's own rig is still refused by identity); round 7 of 9 landed at 10:33 UTC (map arrivals now use the door teleport data and stand in front of the pair, facing both doors and the return path); round 8 of 9 landed at 10:41 UTC (returning players now restore their saved guide step and completed awards instead of repeating the first rock); round 9 of 9 landed at 10:49 UTC (saved wallet, core count and pick tier now reach the player on the first spawn of a session, before any add or spend).; round 10 of 12 landed at 11:01 UTC (buying the Stone Pickaxe now completes the open buy guide step, pays 25 Shards once and opens five_seams without a second accept).; round 11 of 12 landed at 11:09 UTC (a Stone or higher pickaxe power blow on a four-hit seam now shows 2 with the critical callout after the tier swap).; round 12 of 12 landed at 11:17 UTC (the core reveal card now opens only for a real core drop toast, not for take, loose-core, empty-bag or failed-cut messages).; round 13 of 15 landed at 11:25 UTC (old saves with a core in the bag now resume at CUT THE CORE instead of TAKE THE CORE on rejoin).; round 14 of 15 landed at 11:33 UTC (earning and spending Shards in one session now updates every Shards display together, and spending down to 0 stays at 0).; round 15 of 15 landed at 11:41 UTC (portal door prompts now use a 44 px custom button and the refusal line fits 296 px at 320 px); round 16 of 18 landed at 11:49 UTC (the buy guide now names 250 Shards + 20 Glimmer, and the Stone Pickaxe offer and buy spend both currencies); round 17 of 18 landed at 11:57 UTC (GearPanel and Deep Well close and reopen now use Activated taps, and no beta client file uses MouseButton1Click); round 18 of 18 landed at 12:05 UTC (quest prompts after the first pickaxe purchase now close when the buyer leaves and reopen for the next offered player); round 19 of 19 landed at 12:13 UTC (Deep Well paid pull buttons now share an in-flight lock, so a fast second tap cannot spend Shards twice); round 20 of 20 landed at 12:21 UTC (PickaxeClient no longer flashes No pickaxe equipped during the respawn hand-back; a 1.0 s settle window still rechecks a missing pickaxe). Every round has a real fix, a test, docs and a push; no Boofy read-only file touched; no Studio or Play proof here. Pass 3 areas: first two minutes; shops and bag on a 320 px phone; travel doors and the other two maps' entrances; mine seams and regrow timing; creatures near town; then the guide prompts for a returning player; then the bag and wallet on the first spawn of a session; then the shops and outfitters buy path; then the pickaxe upgrade tiers when a player changes pickaxe; then the HUD hints and notices that pop while a phone player taps around; then the first-minute guide on a rejoin with saved progress; then the wallet and Shards display after earning and spending in one session; then the portal doors' prompts on a phone at 320 px width; then the buy guide price wording and the Stone Pickaxe two-currency buy; then the GearPanel and Deep Well close and reopen on a phone; then the guide prompts after the first pickaxe purchase. The blocky look landed at `b1c3e115` (two public catalog classic clothing items, 4047884046 Shirt and 398633812 Pants, on the stock R6 body on every spawn, product-type check and own-clothes fallback, doc `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md`); it is NOT Play-verified, the PC chat is doing a clean Studio sync and Play frames into `captures/blocky-look/`, and that folder is absent from repo and origin. Map pass 3 rounds 4 to 8 (`53d8829`, `6ced9b9`, `02d0d2f`, `1f106dd`, `5c62e07`) landed with tests only (round 9 `68ebef7` also landed above with tests only and no proof folder); the plan round log stays NOT STARTED. Boofy's read-only `HudButtons.luau` 12 px patch (`c7094e3`, landed `89de7fb`) cleared the `test_ui_contract` 11 px font-size baseline red and our desk did not touch the file. Top NEXT item 1 proof-capture check: `captures/r6-accept/final/proof.md`, `captures/r6-accept/final-proof.json`, `captures/blocky-look/` and `captures/map-audit-r6-close/` are all absent, so the proof gaps stay open and the item stays blocked on the PC chat; NEXT items 2 to 4 need game code and item 5 waits on the proof. Focused `test_blocky_look` 6 pass, map pass 3 rounds 4 to 9 tests 18 pass, `test_ui_contract` 2 pass; full suite ran 1682 tests (README/progress feed count mirror updated from 1679 to 1682, clearing the two count-mirror reds) with the 7 known baseline failures and 4 skips; README/feed 1682 and `maintain.py --check --tests 1682`, `day_page.py --check`, `queue_check.py` and `tools/truth_check.py` pass. Repo-desk truth record (2026-12-16 11:48 board clock): the blocky look moved to the flat public catalog pair in `2420d4c` (landed in code and bike-shed-free, still NOT Play-verified for the look); the Studio `StarterCharacter` / `LoadCharacterAppearance = false` trap that leaves Studio spawning the owner's R15 avatar is recorded in `docs/BLOCKY-BODY.md` with the exact Studio steps; `captures/r6-accept/final/proof.md` and `final-proof.json` are still absent from this repo and origin and stay open; `captures/blocky-look/` and `captures/r6-reapply/` are absent; `captures/map-audit-r6-close/round-01/` exists and is BLOCKED with no frames, rounds 2 to 20 have no proof folders; map pass 3 rounds 10 to 18 (`3e315f5`, `b749bcd`, `f8e5442`, `25a4d6f`, `ebed2c8`, `349e00e`, `04ebd0d`, `4adaa69`, `b99fb23`) landed with tests only, pass 3 is closed at 18 of 18 on the repo side, and the round log stays NOT STARTED for rounds 2 to 20. Top NEXT item 1 is now real Play proof of the re-applied R6 rig (front, side, walk, one swing contact), frames kept in `captures/r6-reapply/`, plus the 20-round movement cycle on that rig; map pass 3 rounds 16 to 20 is item 2.

## NEXT

1. **Real Play proof of the re-applied R6 rig and the 20-round movement cycle on that rig (top NEXT):** the owner/PC chat must first apply the Studio steps in `docs/BLOCKY-BODY.md` (put the R6 `StarterCharacter` from `src/world/StarterCharacter.rbxmx` under `StarterPlayer`, remove any old `StarterCharacter`, set `StarterPlayer.LoadCharacterAppearance = false`), then run one real Play pass on the re-applied R6 rig and keep frames in `captures/r6-reapply/`: front, side, walk and one swing contact, proving `Humanoid.RigType` is `R6` and the body has 7 parts. Then run the 20-round movement cycle on that rig and record its measurements against the keeper reference (sprint lean 31.6 mean / 32 peak, hips +-6, torso +-10, stride separation walk 3.48 and sprint 3.83, walk 17.0, sprint 26.1). `captures/r6-reapply/` is absent now. Open gaps folded in here: `captures/r6-accept/final/proof.md` and `captures/r6-accept/final-proof.json` are still absent from this repo and origin and stay open; the blocky look flat pair `2420d4c` is landed in code and bike-shed-free but NOT Play-verified for the look and `captures/blocky-look/` is absent; upright grip `5945e65` awaits one real Play look; R6 acceptance rows 2, 4, 7 and 10 stay OPEN; the round 1 proof folder `captures/map-audit-r6-close/round-01/` is BLOCKED with no frames.
2. **Map pass 3 rounds 16 to 20 (after the re-applied R6 rig Play proof; truth update: rounds 16 to 18 already landed with tests only):** build-chat map pass 3 rounds 1 to 18 landed with tests only (rounds 4 to 6 `53d8829`, `6ced9b9`, `02d0d2f`, rounds 7 and 8 `1f106dd`, `5c62e07`, round 9 `68ebef7`, rounds 10 to 15 `3e315f5`, `b749bcd`, `f8e5442`, `25a4d6f`, `ebed2c8`, `349e00e`, rounds 16 to 18 `04ebd0d`, `4adaa69`, `b99fb23`), and the build chat marks pass 3 closed at 18 of 18 rounds on the repo side; none has a Studio or Play proof or a proof folder. Any rounds 19 to 20 have not landed; they wait on the re-applied R6 rig Play proof, with a real fault, fix, test and push per round in `docs/MAP-AUDIT-PASS3.md`. The plan round log in `docs/MAP-AUDIT-R6-CLOSE.md` stays round 1 BLOCKED and rounds 2 to 20 NOT STARTED until real proof folders land under `captures/map-audit-r6-close/round-NN/`; no round counts as done from tests alone.
3. **Pickaxe tiers look different in hand - priority 2 (owner's order):** place the five already-owned Blender pick meshes as hand templates `ReplicatedStorage.ToolMeshes.starter`, `.steel`, `.titanium`, `.obsidian` and `.void` (ids in `docs/ASSET-IDS.md` and `PickaxeLadder.OWNED_MESHES`: 86947868246397, 140627048036560, 90872020148274, 118844165238489, 112812882707286) and point each of the eight rungs at its `borrow` template so Wood/Stone use starter, Copper/Iron steel, Gold/Crystal titanium, Obsidian obsidian and Uranium void; keep `PickaxeLadder` as the only truth, make `PickaxeTiers.tiers[i].template` read `row.borrow` with matching mesh metadata, keep `Pickaxe.build` and `ToolOwn.sync` + `equip` swapping the new pick into the hand on a buy or `BETA_Pick` change, and add no new upload; proof is one Play buy or tier grant at tier 2 and a later borrowed rung showing the new blade in hand with `[Pick] ... mesh template ReplicatedStorage.ToolMeshes.<borrow>` and a 5-frame capture under `docs/PLAY-PROOF-PROTOCOL.md`. **Reason:** all eight rungs still draw the one CC0 starter mesh because only `ToolMeshes.starter` is placed and every tier points at `template = "starter"` (`docs/PICKAXE-LADDER.md` "Not done"), so priority 2 is not visible in the hand yet.
4. **Wire the Landing rules - top ranked open build-chat fault:** call `Landing.start(player)` on the server and `Landing.client(player)` on the client for each player, then run one real Play landing; check the small/medium/heavy tiers, fall damage (none under 87 studs/s, 5 + 0.5 per stud/s above, cap 60), `HG_HealthFlash`/`HG_HealthFlashAt`/`HG_HealthFlashTime` on a health drop, the 4.0 s respawn and `profile.deaths` through `Save.save`; if the 0.9 heavy camera dip or flash colour fights the HUD use the doc's switch (`Landing.CFG.cameraDip.heavy = 0` or flash `time = 0`), not `Landing.CFG.on = false`; update `docs/LANDING.md` "Not done" and the `docs/OPEN-LOOSE-ENDS.md` table; proof is one 5-frame Play capture from jump through landing/heavy fall plus the attributes and `profile.deaths` under `docs/PLAY-PROOF-PROTOCOL.md`. **Reason:** Landing is open build-chat fault 1 ranked by what a player notices (`plans/STATE-2026-12-14.md` section 7; `docs/LANDING.md:85`), so every jump and landing in the first minute still has no tiers, fall damage or health flash.
5. **MAP-AUDIT-20: map-wide 20-round audit (plan in `docs/MAP-AUDIT-R6-CLOSE.md`; round 1 proof folder exists and is BLOCKED, rounds 2 to 20 NOT STARTED):** start round 2 only after round 1 has a clean Play pass with respawn, walked routes, real frames/stills and a green maintain check; the proof file `captures/r6-accept/final/proof.md` and `final-proof.json` are still absent from this repo and origin and stay open until committed by the PC chat. Build-chat pass 2 rounds 1 to 20 and pass 3 rounds 1 to 18 have tests only and no proof folders, so the plan's round log stays BLOCKED for round 1 and NOT STARTED for rounds 2 to 20; every round inspects the whole map, starts with the four-part `BOARD-BUFFY.md` heading, fixes in priority order and verifies, and no round counts as done without a real check (Play, actual place/snapshot read or real tests/commands). Parked chibis/card art/mine interiors and Boofy's 13 read-only files stay untouched.


## PARKED - chibis, then the mine (owner's word)

**Parked by the owner, 12 Dec 2026, and nothing here is claimed by either side.** The chibis are
parked just before the mine, and all card art waits until the owner sends the new images. The mine
is parked for very last: no riser, no floating parts, no rock skirt, no seams, no cave light, no
deep halls. `mine-parked` and `chibis-parked` in `docs/STANDING-RULES.md`.

Nothing on this list is parked. This section is here so all four queue files read the same way, and
so a parked item can never be picked up here by mistake: no check, doc or script on this side names
a mine part or a chibi until the owner unparkes them.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. A blocked NOW goes back to NEXT with the block written beside it, and the
  next doable item becomes NOW.
- **NEXT** holds five, in order. When NOW finishes, its first item moves up in the same turn.
- Checked by `python3 scripts/queue_check.py`.
