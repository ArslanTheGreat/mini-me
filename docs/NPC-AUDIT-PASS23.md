# NPC audit - pass 23 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 23 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 23 was free on main after pass 22 closed (`docs/NPC-AUDIT-PASS22.md`) at `4b4457e9d`;
claimed at 2026-12-18 13:09 CST. No closed pass was overwritten. Pass 22 recorded no pass 23 started, so
pass 23 started here and is closed now. Pass 24 is not started.

## What pass 23 adds beyond passes 1-22

| Round | New ground vs passes 1-22 |
|---|---|
| 1 | TalkBox.hide guards box and catcher Visible writes inside pcall |
| 2 | TalkBox.hide guards the talk box attribute clears inside pcall |
| 3 | TalkBox.say guards box and catcher Visible writes inside pcall |
| 4 | TalkBox.stopWalk guards the TalkWalk attribute write inside pcall |
| 5 | TalkBox.giveWalkBack guards the TalkWalk restore write inside pcall |
| 6 | TalkBox.watch guards the TalkClear attribute write inside pcall |
| 7 | NpcTalk.start guards the remote FindFirstChild lookup inside pcall |
| 8 | NpcTalk.start guards the workspace talk attribute writes inside pcall |
| 9 | NpcTalk.start guards each prompt property write inside pcall |
| 10 | NpcTalk second-press close guards said clear and attribute writes inside pcall |
| 11 | NpcTalk closed handler guards said clear and talk hold clear inside pcall |
| 12 | NpcTalk PlayerRemoving handler guards said clear and talk hold clear inside pcall |
| 13 | People.stand guards the stander root Anchored write inside pcall |
| 14 | People.walkLoop guards the initial MoveTo call inside pcall |
| 15 | People.animateIdle guards the idle root Parent read inside pcall |
| 16 | People heartbeat guards the stuck teleport CFrame write inside pcall |
| 17 | People heartbeat guards the player Character read inside pcall |
| 18 | TownFolk.cacheDoors guards the door Name read inside pcall |
| 19 | TownFolk.start guards attaching a built person to the folder inside pcall |
| 20 | DeepWell.pulse guards the portal and face lookups inside pcall |

## Rounds

## Round 1 - TalkBox.hide guards box and catcher Visible writes inside pcall

- **Fault / gap:** TalkBox.hide wrote box.Visible and catcher.Visible raw, so a failing visibility write could error hide before the walk speed returned. Fix: TalkBox.hide wraps box.Visible and catcher.Visible writes inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-01/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - TalkBox.hide guards the talk box attribute clears inside pcall

- **Fault / gap:** TalkBox.hide wrote the TalkOpen, TalkLines, TalkWho, TalkSpeaker, TalkText and TalkClear attributes raw, so a failed attribute write could error hide. Fix: TalkBox.hide wraps clearing TalkOpen, TalkLines, TalkWho, TalkSpeaker, TalkText and TalkClear inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-02/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - TalkBox.say guards box and catcher Visible writes inside pcall

- **Fault / gap:** TalkBox.say wrote box.Visible and catcher.Visible raw, so a failing visibility write could error say before the talk attributes were set. Fix: TalkBox.say wraps showing box.Visible and catcher.Visible inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-03/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - TalkBox.stopWalk guards the TalkWalk attribute write inside pcall

- **Fault / gap:** TalkBox.stopWalk wrote box TalkWalk raw, so a failed attribute write could error TalkBox.say before the box opened. Fix: TalkBox.stopWalk wraps the TalkWalk attribute write inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-04/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - TalkBox.giveWalkBack guards the TalkWalk restore write inside pcall

- **Fault / gap:** TalkBox.giveWalkBack wrote box TalkWalk raw before returning, so a failed restore attribute write could error hide. Fix: TalkBox.giveWalkBack wraps the TalkWalk restore attribute write inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-05/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - TalkBox.watch guards the TalkClear attribute write inside pcall

- **Fault / gap:** TalkBox.watch wrote box TalkClear raw, so a failed attribute write could error the watch loop and leave the box in a bad state. Fix: TalkBox.watch wraps the TalkClear attribute write inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-06/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - NpcTalk.start guards the remote FindFirstChild lookup inside pcall

- **Fault / gap:** NpcTalk.start called ReplicatedStorage FindFirstChild for HG_Talk raw, so a failed remote lookup could error talk setup. Fix: NpcTalk.start wraps the existing HG_Talk FindFirstChild lookup inside pcall and creates a fresh remote on failure.
- **Test:** `scripts/test/test_npc_pass23_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-07/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - NpcTalk.start guards the workspace talk attribute writes inside pcall

- **Fault / gap:** NpcTalk.start wrote the workspace HG_TalkPrompts and HG_TalkClosed attributes raw, so a failed attribute write could error startup after the people were dressed. Fix: NpcTalk.start wraps the workspace HG_TalkPrompts and HG_TalkClosed attribute writes inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-08/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - NpcTalk.start guards each prompt property write inside pcall

- **Fault / gap:** NpcTalk.start wrote every ProximityPrompt property raw, so one failed property write could error startup and skip the remaining prompt settings. Fix: NpcTalk.start wraps each prompt property write inside pcall so one bad property does not skip the rest.
- **Test:** `scripts/test/test_npc_pass23_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-09/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk second-press close guards said clear and attribute writes inside pcall

- **Fault / gap:** NpcTalk second-press close wrote said Value and the talk hold and closed attributes raw, so one failed write could error the prompt handler. Fix: NpcTalk second-press close wraps the said Value clear, HG_TalkHold clear, FireClient, HG_TalkClosed count and workspace HG_TalkClosed write inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-10/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - NpcTalk closed handler guards said clear and talk hold clear inside pcall

- **Fault / gap:** NpcTalk closed handler cleared said Value and the talk hold attribute raw, so a failed write could error the remote handler. Fix: NpcTalk closed handler wraps the said Value clear and previous person HG_TalkHold clear inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-11/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - NpcTalk PlayerRemoving handler guards said clear and talk hold clear inside pcall

- **Fault / gap:** NpcTalk PlayerRemoving handler cleared said Value and the talk hold attribute raw, so a failed write could error player removal cleanup. Fix: NpcTalk PlayerRemoving handler wraps the said Value clear and previous person HG_TalkHold clear inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-12/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People.stand guards the stander root Anchored write inside pcall

- **Fault / gap:** People.stand wrote root.Anchored raw, so a failing Anchored write could error standing a person and skip the idle record. Fix: People.stand wraps the stander root Anchored write inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-13/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - People.walkLoop guards the initial MoveTo call inside pcall

- **Fault / gap:** People.walkLoop called humanoid MoveTo raw for the first waypoint, so a failed MoveTo could error the walker setup. Fix: People.walkLoop wraps the initial humanoid MoveTo call inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-14/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People.animateIdle guards the idle root Parent read inside pcall

- **Fault / gap:** People.animateIdle read entry.root.Parent raw, so a failed Parent read could error the heartbeat for a stander. Fix: People.animateIdle wraps the idle root Parent read inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-15/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - People heartbeat guards the stuck teleport CFrame write inside pcall

- **Fault / gap:** People heartbeat wrote entry.root.CFrame raw during stuck teleport recovery, so a failed CFrame write could error the heartbeat. Fix: People heartbeat wraps the stuck teleport root CFrame write inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-16/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - People heartbeat guards the player Character read inside pcall

- **Fault / gap:** People heartbeat read player.Character raw, so a failed Character read could error the whole heartbeat for every person. Fix: People heartbeat wraps the player Character read inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-17/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TownFolk.cacheDoors guards the door Name read inside pcall

- **Fault / gap:** TownFolk.cacheDoors read d.Name raw after the BasePart check, so a failed door Name read could error the doorway scan. Fix: TownFolk.cacheDoors wraps the door Name read inside pcall and skips a failed name.
- **Test:** `scripts/test/test_npc_pass23_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-18/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TownFolk.start guards attaching a built person to the folder inside pcall

- **Fault / gap:** TownFolk.start assigned model.Parent raw, so a failed attach could error the town build and leave a half-built person behind. Fix: TownFolk.start wraps attaching the built person to the holder inside pcall, destroys the model and continues on failure.
- **Test:** `scripts/test/test_npc_pass23_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-19/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.pulse guards the portal and face lookups inside pcall

- **Fault / gap:** DeepWell.pulse called workspace FindFirstChild and portal and face FindFirstChild raw, so a failed portal lookup could error the pulse. Fix: DeepWell.pulse wraps the portal, face, beam and PortalGlow lookups inside pcall.
- **Test:** `scripts/test/test_npc_pass23_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass23/round-20/`. Fix commit `99e83f365`.
- **Proof:** TEST ONLY, 0 Studio Play frames.
## Final check

- **Claimed number:** pass 23 was free after pass 22 closed; claimed 2026-12-18 13:09 CST on main `4b4457e9d`. No closed pass overwritten. After pass 23 closes, pass 24 is not started.
- **Rounds:** 20 fresh rounds; all 20 focused tests failed first on old source then passed after their fix. Baseline run of all 20 tests on `4b4457e9d`: `Ran 20 tests in 0.129s`, `FAILED (failures=20)` - every one of the 20 tests failed. Per-round before/after logs in `captures/npc-audit-pass23/round-01..20/checks.log`; summary in `captures/npc-audit-pass23/failing-first-rounds.log`.
- **Checks on final tree:** focused pass 23 `Ran 20 tests in 0.949s OK`; all NPC pass 1-23 tests `Ran 467 tests in 9.708s OK (skipped=12)` with a real Luau binary in the worktree (447 old + 20 new = 467); five BETA/map pairs byte-identical with `cmp` (`People`, `TownFolk`, `NpcTalk`, `DeepWell`, `TalkBox`); `proof_ledger.py --check` (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3794 rows`) and `queue_check.py` (`QUEUE OK`) pass at close. `python scripts/maintain.py --check` full suite on merged tree `86d3afcd7` (before card look pass 21 and pickaxe feel pass 56 landed): `Ran 7195 tests in 171.011s, FAILED (failures=473, skipped=1722)` - 462 movement tests fail in this Windows shell because they invoke `python` (alias error 9009), 2 are the count mirror left to owners (7195 discovered vs 7163 mirrored), and 9 are outside-lane baseline failures already present on merged main; no new failure came from pass 23, and all 467 NPC tests pass.
- **Running totals (NPC lane):** 23 passes, 20 rounds per pass, 467 NPC tests discovered, 467 run OK, 12 skipped. Fix/tests commit `99e83f365`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map and protected `Pickaxe.luau` were not edited. Other lanes' failures and the count mirror are left to their owners.
- **Faults found and fixed in this pass:** 20 fresh guard rounds across all five NPC files: TalkBox hide visibility and attribute clears, say visibility, stopWalk TalkWalk write, giveWalkBack TalkWalk restore and watch TalkClear write are guarded; NpcTalk remote lookup, workspace attribute writes, prompt property writes, second-press close, closed handler and PlayerRemoving handler writes are guarded; People stand Anchored write, walkLoop initial MoveTo, animateIdle root Parent read, stuck teleport CFrame write and player Character read are guarded; TownFolk cacheDoors door Name read and start model attach are guarded; DeepWell pulse portal and face lookups are guarded. Existing pinned lines were kept inside their new pcall guards; assertions were not weakened.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 12 remaining skips are environment-gated, not failures. Real Studio Play is still owed.
- **Studio Play checklist owed on TahaLaptop (one real proof is enough; 0 frames taken here):**
  1. Open BETA v828 in Studio Play and walk Wellmouth: each named NPC and TownFolk person shows the Talk prompt on E; talk opens the one box, reveals the speaker name and shows up to three short lines. Confirm Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip and Ottilie each give three lines.
  2. Talk and close checks: the box opens and closes cleanly on all four ways out (shared Close button, tap outside, Escape, bag key); labels clear, walk speed returns, TalkClear is false after close, and Output shows no attribute or visibility errors.
  3. Open a talk box and change the window to a short phone-like 320x400 viewport: the box moves up, keeps a valid rect, and stays clear of the bars; confirm no layout error and no overlap with bag, guide or HUD.
  4. Talk to Toby or Rowe while they walk: they pause for the talk, then resume; no walker freezes forever, bunches up, or errors while moving; walk speed stays at or below 24.
  5. Restart TownFolk, NpcTalk and Deep Well in Play: there is exactly one Talk prompt per person, no nested duplicate or orphan prompt remains, every person stays attached under TownFolk, girls stay quiet and hidden, DeepWell.cheer still works for a pulled girl, and the portal pulse rings restore their colour without errors.
  6. Walk to a crowded spot and let the town settle: all nine named people appear, at least 10 studs separate standers, and the two walkers loop clear without piling up on one another or the player.
  7. Check the Output window for errors during the above; then stop Play. Do not save or publish.
