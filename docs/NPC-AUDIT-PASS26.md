# NPC audit - pass 26 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 26 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop. NPCs must not bunch up and must work; the Play checklist below covers this.

Pass 26 was free on main after pass 25 closed (`docs/NPC-AUDIT-PASS25.md`, fix/tests `fdc348701`,
main at session start `b3c152ba7`); claimed at 2026-12-18 14:39 CST. No closed pass was overwritten.
Pass 25 recorded no pass 26 started, so pass 26 started here and is closed now. Pass 27 is not started.
Origin moved during the pass to `139e5297c` (pickaxe feel pass 58 close); it was merged keeping
both sides in `e4222df32`, and focused, all-NPC and byte-identical checks were rerun on the merged tree.
Origin then moved again to `2a90b8958` (pickaxe feel pass 59 close, Hollow Lanterns round 16); it was
also merged keeping both sides in `50badbf61`, and focused, all-NPC, byte-identical, ledger, queue,
map-loop and R6 checks were rerun green on that final tree.
Origin then moved again to `6c54de8c6` (card look pass 25 close, Lost Meridian round 13); it was also
merged keeping both sides in `b6f8cc40e`, and focused, all-NPC, byte-identical, ledger, queue, map-loop
and R6 checks were rerun green on that final tree.

## What pass 26 adds beyond passes 1-25

| Round | New ground vs passes 1-25 |
|---|---|
| 1 | TalkBox startup guards the HG_Talk remote WaitForChild inside pcall |
| 2 | TalkBox startup guards the CharacterRemoving and Heartbeat connections inside pcall |
| 3 | TalkBox.build guards the screen and box Parent attachments inside pcall |
| 4 | TalkBox.hide guards the close-message eligibility check inside pcall |
| 5 | NpcTalk.isPerson guards the Humanoid lookup inside pcall |
| 6 | NpcTalk.start guards the duplicate child prompt Name read inside pcall |
| 7 | NpcTalk.start guards the nested descendant prompt Name read inside pcall |
| 8 | NpcTalk.start guards the orphan prompt Name read inside pcall |
| 9 | People.build guards the HumanoidRootPart lookup inside pcall |
| 10 | People.stand guards the HumanoidRootPart lookup inside pcall |
| 11 | People.walkLoop guards the Humanoid lookup inside pcall |
| 12 | People heartbeat guards the player HumanoidRootPart lookup inside pcall |
| 13 | TownFolk.start guards creating, naming and attaching the TownFolk folder inside pcall |
| 14 | TownFolk.start guards the clearAt clearance report call inside pcall |
| 15 | TownFolk.start guards the nearestDoorway call inside pcall |
| 16 | TownFolk.start guards the cfg.x and cfg.z reads inside pcall |
| 17 | DeepWell.buildPortal guards the portal prompt and portal model attachments inside pcall |
| 18 | DeepWell.spawnGirls guards the old DeepWellGirls folder lookup inside pcall |
| 19 | DeepWell.spawnGirls guards creating, naming and attaching the girls folder inside pcall |
| 20 | DeepWell.start guards creating, naming and attaching the new DeepWellControl inside pcall |

## Rounds

## Round 1 - TalkBox startup guards the HG_Talk remote WaitForChild inside pcall

- **Fault / gap:** TalkBox startup called ReplicatedStorage WaitForChild for HG_Talk raw, so a failed wait could error startup before bindRemote ran. Fix: TalkBox startup wraps the HG_Talk WaitForChild remote wait inside pcall and clears remote on failure.
- **Test:** `scripts/test/test_npc_pass26_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-01/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - TalkBox startup guards the CharacterRemoving and Heartbeat connections inside pcall

- **Fault / gap:** TalkBox startup connected the CharacterRemoving and Heartbeat handlers raw, so a failed connect could error startup before the ready print. Fix: TalkBox startup wraps the CharacterRemoving and Heartbeat watch connections inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-02/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - TalkBox.build guards the screen and box Parent attachments inside pcall

- **Fault / gap:** TalkBox.build assigned screen.Parent and box.Parent raw, so a failed parent attach could error the build and leave the talk box unusable. Fix: TalkBox.build wraps the screen and box Parent attachments inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-03/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - TalkBox.hide guards the close-message eligibility check inside pcall

- **Fault / gap:** TalkBox.hide read remote.FireServer raw to decide whether to send the closed message, so a failed check could error hide before walk speed returned. Fix: TalkBox.hide wraps the close-message eligibility check inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-04/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - NpcTalk.isPerson guards the Humanoid lookup inside pcall

- **Fault / gap:** NpcTalk.isPerson called model FindFirstChildOfClass for a Humanoid raw, so a failed Humanoid lookup could error the whole person scan. Fix: NpcTalk.isPerson wraps the Humanoid lookup inside pcall and fails closed on a failed read.
- **Test:** `scripts/test/test_npc_pass26_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-05/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - NpcTalk.start guards the duplicate child prompt Name read inside pcall

- **Fault / gap:** NpcTalk.start read child.Name raw while cleaning duplicate prompt children, so one failed Name read could error the person scan. Fix: NpcTalk.start wraps the duplicate child prompt Name read inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-06/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - NpcTalk.start guards the nested descendant prompt Name read inside pcall

- **Fault / gap:** NpcTalk.start read d.Name raw while collecting nested prompts, so one failed Name read could error prompt reuse and cleanup. Fix: NpcTalk.start wraps the nested descendant prompt Name read inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-07/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - NpcTalk.start guards the orphan prompt Name read inside pcall

- **Fault / gap:** NpcTalk.start read item.Name raw while scanning workspace orphans, so one failed Name read could error the orphan cleanup before counts were set. Fix: NpcTalk.start wraps the orphan prompt Name read inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-08/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - People.build guards the HumanoidRootPart lookup inside pcall

- **Fault / gap:** People.build called model FindFirstChild for HumanoidRootPart raw, so a failed root lookup could error the whole person build. Fix: People.build wraps the HumanoidRootPart lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-09/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.stand guards the HumanoidRootPart lookup inside pcall

- **Fault / gap:** People.stand called model FindFirstChild for HumanoidRootPart raw, so a failed root lookup could error stander setup. Fix: People.stand wraps the HumanoidRootPart lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-10/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.walkLoop guards the Humanoid lookup inside pcall

- **Fault / gap:** People.walkLoop called model FindFirstChildOfClass for the Humanoid raw, so a failed Humanoid lookup could error walker setup. Fix: People.walkLoop wraps the Humanoid lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-11/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People heartbeat guards the player HumanoidRootPart lookup inside pcall

- **Fault / gap:** People heartbeat called ch FindFirstChild for the player HumanoidRootPart raw, so one failed player root lookup could error the settle scan. Fix: People heartbeat wraps the player HumanoidRootPart lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-12/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.start guards creating, naming and attaching the TownFolk folder inside pcall

- **Fault / gap:** TownFolk.start created, named and attached the new TownFolk folder raw, so a failed folder build could error start and leave no folder. Fix: TownFolk.start wraps creating, naming and attaching the TownFolk folder inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-13/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.start guards the clearAt clearance report call inside pcall

- **Fault / gap:** TownFolk.start called clearAt for the build report raw, so a failed clearance call could error the town build late in the person loop. Fix: TownFolk.start wraps the clearAt clearance report call inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-14/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.start guards the nearestDoorway call inside pcall

- **Fault / gap:** TownFolk.start called nearestDoorway raw for the build report, so a failed doorway lookup could error the town build late in the person loop. Fix: TownFolk.start wraps the nearestDoorway call inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-15/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the cfg.x and cfg.z reads inside pcall

- **Fault / gap:** TownFolk.start read cfg.x and cfg.z raw for each person, so a throwing cfg field could error the town build instead of skipping that person. Fix: TownFolk.start wraps the cfg.x and cfg.z reads inside pcall and skips a failing person.
- **Test:** `scripts/test/test_npc_pass26_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-16/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.buildPortal guards the portal prompt and portal model attachments inside pcall

- **Fault / gap:** DeepWell.buildPortal assigned prompt.Parent and model.Parent raw, so a failed portal attach could error the build before the pulse loop. Fix: DeepWell.buildPortal wraps the portal prompt and portal model attachments inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-17/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.spawnGirls guards the old DeepWellGirls folder lookup inside pcall

- **Fault / gap:** DeepWell.spawnGirls called workspace FindFirstChild for the old DeepWellGirls folder raw, so a failed folder lookup could error the girl spawn. Fix: DeepWell.spawnGirls wraps the old DeepWellGirls folder lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-18/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.spawnGirls guards creating, naming and attaching the girls folder inside pcall

- **Fault / gap:** DeepWell.spawnGirls created, named and attached the new DeepWellGirls folder raw, so a failed folder build could error the girl spawn. Fix: DeepWell.spawnGirls wraps creating, naming and attaching the girls folder inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-19/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.start guards creating, naming and attaching the new DeepWellControl inside pcall

- **Fault / gap:** DeepWell.start created, named and attached a new BindableFunction control raw, so a failed control build could error start before the OnInvoke handler. Fix: DeepWell.start wraps creating, naming and attaching the new DeepWellControl inside pcall.
- **Test:** `scripts/test/test_npc_pass26_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass26/round-20/`. Fix/tests commit `927954c60`.
- **Proof:** TEST ONLY, 0 Studio Play frames.
## Final check

- **Claimed number:** pass 26 was free after pass 25 closed; claimed 2026-12-18 14:39 CST on main `b3c152ba7`. No closed pass overwritten. After pass 26 closes, pass 27 is not started.
- **Rounds:** 20 fresh rounds; all 20 focused tests failed first on old source then passed after their fix. Baseline run of all 20 tests on `b3c152ba7`: `Ran 20 tests in 0.122s`, `FAILED (failures=20)` - every one of the 20 tests failed. Per-round before/after logs in `captures/npc-audit-pass26/round-01..20/checks.log`; summary in `captures/npc-audit-pass26/failing-first-rounds.log`.
- **Checks on final merged tree:** focused pass 26 `Ran 20 tests in 0.024s OK`; all NPC pass 1-26 tests `Ran 527 tests in 9.079s OK (skipped=12)` with a real Luau binary in the worktree (507 old + 20 new = 527); five BETA/map pairs byte-identical with `cmp` (`People`, `TownFolk`, `NpcTalk`, `DeepWell`, `TalkBox`); `proof_ledger.py --check` (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3974 rows`) and `queue_check.py` (`QUEUE OK`) pass at close. Merge origin/main `139e5297c` (pickaxe feel pass 58 close) into `e4222df32` kept both sides. Focused pass 26 `Ran 20 tests in 0.024s OK` and all NPC `Ran 527 tests in 9.079s OK (skipped=12)` were rerun green after that merge. Final origin/main `2a90b8958` (pickaxe feel pass 59 close, Hollow Lanterns round 16) was also merged keeping both sides in `50badbf61`; focused pass 26 `Ran 20 tests in 0.034s OK`, all NPC `Ran 527 tests in 9.608s OK (skipped=12)`, five `cmp`, `proof_ledger.py --check`, `queue_check.py`, `test_map_audit_loop` and `test_r6_audit_round18` (`Ran 12 tests OK`) were rerun green on that tree. Final origin/main `6c54de8c6` (card look pass 25 close, Lost Meridian round 13) was then merged keeping both sides in `b6f8cc40e`; focused pass 26 `Ran 20 tests in 0.022s OK`, all NPC `Ran 527 tests in 9.551s OK (skipped=12)`, five `cmp`, `proof_ledger.py --check` (`TEST ONLY: 3974 rows`), `queue_check.py`, `test_map_audit_loop` and `test_r6_audit_round18` (`Ran 12 tests OK`) were rerun green on that final tree. Full suite `python scripts/maintain.py --check` on merged tree `50badbf61` (before card look pass 25 close merge): `Ran 7402 tests in 153.215s`, `FAILED (failures=475, skipped=1722)`; no pass 26 focused test and no NPC test failed (focused 20 OK; all 527 NPC tests OK, skipped 12); remaining failures stay with other lane owners and the count mirror.
- **Running totals (NPC lane):** 26 passes, 20 rounds per pass, 527 NPC tests discovered, 527 run OK, 12 skipped. Fix/tests commit `927954c60`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map and protected `Pickaxe.luau` were not edited. Other lanes' failures and the count mirror are left to their owners.
- **Faults found and fixed in this pass:** 20 fresh guard rounds across all five NPC files: TalkBox startup HG_Talk remote wait, CharacterRemoving and Heartbeat connections, build screen/box Parent attaches and hide close-message eligibility are guarded; NpcTalk isPerson Humanoid lookup and start duplicate child, nested descendant and orphan prompt Name reads are guarded; People build/stand HumanoidRootPart lookups, walkLoop Humanoid lookup and heartbeat player HumanoidRootPart lookup are guarded; TownFolk start TownFolk folder create/name/attach, clearAt call, nearestDoorway call and cfg.x/cfg.z reads are guarded; DeepWell buildPortal prompt/model attaches, spawnGirls old folder lookup and girls folder create/name/attach, and start new DeepWellControl create/name/attach are guarded. Existing pinned lines were kept inside their new pcall guards; assertions were not weakened.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 12 remaining skips are environment-gated, not failures. Real Studio Play is still owed.
- **Studio Play checklist owed on TahaLaptop (one real proof is enough; 0 frames taken here):**
  1. Open BETA v828 in Studio Play and walk Wellmouth: each named NPC and TownFolk person shows the Talk prompt on E; talk opens the one box, reveals the speaker name and shows up to three short lines. Confirm Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip and Ottilie each give three lines.
  2. Talk and close checks: the box opens and closes cleanly on all four ways out (shared Close button, tap outside, Escape, bag key); labels clear, walk speed returns, TalkClear is false after close, and Output shows no attribute or visibility errors from the pass 26 startup/build/hide guards.
  3. Open a talk box and change the window to a short phone-like 320x400 viewport: the box moves up, keeps a valid rect, and stays clear of the bars; confirm no layout error and no overlap with bag, guide or HUD.
  4. Talk to Toby or Rowe while they walk: they pause for the talk, then resume; no walker freezes forever, bunches up, or errors while moving; walk speed stays at or below 24.
  5. Restart TownFolk, NpcTalk and Deep Well in Play: there is exactly one Talk prompt per person, no nested duplicate or orphan prompt remains, every person stays attached under TownFolk, TownFolk and DeepWellGirls folders exist, the Deep Well portal sits under workspace with its prompt under Portal step, DeepWellControl sits under ServerStorage, girls stay quiet and hidden, DeepWell.cheer still works for a pulled girl, and the portal pulse rings restore their colour without errors.
  6. Walk to a crowded spot and let the town settle: all nine named people appear, at least 10 studs separate standers, and the two walkers loop clear without piling up or bunching on one another or the player; check Output for any pcall guard errors during startup, prompt scans, town rebuild and portal build.
  7. Check the Output window for errors during the above; then stop Play. Do not save or publish.
