# NPC audit - pass 33 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited by this pass. Pass 33 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Master's order: the main BETA map mine is off limits; no mine, mine seam, mine lighting, mine mouth
or seam colour file, test or walk was edited, tested, inspected or walked. Studio Play stays owed on
TahaLaptop. NPCs must not bunch up and must work; the Play checklist below covers this.

This cycle was briefed as pass 28 and began as a pass 28 candidate at 2026-12-18 16:00 CST on
`7c6b41dc7` after pass 27 closed (`docs/NPC-AUDIT-PASS27.md`, fix/tests `9df0e76be`). While it ran,
another cycle claimed and closed NPC audit pass 28 on origin (`docs/NPC-AUDIT-PASS28.md`, commit
`78e58e0d1`, close `ed016a74f`), so this cycle renumbered to pass 29 in `8643c197b` and kept pass 28
untouched. Origin then also closed NPC audit pass 29 (`docs/NPC-AUDIT-PASS29.md`, commit
`6cce3f1a6`, close `5074026ce`) while this cycle ran, so this cycle renumbered again to pass 33 in
`9c5e5f189` and kept both origin pass 28 and pass 29 untouched. Origin also landed card look pass 29
and play-found map fault fixes. Final origin/main `e333fa76d` was merged keeping both sides in
`a55eec0f2`; a follow-up syntax fix `b5332b6a4` removed stray block ends from the merged TalkBox and
NpcTalk guards. Pass 33 was claimed at 2026-12-18 16:35 CST on main `e333fa76d` after pass 29
closed. Focused, all-NPC, byte-identical, ledger, queue, board, count mirror and audit checks were
rerun on the final merged tree. Pass 33 is not started.

## What pass 33 adds beyond passes 1-29

| Round | New ground vs passes 1-29 |
|---|---|
| 1 | TalkBox.build guards screen creation, naming and config inside pcall |
| 2 | TalkBox.build guards the speaker rule creation, sizing and attachment inside pcall |
| 3 | TalkBox.build guards the shared close button build and z-order write inside pcall |
| 4 | TalkBox.build guards the more button creation, config and attachment inside pcall |
| 5 | NpcTalk.lastLineFor guards the fallback last-line creation, name and value inside pcall |
| 6 | NpcTalk closed handler guards the previous speaker Parent read inside pcall |
| 7 | NpcTalk triggered handler guards the old speaker Parent check inside pcall |
| 8 | NpcTalk triggered handler guards the speaker Name read and linesFor call inside pcall |
| 9 | People.faceOn guards each eye frame and corner creation and attachment inside pcall |
| 10 | People.faceOn guards each brow frame creation, config and attachment inside pcall |
| 11 | People.faceOn guards the mouth frame and corner creation and attachment inside pcall |
| 12 | People.build guards the humanoid health, display, walk and state writes inside pcall |
| 13 | TownFolk.start guards the blocked-loop fallback findSpot call inside pcall |
| 14 | TownFolk.start guards the walker loop condition read inside pcall |
| 15 | TownFolk.start guards the walk path clearance check inside pcall |
| 16 | TownFolk.start guards the loop path sample scan inside pcall |
| 17 | DeepWell.buildPortal guards the sign posts, board, sign text and sign light build inside pcall |
| 18 | DeepWell.buildPortal guards the rim Highlight creation, config and attachment inside pcall |
| 19 | DeepWell.buildPortal guards portal prompt creation, naming and config inside pcall |
| 20 | DeepWell.buildGirl guards the girl model Name write inside pcall |

## Rounds

## Round 1 - TalkBox.build guards screen creation, naming and config inside pcall

- **Fault / gap:** TalkBox.build created and configured the talk ScreenGui raw, so a failed screen build could error before the catcher and box were built. Fix: TalkBox.build wraps screen creation, naming and config inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-01/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - TalkBox.build guards the speaker rule creation, sizing and attachment inside pcall

- **Fault / gap:** TalkBox.build built and attached the speaker rule raw, so a failed rule build could error the talk box before the line rows. Fix: TalkBox.build wraps the speaker rule creation, sizing and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-02/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - TalkBox.build guards the shared close button build and z-order write inside pcall

- **Fault / gap:** TalkBox.build called CloseButton.make and wrote the close button z-order raw, so a failed shared close button build could error the talk box. Fix: TalkBox.build wraps the shared close button build and z-order write inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-03/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - TalkBox.build guards the more button creation, config and attachment inside pcall

- **Fault / gap:** TalkBox.build created, configured and attached the more button raw, so a failed more button build could error the talk box. Fix: TalkBox.build wraps the more button creation, config and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-04/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - NpcTalk.lastLineFor guards the fallback last-line creation, name and value inside pcall

- **Fault / gap:** NpcTalk.lastLineFor created the fallback HG_LastLine StringValue raw after a failed guarded attach, so a failed fallback could error talk setup. Fix: NpcTalk.lastLineFor wraps the fallback last-line creation, name and value inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-05/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - NpcTalk closed handler guards the previous speaker Parent read inside pcall

- **Fault / gap:** NpcTalk's closed handler read previous.who.Parent raw, so a malformed previous speaker could error the close message cleanup. Fix: NpcTalk's closed handler wraps the previous speaker Parent read inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-06/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - NpcTalk triggered handler guards the old speaker Parent check inside pcall

- **Fault / gap:** NpcTalk's triggered handler read the old speaker Parent raw before clearing the old line, so a malformed old speaker could error the talk press. Fix: NpcTalk's triggered handler wraps the old speaker Parent check inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-07/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - NpcTalk triggered handler guards the speaker Name read and linesFor call inside pcall

- **Fault / gap:** NpcTalk's triggered handler read model.Name and called linesFor raw, so a failed name read or line lookup could error the talk press. Fix: NpcTalk's triggered handler wraps the speaker Name read and linesFor call inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-08/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - People.faceOn guards each eye frame and corner creation and attachment inside pcall

- **Fault / gap:** People.faceOn created, named, sized and attached each eye frame and its corner raw, so one failed eye build could error the whole face. Fix: People.faceOn wraps each eye frame and corner creation and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-09/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.faceOn guards each brow frame creation, config and attachment inside pcall

- **Fault / gap:** People.faceOn created, named, sized and attached each brow frame raw, so one failed brow build could error the whole face. Fix: People.faceOn wraps each brow frame creation, config and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-10/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.faceOn guards the mouth frame and corner creation and attachment inside pcall

- **Fault / gap:** People.faceOn created, named, sized and attached the mouth frame and its corner raw, so a failed mouth build could error the whole face. Fix: People.faceOn wraps the mouth frame and corner creation and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-11/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.build guards the humanoid health, display, walk and state writes inside pcall

- **Fault / gap:** People.build wrote all humanoid health, display, walk speed and state flags raw after the rig existed, so one failed write could error the person build. Fix: People.build wraps the humanoid health, display, walk and state writes inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-12/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.start guards the blocked-loop fallback findSpot call inside pcall

- **Fault / gap:** TownFolk.start called findSpot raw for a blocked walker fallback, so a failed fallback spot search could error the whole town build. Fix: TownFolk.start wraps the blocked-loop fallback findSpot call inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-13/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.start guards the walker loop condition read inside pcall

- **Fault / gap:** TownFolk.start read cfg.loop raw again in the occupied-point branch, so a throwing loop field could error the town build after placement. Fix: TownFolk.start wraps the walker loop condition read inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-14/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.start guards the walk path clearance check inside pcall

- **Fault / gap:** TownFolk.start called pathClear raw for a walker loop, so a failed clearance scan could error the town build instead of falling back to a stander. Fix: TownFolk.start wraps the walk path clearance check inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-15/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the loop path sample scan inside pcall

- **Fault / gap:** TownFolk.start called pathSamples raw while reserving walker trail points, so a failed sample scan could error the occupied-point loop. Fix: TownFolk.start wraps the loop path sample scan inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-16/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.buildPortal guards the sign posts, board, sign text and sign light build inside pcall

- **Fault / gap:** DeepWell.buildPortal built and attached the sign posts, board, sign text and sign light raw, so a failed sign build could error the whole portal. Fix: DeepWell.buildPortal wraps the sign posts, board, sign text and sign light build inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-17/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.buildPortal guards the rim Highlight creation, config and attachment inside pcall

- **Fault / gap:** DeepWell.buildPortal created, configured and attached the rim Highlight raw, so a failed rim build could error the whole portal. Fix: DeepWell.buildPortal wraps the rim Highlight creation, config and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-18/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.buildPortal guards portal prompt creation, naming and config inside pcall

- **Fault / gap:** DeepWell.buildPortal created, named and configured the portal ProximityPrompt raw, so a failed prompt build could error the portal before its parent attach. Fix: DeepWell.buildPortal wraps portal prompt creation, naming and config inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-19/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.buildGirl guards the girl model Name write inside pcall

- **Fault / gap:** DeepWell.buildGirl wrote the Girl model Name raw after People.build, so a failed Name write could error the girl build before its attributes. Fix: DeepWell.buildGirl wraps the girl model Name write inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass33/round-20/`. Fix/tests commit `ec4db2531`.
- **Proof:** TEST ONLY, 0 Studio Play frames.
## Final check

- **Claimed number:** pass 33 was claimed 2026-12-18 16:35 CST on main `e333fa76d` after origin closed pass 28 and pass 29; this cycle's original pass 28 candidate started 16:00 CST on `7c6b41dc7` and was renumbered to pass 29 in `8643c197b`, then pass 33 in `9c5e5f189`, so both origin passes stayed untouched. After pass 33 closes, pass 33 is not started.
- **Rounds:** 20 fresh rounds; all 20 focused tests failed first on old source then passed after their fix. Baseline run of all 20 tests (before the pass 33 renames) on `7c6b41dc7`: `Ran 20 tests in 0.177s`, `FAILED (failures=20)` - every one of the 20 tests failed. Per-round before/after logs in `captures/npc-audit-pass33/round-01..20/checks.log`; summary in `captures/npc-audit-pass33/failing-first-rounds.log`.
- **Checks on final merged tree (`b5332b6a4`):** focused pass 33 `Ran 20 tests in 0.024s OK`; focused origin pass 29 `Ran 20 tests in 0.032s OK`; focused origin pass 28 `Ran 20 tests in 0.033s OK`; all NPC pass 1-30 tests `Ran 612 tests in 9.454s OK (skipped=12)` with the real Luau binary in the worktree (547 old pass 1-27 + 5 origin NPC play fault tests + 20 origin pass 28 + 20 origin pass 29 + 20 this pass 33 = 612); five BETA/map pairs byte-identical with `cmp` (`TalkBox`, `NpcTalk`, `People`, `TownFolk`, `DeepWell`); `proof_ledger.py --check` clean (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4155 rows`) and `queue_check.py` `QUEUE OK`; README and progress count mirror at 7617, `test_count_mirror` `Ran 2 tests in 11.290s OK`; audit and board tests `Ran 69 tests in 1.390s OK (skipped=27)`. Origin/main history merged keeping both sides: `ba7f31842` in `22224a04d`, `3972a373f` in `bbfebf3a7`, `3417d5a54` in `5e6699cd1`, `f0be058de` (pass 28 `78e58e0d1`/`ed016a74f`) in `678a3a3e5`, card pass 29 `fe57a045d` (`d1970476f`/`9645600cd`) in `ba377c91a`, final `e333fa76d` (pass 29 `6cce3f1a6`/`5074026ce`, play-found map fault fixes, card pass 29) in `a55eec0f2`, syntax fix `b5332b6a4`. Full `maintain.py --check` was not rerun for this pass; other lanes' failures stay with their owners.
- **Running totals (NPC lane):** 30 passes, 20 rounds per pass, 612 NPC tests discovered, 612 run OK, 12 skipped. Fix/tests commit `ec4db2531` (renumbered in `8643c197b` and `9c5e5f189`).
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map, mine files/tests and protected `Pickaxe.luau` were not edited by this pass. Other lanes' failures stay with their owners.
- **Faults found and fixed in this pass:** 20 fresh guard rounds across all five NPC files: TalkBox.build screen create/name/config, speaker rule create/size/attach, shared close button make/z-index and more button create/config/attach are guarded; NpcTalk fallback last-line create/name/value, closed handler previous speaker Parent read, triggered old speaker Parent check and speaker Name read + linesFor call are guarded; People.faceOn eye frame+corner, brow frame and mouth frame+corner create/config/attach and build humanoid health/display/walk/state writes are guarded; TownFolk blocked-loop fallback findSpot call, walker loop condition read, pathClear call and pathSamples scan are guarded; DeepWell portal sign posts/board/text/light build, rim Highlight build, portal prompt create/config and girl model Name write are guarded. Existing pinned lines were kept inside their new pcall guards; assertions were not weakened.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 12 remaining skips are environment-gated, not failures. Real Studio Play is still owed.
- **Studio Play checklist owed on TahaLaptop (one real proof is enough; 0 frames taken here):**
  1. Open BETA in Studio Play and walk Wellmouth: each named NPC and TownFolk person shows the Talk prompt on E; talk opens the one box, reveals the speaker name and shows up to three short lines. Confirm Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip and Ottilie each give three lines.
  2. Talk and close checks: the box opens and closes cleanly on all four ways out (shared Close button, tap outside, Escape, bag key); labels clear, walk speed returns, TalkClear is false after close, and Output shows no errors from the pass 33 TalkBox screen/rule/close/more guards or NpcTalk fallback, previous speaker and linesFor guards.
  3. Open a talk box and change the window to a short phone-like 320x400 viewport: the box moves up, keeps a valid rect, and stays clear of the bars; confirm no layout error and no overlap with bag, guide or HUD.
  4. Talk to Toby or Rowe while they walk: they pause for the talk, then resume; no walker freezes forever, bunches up, or errors while moving; walk speed stays at or below 24; check Output for no errors from the pass 33 TownFolk fallback findSpot, loop condition, pathClear and pathSamples guards.
  5. Restart TownFolk, NpcTalk and Deep Well in Play: there is exactly one Talk prompt per person, no nested duplicate or orphan prompt remains, every person stays attached under TownFolk, TownFolk and DeepWellGirls folders exist, the Deep Well portal sits under workspace with its prompt under Portal step, DeepWellControl sits under ServerStorage, the talk remote exists and PlayerRemoving cleans up, girls stay quiet and hidden, DeepWell.cheer still works for a pulled girl, and the portal pulse rings restore their colour without errors; check the portal sign, rim, prompt and girl Name guards.
  6. Walk to a crowded spot and let the town settle: all nine named people appear, at least 10 studs separate standers, and the two walkers loop clear without piling up or bunching on one another or the player; check Output for any pcall guard errors during startup, prompt scans, town rebuild, person build (name, humanoid/head/torso, humanoid writes, attributes, PrimaryPart, face SurfaceGui and eye/brow/mouth frames) and portal build.
  7. Check the Output window for errors during the above; then stop Play. Do not save or publish.
