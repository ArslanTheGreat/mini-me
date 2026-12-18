# NPC audit - pass 25 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 25 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 25 was free on main after pass 24 closed (`docs/NPC-AUDIT-PASS24.md`, final pass 24 push
`85b7a6e37`, main at session start `3f7bce170`); claimed at 2026-12-18 14:13 CST. No closed pass was overwritten.
Pass 24 recorded no pass 25 started, so pass 25 started here and is closed now. Pass 26 is not started.
Origin moved during the pass to `adca948da` (pickaxe feel pass 57 close and guardian sweep 24);
it was merged keeping both sides in `2e05e8987`, and focused, all-NPC and byte-identical checks were rerun
on the merged tree. Origin then moved again to `5ccb839dc` (card look pass 24 close, guardian sweep 25),
also merged keeping both sides; focused, all-NPC, byte-identical, ledger, queue, map-loop and R6 checks
were rerun green on that final tree.

## What pass 25 adds beyond passes 1-24

| Round | New ground vs passes 1-24 |
|---|---|
| 1 | TalkBox.build guards the catcher, close and more Activated connections inside pcall |
| 2 | TalkBox.bindRemote guards the old connection Disconnect check and call inside pcall |
| 3 | TalkBox.panelOpen guards the snipe frame Visible read inside pcall |
| 4 | TalkBox.panelOpen guards the panel child Visible read inside pcall |
| 5 | NpcTalk.isPerson guards the PersonName attribute reads inside pcall |
| 6 | NpcTalk.start guards the existing HG_TalkPrompt lookup inside pcall |
| 7 | NpcTalk.start guards creating, naming and attaching the new prompt inside pcall |
| 8 | NpcTalk.start guards the stale prompt Parent read inside pcall |
| 9 | People.build guards the descendant CanQuery and CanTouch writes inside pcall |
| 10 | People.walkLoop guards the descendant CanCollide writes inside pcall |
| 11 | People.place guards the root HumanoidRootPart lookup inside pcall |
| 12 | People.stand guards the PersonArea and PersonRole attribute reads inside pcall |
| 13 | TownFolk.floorAt guards the TownFolk folder lookup inside pcall |
| 14 | TownFolk.clearAt guards the TownFolk folder lookup inside pcall |
| 15 | TownFolk.start guards the TownFolk folder lookup on restart inside pcall |
| 16 | TownFolk.start guards the safeLook X and Z field reads inside pcall |
| 17 | DeepWell.push guards the player DW attribute writes inside pcall |
| 18 | DeepWell.buildPortal guards the old portal lookup and destroy inside pcall |
| 19 | DeepWell.start guards the DeepWellControl lookup and old control destroy inside pcall |
| 20 | DeepWell.start guards the DeepWellRemotes lookup and old remotes destroy inside pcall |

## Rounds

## Round 1 - TalkBox.build guards the catcher, close and more Activated connections inside pcall

- **Fault / gap:** TalkBox.build connected the catcher, shared close button and more button Activated handlers raw, so a failed connection could error the whole talk box build. Fix: TalkBox.build wraps the catcher, shared close and more Activated connections inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-01/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - TalkBox.bindRemote guards the old connection Disconnect check and call inside pcall

- **Fault / gap:** TalkBox.bindRemote read boundConnection Disconnect raw to decide whether to close the old connection, so a failed type check could error rebinding. Fix: TalkBox.bindRemote wraps the old boundConnection Disconnect check and call inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-02/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - TalkBox.panelOpen guards the snipe frame Visible read inside pcall

- **Fault / gap:** TalkBox.panelOpen read snipe frame.Visible raw, so a failed visibility read could error the watch loop panel check. Fix: TalkBox.panelOpen wraps the snipe frame Visible read inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-03/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - TalkBox.panelOpen guards the panel child Visible read inside pcall

- **Fault / gap:** TalkBox.panelOpen read panel child.Visible raw inside the descendant scan, so one failed visibility read could error the panel check. Fix: TalkBox.panelOpen wraps the panel child Visible read inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-04/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - NpcTalk.isPerson guards the PersonName attribute reads inside pcall

- **Fault / gap:** NpcTalk.isPerson read PersonName attributes raw, so a failed attribute read could error the person scan instead of skipping the model. Fix: NpcTalk.isPerson wraps the PersonName attribute reads inside pcall and fails closed on a failed read.
- **Test:** `scripts/test/test_npc_pass25_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-05/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - NpcTalk.start guards the existing HG_TalkPrompt lookup inside pcall

- **Fault / gap:** NpcTalk.start called model FindFirstChild for HG_TalkPrompt raw, so one failed prompt lookup could error the whole person scan. Fix: NpcTalk.start wraps the existing HG_TalkPrompt FindFirstChild lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-06/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - NpcTalk.start guards creating, naming and attaching the new prompt inside pcall

- **Fault / gap:** NpcTalk.start created, named and attached a new ProximityPrompt raw, so a failed prompt construction could error the person scan and leave a half-built prompt. Fix: NpcTalk.start wraps creating, naming and attaching a new ProximityPrompt inside pcall and destroys a half-built prompt on failure.
- **Test:** `scripts/test/test_npc_pass25_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-07/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - NpcTalk.start guards the stale prompt Parent read inside pcall

- **Fault / gap:** NpcTalk.start read prompt.Parent raw while pruning wired prompts, so one failed Parent read could error start before counts and attributes were set. Fix: NpcTalk.start wraps the stale prompt Parent read inside pcall while pruning wiredPrompts.
- **Test:** `scripts/test/test_npc_pass25_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-08/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - People.build guards the descendant CanQuery and CanTouch writes inside pcall

- **Fault / gap:** People.build wrote d.CanQuery and d.CanTouch raw on every body part, so a failed target or touch write could error the whole person build. Fix: People.build wraps the descendant CanQuery and CanTouch writes inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-09/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.walkLoop guards the descendant CanCollide writes inside pcall

- **Fault / gap:** People.walkLoop wrote d.CanCollide raw on every body part, so a failed collision write could error walker setup before the entry was stored. Fix: People.walkLoop wraps the descendant CanCollide writes inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-10/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.place guards the root HumanoidRootPart lookup inside pcall

- **Fault / gap:** People.place called model FindFirstChild for HumanoidRootPart raw, so a failed root lookup could error placement instead of returning cleanly. Fix: People.place wraps the HumanoidRootPart lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-11/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.stand guards the PersonArea and PersonRole attribute reads inside pcall

- **Fault / gap:** People.stand read PersonArea and PersonRole attributes raw to scale idle motion, so a failed attribute read could error stander setup. Fix: People.stand wraps the PersonArea and PersonRole attribute reads inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-12/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.floorAt guards the TownFolk folder lookup inside pcall

- **Fault / gap:** TownFolk.floorAt called workspace FindFirstChild for TownFolk raw, so a failed folder lookup could error floor placement. Fix: TownFolk.floorAt wraps the TownFolk folder lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-13/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.clearAt guards the TownFolk folder lookup inside pcall

- **Fault / gap:** TownFolk.clearAt called workspace FindFirstChild for TownFolk raw, so a failed folder lookup could error the clearance check. Fix: TownFolk.clearAt wraps the TownFolk folder lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-14/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.start guards the TownFolk folder lookup on restart inside pcall

- **Fault / gap:** TownFolk.start called workspace FindFirstChild for the old TownFolk folder raw on restart, so a failed lookup could error the town rebuild. Fix: TownFolk.start wraps the old TownFolk folder lookup on restart inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-15/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the safeLook X and Z field reads inside pcall

- **Fault / gap:** TownFolk.start read safeLook.X and safeLook.Z raw, so a throwing look target field could error that person's placement. Fix: TownFolk.start wraps the safeLook X and Z field reads inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-16/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.push guards the player DW attribute writes inside pcall

- **Fault / gap:** DeepWell.push wrote the DW_Shards, DW_PityA, DW_PityS, DW_Pulls and DW_Collection attributes raw, so a failed attribute write could error the push before onReady. Fix: DeepWell.push wraps the DW_Shards, DW_PityA, DW_PityS, DW_Pulls and DW_Collection player attribute writes inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-17/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.buildPortal guards the old portal lookup and destroy inside pcall

- **Fault / gap:** DeepWell.buildPortal looked up and destroyed the old DeepWellPortal raw, so a failed lookup or destroy could error the portal build. Fix: DeepWell.buildPortal wraps the old DeepWellPortal lookup and destroy inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-18/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.start guards the DeepWellControl lookup and old control destroy inside pcall

- **Fault / gap:** DeepWell.start looked up DeepWellControl and destroyed a wrong-class control raw, so a failed lookup or destroy could error the start before remotes were wired. Fix: DeepWell.start wraps the DeepWellControl lookup and wrong-class control destroy inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-19/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.start guards the DeepWellRemotes lookup and old remotes destroy inside pcall

- **Fault / gap:** DeepWell.start looked up DeepWellRemotes and destroyed old remotes raw, so a failed lookup or destroy could error start before remotes were recreated. Fix: DeepWell.start wraps the DeepWellRemotes lookup and old remotes destroy inside pcall.
- **Test:** `scripts/test/test_npc_pass25_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass25/round-20/`. Fix/tests commit `fdc348701`.
- **Proof:** TEST ONLY, 0 Studio Play frames.
## Final check

- **Claimed number:** pass 25 was free after pass 24 closed; claimed 2026-12-18 14:13 CST on main `3f7bce170`. No closed pass overwritten. After pass 25 closes, pass 26 is not started.
- **Rounds:** 20 fresh rounds; all 20 focused tests failed first on old source then passed after their fix. Baseline run of all 20 tests on `3f7bce170`: `Ran 20 tests in 0.139s`, `FAILED (failures=20)` - every one of the 20 tests failed. Per-round before/after logs in `captures/npc-audit-pass25/round-01..20/checks.log`; summary in `captures/npc-audit-pass25/failing-first-rounds.log`.
- **Checks on final merged tree:** focused pass 25 `Ran 20 tests in 0.023s OK`; all NPC pass 1-25 tests `Ran 507 tests in 9.338s OK (skipped=12)` with a real Luau binary in the worktree (487 old + 20 new = 507); five BETA/map pairs byte-identical with `cmp` (`People`, `TownFolk`, `NpcTalk`, `DeepWell`, `TalkBox`); `proof_ledger.py --check` (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3908 rows`) and `queue_check.py` (`QUEUE OK`) pass at close. Merge origin/main `adca948da` into `2e05e8987` kept both sides (pickaxe pass 57 and guardian sweep 24 untouched); final origin/main `5ccb839dc` (card look pass 24 close, guardian sweep 25) also merged keeping both sides and checks were rerun green on the final tree; guardian sweep 26 `9bde71ea4` merged keeping both sides after close (tests-only movement pin updates, NPC source untouched) and checks were rerun green again. Focused pass 25 `Ran 20 tests in 0.023s OK` and all NPC `Ran 507 tests in 9.338s OK (skipped=12)` were rerun green after that merge. Full suite `python scripts/maintain.py --check` on the merged code: `Ran 7331 tests in 162.447s`, `FAILED (failures=481, skipped=1722)`; no pass 25 test and no NPC test failed (all 507 NPC tests OK, skipped 12); remaining failures stay with other lane owners and the count mirror.
- **Running totals (NPC lane):** 25 passes, 20 rounds per pass, 507 NPC tests discovered, 507 run OK, 12 skipped. Fix/tests commit `fdc348701`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map and protected `Pickaxe.luau` were not edited. Other lanes' failures and the count mirror are left to their owners.
- **Faults found and fixed in this pass:** 20 fresh guard rounds across all five NPC files: TalkBox build Activated connections, bindRemote old Disconnect check and panelOpen snipe frame and panel child Visible reads are guarded; NpcTalk isPerson PersonName reads, existing prompt lookup, new prompt create/name/attach and stale Parent read are guarded; People build CanQuery/CanTouch writes, walkLoop CanCollide writes, place root lookup and stand PersonArea/PersonRole reads are guarded; TownFolk floorAt and clearAt folder lookups, start holder lookup on restart and safeLook field reads are guarded; DeepWell push player attribute writes, buildPortal old portal lookup/destroy, start DeepWellControl lookup/destroy and DeepWellRemotes lookup/destroy are guarded. Existing pinned lines were kept inside their new pcall guards; assertions were not weakened.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 12 remaining skips are environment-gated, not failures. Real Studio Play is still owed.
- **Studio Play checklist owed on TahaLaptop (one real proof is enough; 0 frames taken here):**
  1. Open BETA v828 in Studio Play and walk Wellmouth: each named NPC and TownFolk person shows the Talk prompt on E; talk opens the one box, reveals the speaker name and shows up to three short lines. Confirm Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip and Ottilie each give three lines.
  2. Talk and close checks: the box opens and closes cleanly on all four ways out (shared Close button, tap outside, Escape, bag key); labels clear, walk speed returns, TalkClear is false after close, and Output shows no attribute or visibility errors.
  3. Open a talk box and change the window to a short phone-like 320x400 viewport: the box moves up, keeps a valid rect, and stays clear of the bars; confirm no layout error and no overlap with bag, guide or HUD.
  4. Talk to Toby or Rowe while they walk: they pause for the talk, then resume; no walker freezes forever, bunches up, or errors while moving; walk speed stays at or below 24.
  5. Restart TownFolk, NpcTalk and Deep Well in Play: there is exactly one Talk prompt per person, no nested duplicate or orphan prompt remains, every person stays attached under TownFolk, girls stay quiet and hidden, DeepWell.cheer still works for a pulled girl, and the portal pulse rings restore their colour without errors.
  6. Walk to a crowded spot and let the town settle: all nine named people appear, at least 10 studs separate standers, and the two walkers loop clear without piling up on one another or the player.
  7. Check the Output window for errors during the above; then stop Play. Do not save or publish.
