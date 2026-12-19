# NPC audit - pass 27 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 27 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop. NPCs must not bunch up and must work; the Play checklist below covers this.

Pass 27 was free on main after pass 26 closed (`docs/NPC-AUDIT-PASS26.md`, fix/tests `927954c60`,
main at session start `375d0d64f`); claimed at 2026-12-18 15:07 CST. No closed pass was overwritten.
Pass 26 recorded no pass 27 started, so pass 27 started here and is closed now. Pass 28 is not started.
Origin moved during the pass to `46f64b576` (card look pass 26 close, Lost Meridian round 14,
pickaxe shape investigation docs); it was merged keeping both sides in `68186049d`. Origin moved
again to `a7693a43e` (card look pass 27 close, Hollow Lanterns round 17 board); it was merged
keeping both sides in `17ee69215`. Origin moved again to `1d720cff0` (card companion default fix,
guardian sweep 27, card look pass 27 close); it was merged keeping both sides in `df492bc6a`,
and focused, all-NPC, byte-identical, ledger, queue, audit and board checks were rerun on that
final merged tree.

## What pass 27 adds beyond passes 1-26

| Round | New ground vs passes 1-26 |
|---|---|
| 1 | TalkBox startup guards the Escape InputBegan connection inside pcall |
| 2 | TalkBox.build guards the catcher button creation, name and attachment inside pcall |
| 3 | TalkBox.build guards the corner and stroke decoration creation and attachment inside pcall |
| 4 | TalkBox.build guards the speaker label creation, name and attachment inside pcall |
| 5 | TalkBox.build guards the line row and text size limit creation and attachment inside pcall |
| 6 | NpcTalk.start guards creating, naming and attaching the new remote inside pcall |
| 7 | NpcTalk.start guards the PlayerRemoving connection inside pcall |
| 8 | NpcTalk.start guards the model child list scan inside pcall |
| 9 | NpcTalk.start guards the duplicate and invalid child prompt destroys inside pcall |
| 10 | NpcTalk.start guards the reattached nested prompt Parent check inside pcall |
| 11 | People.faceOn guards SurfaceGui creation, name and attachment inside pcall |
| 12 | People.build guards the person model Name write inside pcall |
| 13 | People.build guards the humanoid, head and torso lookups inside pcall |
| 14 | People.build guards the person attribute writes inside pcall |
| 15 | People.build guards the PrimaryPart write inside pcall |
| 16 | TownFolk.start guards the cacheDoors call inside pcall |
| 17 | TownFolk.start guards the pass cfg.loop condition inside pcall |
| 18 | DeepWell.start guards creating, naming and attaching the remotes folder inside pcall |
| 19 | DeepWell.start guards the portal summon prompt lookup and Triggered connection inside pcall |
| 20 | DeepWell.start guards the PlayerAdded and PlayerRemoving connections inside pcall |

## Rounds

## Round 1 - TalkBox startup guards the Escape InputBegan connection inside pcall

- **Fault / gap:** TalkBox startup connected the Escape InputBegan handler raw, so a failed input connect could error startup before the ready print. Fix: TalkBox startup wraps the Escape InputBegan connection inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-01/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - TalkBox.build guards the catcher button creation, name and attachment inside pcall

- **Fault / gap:** TalkBox.build created, named and attached the outside-tap catcher raw, so a failed catcher build could error the whole talk box build. Fix: TalkBox.build wraps the catcher button creation, name and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-02/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - TalkBox.build guards the corner and stroke decoration creation and attachment inside pcall

- **Fault / gap:** TalkBox.build created and attached the corner and stroke decorations raw, so a failed decoration build could error the whole talk box build. Fix: TalkBox.build wraps the corner and stroke decoration creation and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-03/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - TalkBox.build guards the speaker label creation, name and attachment inside pcall

- **Fault / gap:** TalkBox.build created, named and attached the speaker label raw, so a failed label build could error the talk box build before the line rows. Fix: TalkBox.build wraps the speaker label creation, name and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-04/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - TalkBox.build guards the line row and text size limit creation and attachment inside pcall

- **Fault / gap:** TalkBox.build created and attached each line row and size limit raw, so one failed row build could error the talk box build. Fix: TalkBox.build wraps the line row and text size limit creation and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-05/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - NpcTalk.start guards creating, naming and attaching the new remote inside pcall

- **Fault / gap:** NpcTalk.start created, named and attached the new HG_Talk RemoteEvent raw, so a failed remote build could error talk setup before prompts were wired. Fix: NpcTalk.start wraps creating, naming and attaching the new remote inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-06/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - NpcTalk.start guards the PlayerRemoving connection inside pcall

- **Fault / gap:** NpcTalk.start connected Players.PlayerRemoving raw, so a failed connect could error talk setup before the remote listener and prompt scan. Fix: NpcTalk.start wraps the PlayerRemoving connection inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-07/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - NpcTalk.start guards the model child list scan inside pcall

- **Fault / gap:** NpcTalk.start called model GetChildren raw while collecting prompt children, so a failed child scan could error the person scan. Fix: NpcTalk.start wraps the model child list scan inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-08/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - NpcTalk.start guards the duplicate and invalid child prompt destroys inside pcall

- **Fault / gap:** NpcTalk.start destroyed duplicate and wrong-class child prompts raw, so one failed destroy could error the prompt cleanup. Fix: NpcTalk.start wraps the duplicate and invalid child prompt destroys inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-09/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk.start guards the reattached nested prompt Parent check inside pcall

- **Fault / gap:** NpcTalk.start read d.Parent raw after reattaching a nested prompt, so a failed Parent check could error nested prompt reuse. Fix: NpcTalk.start wraps the reattached nested prompt Parent check inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-10/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.faceOn guards SurfaceGui creation, name and attachment inside pcall

- **Fault / gap:** People.faceOn created, named and attached the face SurfaceGui raw, so a failed face build could error people placement. Fix: People.faceOn wraps SurfaceGui creation, name, face, canvas and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-11/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.build guards the person model Name write inside pcall

- **Fault / gap:** People.build wrote model.Name raw before looking up rig parts, so a failed Name write could error the person build. Fix: People.build wraps the person model Name write inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-12/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People.build guards the humanoid, head and torso lookups inside pcall

- **Fault / gap:** People.build looked up the Humanoid, Head and Torso raw, so one failed lookup could error the person build before root placement. Fix: People.build wraps the humanoid, head and torso lookups inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-13/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - People.build guards the person attribute writes inside pcall

- **Fault / gap:** People.build wrote all Person attributes raw after the rig was built, so one failed attribute write could error the build instead of returning the model. Fix: People.build wraps the person attribute writes inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-14/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People.build guards the PrimaryPart write inside pcall

- **Fault / gap:** People.build assigned model.PrimaryPart raw even after a guarded root check, so a failed PrimaryPart write could error the person build. Fix: People.build wraps the PrimaryPart write inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-15/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the cacheDoors call inside pcall

- **Fault / gap:** TownFolk.start called cacheDoors raw before building people, so a failed door cache scan could error the whole town build. Fix: TownFolk.start wraps the cacheDoors call inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-16/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TownFolk.start guards the pass cfg.loop condition inside pcall

- **Fault / gap:** TownFolk.start read cfg.loop raw in the pass condition, so a throwing cfg field could error the town build before a malformed person was skipped. Fix: TownFolk.start wraps the pass cfg.loop condition inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-17/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.start guards creating, naming and attaching the remotes folder inside pcall

- **Fault / gap:** DeepWell.start created, named and attached the DeepWellRemotes folder raw, so a failed folder build could error start before the remotes were created. Fix: DeepWell.start wraps creating, naming and attaching the remotes folder inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-18/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.start guards the portal summon prompt lookup and Triggered connection inside pcall

- **Fault / gap:** DeepWell.start looked up the portal Summon prompt and connected its Triggered handler raw, so a failed portal attach could error start before saving and girl spawn. Fix: DeepWell.start wraps the portal summon prompt lookup and Triggered connection inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-19/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.start guards the PlayerAdded and PlayerRemoving connections inside pcall

- **Fault / gap:** DeepWell.start connected Players.PlayerAdded and PlayerRemoving raw, so a failed listener connect could error start before spawnGirls and the save loop. Fix: DeepWell.start wraps the PlayerAdded and PlayerRemoving connections inside pcall.
- **Test:** `scripts/test/test_npc_pass27_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass27/round-20/`. Fix/tests commit `9df0e76be`.
- **Proof:** TEST ONLY, 0 Studio Play frames.
## Final check

- **Claimed number:** pass 27 was free after pass 26 closed; claimed 2026-12-18 15:07 CST on main `375d0d64f`. No closed pass overwritten. After pass 27 closes, pass 28 is not started.
- **Rounds:** 20 fresh rounds; all 20 focused tests failed first on old source then passed after their fix. Baseline run of all 20 tests on `375d0d64f`: `Ran 20 tests in 0.243s`, `FAILED (failures=20)` - every one of the 20 tests failed. Per-round before/after logs in `captures/npc-audit-pass27/round-01..20/checks.log`; summary in `captures/npc-audit-pass27/failing-first-rounds.log`.
- **Checks on final merged tree:** focused pass 27 `Ran 20 tests in 0.023s OK`; all NPC pass 1-27 tests `Ran 547 tests in 9.651s OK (skipped=12)` with a real Luau binary in the worktree (527 old + 20 new = 547); five BETA/map pairs byte-identical with `cmp` (`People`, `TownFolk`, `NpcTalk`, `DeepWell`, `TalkBox`); `proof_ledger.py --check` (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 4048 rows`) and `queue_check.py` (`QUEUE OK`) pass at close; `test_map_audit_loop` and `test_r6_audit_round18` plus board `test_pickaxe_pass335` `Ran 32 tests OK (skipped=10)`. Merge origin/main `46f64b576` into `68186049d`, `a7693a43e` into `17ee69215`, and final origin/main `1d720cff0` (card companion default fix, guardian sweep 27, card look pass 27 close) keeping both sides into `df492bc6a`; focused pass 27 `Ran 20 tests in 0.023s OK`, all NPC `Ran 547 tests in 9.651s OK (skipped=12)`, five `cmp`, ledger `TEST ONLY: 4048 rows`, queue `QUEUE OK` and audit/board `Ran 32 tests OK (skipped=10)` were rerun green on final tree `df492bc6a`. Full suite `python scripts/maintain.py --check` on final merged tree `df492bc6a`: `Ran 7501 tests in 170.804s`, `FAILED (failures=476, skipped=1722)`; first shown failure `test_world_pass5_round3.test_mouth_lamp` outside the NPC lane; no pass 27 focused test and no NPC test failed (all 547 NPC tests OK, skipped 12); remaining failures stay with other lane owners and the count mirror.
- **Running totals (NPC lane):** 27 passes, 20 rounds per pass, 547 NPC tests discovered, 547 run OK, 12 skipped. Fix/tests commit `9df0e76be`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map and protected `Pickaxe.luau` were not edited. Other lanes' failures and the count mirror are left to their owners.
- **Faults found and fixed in this pass:** 20 fresh guard rounds across all five NPC files: TalkBox startup Escape InputBegan connection, build catcher/corner+stroke/who label/line row+text size constraint are guarded; NpcTalk start new remote create/name/attach, PlayerRemoving connection, child list scan, duplicate/invalid child destroys and reattached nested prompt Parent check are guarded; People faceOn SurfaceGui create/name/face/canvas/attach, build Name write, humanoid/head/torso lookups, attribute writes and PrimaryPart write are guarded; TownFolk start cacheDoors call and pass cfg.loop condition are guarded; DeepWell start remotes folder create/name/attach, portal prompt lookup+Triggered connection and PlayerAdded/PlayerRemoving connections are guarded. Existing pinned lines were kept inside their new pcall guards; assertions were not weakened.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 12 remaining skips are environment-gated, not failures. Real Studio Play is still owed.
- **Studio Play checklist owed on TahaLaptop (one real proof is enough; 0 frames taken here):**
  1. Open BETA in Studio Play and walk Wellmouth: each named NPC and TownFolk person shows the Talk prompt on E; talk opens the one box, reveals the speaker name and shows up to three short lines. Confirm Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip and Ottilie each give three lines.
  2. Talk and close checks: the box opens and closes cleanly on all four ways out (shared Close button, tap outside, Escape, bag key); labels clear, walk speed returns, TalkClear is false after close, and Output shows no errors from the pass 27 startup/build guards (Escape input connection, catcher, corner/stroke, speaker label, line rows and text size limits).
  3. Open a talk box and change the window to a short phone-like 320x400 viewport: the box moves up, keeps a valid rect, and stays clear of the bars; confirm no layout error and no overlap with bag, guide or HUD.
  4. Talk to Toby or Rowe while they walk: they pause for the talk, then resume; no walker freezes forever, bunches up, or errors while moving; walk speed stays at or below 24.
  5. Restart TownFolk, NpcTalk and Deep Well in Play: there is exactly one Talk prompt per person, no nested duplicate or orphan prompt remains, every person stays attached under TownFolk, TownFolk and DeepWellGirls folders exist, the Deep Well portal sits under workspace with its prompt under Portal step, DeepWellControl sits under ServerStorage, the talk remote exists and PlayerRemoving cleans up, girls stay quiet and hidden, DeepWell.cheer still works for a pulled girl, and the portal pulse rings restore their colour without errors.
  6. Walk to a crowded spot and let the town settle: all nine named people appear, at least 10 studs separate standers, and the two walkers loop clear without piling up or bunching on one another or the player; check Output for any pcall guard errors during startup, prompt scans, town rebuild, person build (name, humanoid/head/torso, attributes, PrimaryPart, face SurfaceGui) and portal build.
  7. Check the Output window for errors during the above; then stop Play. Do not save or publish.
