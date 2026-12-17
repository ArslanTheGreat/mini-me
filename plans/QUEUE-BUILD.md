# QUEUE-BUILD - the build side's list

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

The build side owns `src` in `projects/hidden-gems-beta`: the code that runs in BETA. It does not
edit a map by hand and does not edit the two new maps. The owner's rule, 12 Dec 2026: **never
stop** - work until he says stop, and start the first NEXT job the moment NOW finishes.

The rules that do not move are one row each in `docs/STANDING-RULES.md`: never-stop, never-idle,
two-clocks, read-before-save, one-real-proof, builders-word, both-sides, every-push-posts. Read
them there; this file does not copy them. Never publish a place version. A save needs the lock in
`SAVE-LOCK.md` and a pass through `scripts/save_gate.py`.

**A job is DONE only when it is pushed.** Every DONE line carries the commit that holds it.

## DONE

| date | job | hash |
| 2026-12-13 | Pass 145: the walk starts by itself, the rift and the creature mind. Locomotion is a module started by `BetaClientLink` and its first build is retried five times, because the first build got 0 of 5 clips and the old code gave up for good; two fresh play starts with no toggle read stage 5, 5 of 5 clips, state idle, 1 track playing, walk 18. The rift drops the three cross-pieces (they read as a spiral) for two blades that turn 36.0 degrees in 2.01 s, keeps the one brightness step at 12 studs (rim 1.20 to 3.00, floor 0.60 to 1.80) and costs 0.034 ms a tick for both doors; 10 visible parts a door. Creatures flee at 8 (moth `HG_Fled` 0 to 1 at 7.9 studs), the step is clamped to the kind's range (moth 3.7 of 8, worst bat 11.55 of 12) and a waypoint within 4 studs of a seam is refused (52 seams, closest body 4.2). `test_creature_mind.py` keeps the player-never-a-creature guard. The still: one plain capture answered empty again | `0506748` |
| 2026-12-13 | Pass 144: the bag fits the screen and every close is one button, and the player has a real locomotion set. Bag `min(340, screen - 24)` in `HudLayout.bagWidth`, measured in a 320 px frame at 296 x 260 with both closes 100 x 26 at x 190, 6 px inside; the live bag is 340 x 260 at 2554 px. Every panel close now comes from `Shared/CloseButton` (100 x 26, top right, 6 px inside): HudButtons, GuidanceHud, GearPanel, HudClient, DeepWellClient, QualityClient and the bag's two. Locomotion: five Roblox R15 default clips (idle `507766388`, walk `507777826`, run `507767714`, jump `507765000`, fall `507767968`), one owner module, `Animate` disabled and its leftover tracks stopped. Play: ten steps 27.88 studs in 1.53 s (stride 5.58 per loop), walk 62.46 studs in 3.4 s over 11 loops (5.68 per loop), sprint 78.26 studs in 3 s at 26.00 top speed over 14 loops (5.59 per loop), jump 7.66 studs on a real Space, states jump-fall-walk. Playback rates 2.08 walk and 2.96 run from the measured foot travel (2.89 and 2.85 studs a step), so the body covers 5.68 and 5.59 studs per loop against the clip's own 5.78 and 5.70: no drift. Still: `screen_capture` and `video_capture` both return empty in this session | `b4a8645` |
| 2026-12-13 | Pass 143: the spawn bug is fixed - `CreatureLife` found creatures by `KINDS[model.Name]` and the player's character is named `Mundane_Lion`, so it froze the player's rig (`EvaluateStateMachine` false, `WalkSpeed` 0, `JumpPower` 0, root anchored, `Root` joint disabled). `belongsToPlayer()` now refuses a player's character in `collect()` and `prepareRig()`. Play: after a respawn and after a rig reset, `Running`, `WalkSpeed` 18, jump 7.2, 0 anchored parts, pickaxe in hand, walk 9.10 studs in 2 s. Swing: contact frame 7 at 0.2333 s, damage `MineStr` 0-1-2-3, 4 chips and 1 strike sound at 0.288 s; a real left click at the viewport centre gave frame 7 at 0.2417 s, and a real click with the pickaxe away gave nothing. Bag 340 x 260 at 320 px (10 px off each side), two close buttons 100 x 26, four ways out clicked for real. Animation closed: Studio retry asset `02b4da28de1c9c01cd093d0417428647`, 5 keys sent, 0 read back. Saved BETA v380 through the gate: 21,045 parts either side, 0 changed. Not published | `5017e8d` |
| 2026-12-13 | Pass 142: the pickaxe is the imported CC0 mesh (asset `90558398660798`, mesh part `135832411190704`, 5,640 tris) cloned from `ReplicatedStorage.ToolMeshes.starter` and fitted 0.857 m -> 3.300 x 0.285 x 2.225 studs, head span 2.225. Held by a `Motor6D` `HGGrip` (RightHand -> Handle, `RightGrip` destroyed, 1 weld removed) with C1 -1.265 = -0.3833 of the length and C0 measured in Play. Swing is one 20-frame clip at 30 fps, keys 0/4/7/12/20, windup 4, strike 3, follow 5, recover 8, contact frame 7 at 0.2333 s, Action2. Four Animation uploads Approved but load 0 keyframes, so the keys are written in `PreSimulation`. Cards/bag/bar to `CARD-UI-SPEC`. Save gate: 21,045 parts, 0 removed, SAVE ACK; the save answered `NotNeeded` | `b5cb28b` |
| 2026-12-13 | Pass 141: the lion walks on one root part (an explicit `RootDrive` Motor6D in place of the animated `Root` joint, state machine off, only the root written): 18.00 studs of path in 3.0 s, 0 still ticks. The call is one sound that cannot stack, the lantern moths are capped at 6 and the runtime count is printed once. `LightZone_DeepHall` no longer reaches the street (`maxY` -46), so the gate route stays day: client clock 9.04 at brightness 2.30. Saved BETA v369 | `6efe6ba` |
|---|---|---|
| 2026-12-12 | Pass 139: the mine reads. `HG_HoleGrid` false floors gone (0 slabs inside the mine), one ceiling slab per tier, three named light areas with a 0.4 s fade, `GradeTag` on all 52 seams, two buried lanterns taken out. Saved BETA v356, not published | `151ec4d` |
| 2026-12-12 | The bag is built closed and the boot read fills it hidden, so no raw item name shows at start | `b5ff4ce` |
| 2026-12-12 | Pass 137: our own swing arc on the grip weld, and no strike without a pickaxe in hand | `7d09a34` |
| 2026-12-12 | Pass 132-135 written back to `src`, including the four road blockers: travel doors 8.00 clear, `Portal step` 0.30, mine mouth headroom 7.35, `Doors.start()` adopts a door that already exists | `cda8b36` |
| 2026-12-12 | The place contract locked (`docs/PLACE-CONTRACT.md`) and the bag and pickaxe rows of the UI contract green | `7f6196f`, `2681121` |
| 2026-12-12 | Pass 140: the arm swings. The `RightShoulder` AnimationConstraint carries the arc, written in `PreSimulation` (the only phase that holds: -70 deg lifts the hand from y -0.954 to +0.549 in torso space there, 0.000 from RenderStepped or Heartbeat). The `RightGrip` weld stays at rest so the tool cannot float. Ten swings: hand 0.806 before and after, drift 0.493 deg, windup 74.08 deg, contact 84.03 deg | `6ce1848` |

## NOW

**Pass 144 is done and pushed**: the bag fits the screen (296 px at a 320 px frame), every panel close is the
one shared 100 x 26 button, and the player has a real R15 locomotion set of five Roblox default clips, proven
with real keys in Play (ten steps 27.88 studs, sprint 26.00, one jump 7.66 studs, no foot drift). Saved BETA
**v386** through the gate (21,045 parts either side, 0 added, removed, moved or resized, SAVE ACK), not
published.

**The animation upload stays closed.** One Studio retry returned 0 keyframes again, so the authored clip stays
and the answer is written in `assets/cc0/grab3d/pickaxe/README.md`. Do not retry the upload.

**The still is the one open proof.** `screen_capture` and `video_capture` both return an empty answer in this
session, so the mid-run still was not taken. Try the capture again from a fresh Studio window.

**Map audit pass 5 (build stream, started; no round is done):** `docs/MAP-AUDIT-PASS5.md` has 20 rounds, one fault each. Round 1 skipped in Boofy read-only files; rounds 2 to 20 are fixed with tests only and need Studio Play frames. All 20 pass 5 rows are in `docs/PROOF-LEDGER.md` as `TEST ONLY`; friend commit `accdea6` already wired Landing and round 5 verified it. No round is marked done.

**Map audit pass 6 (build stream, closed on plan side; no round is done):** `docs/MAP-AUDIT-PASS6.md` has 20 attempted rounds; rounds 1 to 7 and 10 to 20 are fixed with tests only, rounds 8 and 9 are verified against upstream fixes with tests only; all 20 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Pass 7 plan is next.

**Map audit pass 7 (build stream, closed on plan side; no round is done):** `docs/MAP-AUDIT-PASS7.md` has 20 attempted rounds; rounds 1 to 16 and 18 to 20 are fixed with tests only, round 17 is verified test-only; final QC passed (60 pass 7 tests, parse, beta Rojo build, maintain, day, queue, baseline, ledger). All 20 pass 7 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Pass 8 plan is next.

**Map audit pass 8 (build stream, closed on plan side; no round is done):** `docs/MAP-AUDIT-PASS8.md` has 20 attempted rounds; rounds 1 to 20 are fixed with tests only; final QC passed (63 pass 8 tests, parse, beta Rojo build, maintain, day, queue, baseline, ledger). All 20 pass 8 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Pass 9 plan is next.

**Map audit pass 9 (build stream, closed on plan side; no round is done):** `docs/MAP-AUDIT-PASS9.md` has 20 attempted rounds; rounds 1 to 3 and 5 to 20 are fixed with tests only, round 4 is skipped because `WalletHud` and `GuidanceHud` are Boofy read-only files; final QC passed (56 pass 9 tests, parse, beta Rojo build, maintain, day, queue, baseline, ledger). All 20 pass 9 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Pass 10 plan is next.

**Map audit pass 10 (build stream, final QC passed on plan side; no round is done):** `docs/MAP-AUDIT-PASS10.md` has 20 attempted rounds; rounds 2 to 20 are fixed with tests only, round 1 is skipped because `WalletHud` and `GuidanceHud` are Boofy read-only files. 39 pass 10 tests pass, parse 0 rejected, beta Rojo build ok, maintain/day/queue/baseline/ledger green. All 20 pass 10 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. The full suite after rebase ran 2556 tests with failures outside passes 10 and 11 (listed in the pass 10 final QC). Needs Master's PC Studio Play frames for every round; Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

**Map audit pass 11 (build stream, final QC passed on plan side; no round is done):** `docs/MAP-AUDIT-PASS11.md` has 20 fresh rounds (none repeat passes 6 to 10), all fixed with tests only; the parallel pass 11 carry-list follow-up `docs/MAP-AUDIT-PASS11-CARRY.md` has rounds 2 to 20 fixed or verified with tests only and round 1 skipped read-only. Final QC: 99 pass 11 tests pass (60 main + 39 carry), parse 0 rejected, beta Rojo build ok, maintain/day/queue/baseline/ledger green. All 40 pass 11 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Pass 10 final QC is also passed (39 pass 10 tests, 19 fixed test-only, round 1 skipped read-only). Needs Master's PC Studio Play frames for every round; Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

**Map audit pass 12 (build stream, started; no round is done):** `docs/MAP-AUDIT-PASS12.md` has 20 fresh rounds that do not repeat passes 6 to 11: 14 unguarded `start` guards, the inverted `ServerGuard` delayed spawn condition, `RouteScan` two-pass fill-share check, `GaleWind` NaN/inf seconds refusal, `RadiantRing` and `GaleWind` stop stale seconds/parts resets, and `OreNodes` lowercase grade normalisation. Rounds 1 to 20 are fixed with tests only (60 pass 12 tests pass, 60 tests failed first on the old source); all 20 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Needs Master's PC Studio Play frames for every round; Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

**Map audit pass 13 (build stream, started; no round is done):** `docs/MAP-AUDIT-PASS13.md` has 20 fresh rounds that do not repeat passes 6 to 12: TownDresser start order, MineAir partial folder and duplicate hums, TreeDepth guard, GirlCards Changed remote and NaN bond, GirlUltimate start order and watch cleanup, DayCycle NaN hour, FallSave watch connection, MineMap deep tier text, NpcTalk ordered roles, WorldMotionClient dead part prune, SeamRush start tiers and single close publish, Hoverboard speed validation, SprintWind leave publish, UltimateCinema seconds validation, PhotoHelper camera values and DeepWellClient dust sanitize. Rounds 1 to 20 are fixed with tests only (60 pass 13 tests pass, all 20 rounds failed first); all 20 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Also fixed the shims of the two map specs broken by the Round 13 source sync (`test_map_pass11_round9`, `test_map_pass9_round12`). Needs Master's PC Studio Play frames for every round; Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

**Map audit pass 14 (build stream, closed on plan side; no round is done):** `docs/MAP-AUDIT-PASS14.md` has 20 fresh rounds that do not repeat passes 6 to 13: SeamWalk NaN/inf step, clearance and pullOut guards; GaleWind air-jump clear; VerdantRoots finite roots; BetaClientLink timeout clamp; UltimateBoot pcall; MineAir dust amount; DayCycle start hold value and running order; GirlCards existing event binding and SetMode completeness; GirlUltimate stale reason clear; FallSave nil player FallControl guard; Hoverboard CharacterRemoving drop; NpcTalk start order; ToyPalette HollowRings rim skip; WorldMotionClient tickCast prune; PhotoHelper near sight ray; SeamRush FIRST_SPOT validation. Rounds 1 to 20 are fixed with tests only (60 pass 14 tests pass, 60 tests failed first on the old source); all 20 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Cleaned the 10 stale map specs with the shared SeamRush tier setup and updated the movement pass 13 count mirror only (no movement source); mirrored the 14 unpatched BETA files into the HL/LM map tree and applied the FallSave/GirlCards fixes to its patched copies; updated five older source pins; full suite 2994 tests, 8 skipped, 19 failures + 1 error, 0 pass 14 (all outside pass). Needs Master's PC Studio Play frames for every round; Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

**Map audit pass 15 (build stream, closed on plan side; no round is done):** `docs/MAP-AUDIT-PASS15.md` has 20 fresh rounds that do not repeat passes 6 to 14: start-order guards for HoleGrid, FloorPatch, FindGround, SeamFloor and Hoverboard; DayCycle.apply finite hour; GirlUltimate no-character reason and NaN HG_Fled guard; SprintBar finite stamina/seconds; RushHud finite Rush_Left; NpcTalk clone instance guard; SeamRush forced tier validation; Ultimate.canFire finite charge/clock; WalletLogic.add zero-gain refusal; GradeLabel.number NaN fallback; TravelDoors joinSource NaN sanitise; UndergroundLight finite published boxes and leave hour; AreaLight start order; GradeLabel.of non-finite fallback. Rounds 1 to 20 are fixed with tests only (60 pass 15 tests pass, 60 failed first on the old source); all 20 rows are `TEST ONLY` in `docs/PROOF-LEDGER.md`; 0 done and 0 Studio Play frames. Eight older source pins updated to the fixed placement; 14 unpatched BETA files mirrored into the HL/LM map tree plus targeted patched-copy fixes; pickaxe-side `test_map_pass3_round20` and `test_round17_audit` stale pins noted for the pickaxe stream, movement parity/count mirror left alone. Needs Master's PC Studio Play frames for every round; Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

## NEXT

1. **Reconcile `Config.nodes` with the place's 23 ore nodes.** The place count and the code table must agree
   before grade letters can land, and W03 has no node in one of the two lists.
2. **Triage the 340 `luau-lsp` findings**: 62 `LocalUnused` and 9 `LocalShadow` first, the 248 `TypeError`
   last. The command and the counts are in `docs/SKILLS-HUNT.md`.
3. **Rejoin persistence**: the DataStore path is written and guarded but has never run, because Studio
   refuses API access. Prove it on a published test place, or record why it cannot run.
4. **Draw calls and triangles**: the honest number is one minute of the owner's phone with the performance
   overlay. Until then part count and render memory are what we have.

## PARKED - chibis, then the mine (owner's word)

**Parked by the owner, 12 Dec 2026, and nothing here is claimed by either side.** The chibis are
parked just before the mine, and all card art waits until the owner sends the new images. The mine
is parked for very last: no seams, no cave light, no deep halls. `mine-parked` and `chibis-parked`
in `docs/STANDING-RULES.md`.

- The 21 chibis with no card art: `src/shared/CardArt.luau` names 22 of 43 girls with a picture.
  What "built from her card art" means for the other 21 waits for the new images.
- The 43 chibis and every card art change.
- Mine light work after pass 139: cave light, the deep halls, the seams inside the mine.
  Pass 139 stays as DONE above; it is a record, not work in hand.

## How to read this file

- **DONE** is a record, never re-opened without a reason in the entry.
- **NOW** holds one job. A blocked NOW goes back to NEXT with the block written beside it, and the
  next doable item becomes NOW.
- **NEXT** holds five, in order. When NOW finishes, its first item moves up in the same turn.
- Checked by `python3 scripts/queue_check.py`: a missing file, a missing list, an empty NOW beside
  a full NEXT, or a missing link to the rules fails the check.
| 2026-12-13 | Pass 146: the four creature kinds on one loop (area and seam kept on the body), six graded ore nodes a map paid by letter, one talk box clear of the bag and the HUD, and `test_travel_doors` green on the two-blade rift; BETA v394 SAVE ACK, no publish | `73bc3a6` |
| 2026-12-13 | Pass 147: a refused step is now a slide, a step away and an escape, and the last word pulls any body to 4.00 from a seam; one short talk box at the bag's width with the shared close, the walk stopped and a dot press to end. BETA v396 SAVE ACK, no publish | `bc433c0` |
| 2026-12-13 | Pass 148: the ultimate contract in one module, one 3.5 s cinematic any girl can play, and three girls wired end to end (Ember, Tide, Umbra). Charge in play only, cooldown 45 s, seam effects only, no parts. BETA v400 SAVE ACK, no publish | `82a7a42` |
| 2026-12-13 | Pass 149: the core keeps the node's letter, eight sibling waits get a 2 s timeout and a plain fallback, and OreNodes keeps a place's own SeamTier. Played on the saved place: node IV -> core IV in 3 swings. BETA v403 SAVE ACK, nothing removed, not published | `f65ee20` |
| 150 | Card layout: 72 x 114, art 60 x 56, three-row footer, no scale under design | done, BETA v407 SAVE ACK |
