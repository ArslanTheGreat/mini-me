# NPC audit - pass 24 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 24 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 24 was free on main after pass 23 closed (`docs/NPC-AUDIT-PASS23.md`) at `165fd92d1`;
claimed at 2026-12-18 13:48 CST. No closed pass was overwritten. Pass 23 recorded no pass 24 started, so
pass 24 started here and is closed now. Pass 25 is not started.

## What pass 24 adds beyond passes 1-23

| Round | New ground vs passes 1-23 |
|---|---|
| 1 | TalkBox.hide guards the open-state box.Visible read inside pcall |
| 2 | TalkBox.say guards the talk box attribute writes inside pcall |
| 3 | TalkBox guards box.Visible reads in watch, Escape and CharacterRemoving inside pcall |
| 4 | TalkBox.panelOpen guards the SnipeHud and panel FindFirstChild lookups inside pcall |
| 5 | NpcTalk switch-to-new-NPC cleanup guards old line and old hold clears inside pcall |
| 6 | NpcTalk trigger guards the HG_TalkHold write inside pcall |
| 7 | NpcTalk trigger guards the HG_TalkCount write inside pcall |
| 8 | NpcTalk.customLinesFor guards the PersonLine attribute read inside pcall |
| 9 | People.stand guards the descendant CanCollide write inside pcall |
| 10 | People.walkLoop guards the root Anchored write inside pcall |
| 11 | People.walkLoop guards the humanoid WalkSpeed write inside pcall |
| 12 | People.place guards the model PivotTo call inside pcall |
| 13 | TownFolk.floorAt guards the hit Position Y read inside pcall |
| 14 | TownFolk.start guards the People.build call inside pcall |
| 15 | TownFolk.start guards the People.stand call inside pcall |
| 16 | TownFolk.start guards the People.sit and People.walkLoop calls inside pcall |
| 17 | DeepWell.pulse bumpLight guards the PointLight lookup inside pcall |
| 18 | DeepWell.pulse bumpLight guards the Brightness read and write inside pcall |
| 19 | DeepWell.pulse bump guards the PulseFrom and PulseTo writes inside pcall |
| 20 | DeepWell.spawnGirls guards attaching a built girl and setting Home inside pcall |

## Rounds

## Round 1 - TalkBox.hide guards the open-state box.Visible read inside pcall

- **Fault / gap:** TalkBox.hide read box.Visible raw to tell whether the box was open, so a failed visibility read could error hide before walk speed returned. Fix: TalkBox.hide wraps the open-state box.Visible read inside pcall and treats a failed read as closed.
- **Test:** `scripts/test/test_npc_pass24_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-01/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - TalkBox.say guards the talk box attribute writes inside pcall

- **Fault / gap:** TalkBox.say wrote the TalkOpen, TalkLines, TalkWho, TalkSpeaker and TalkText attributes raw, so one failed attribute write could error say. Fix: TalkBox.say wraps the five talk box attribute writes inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-02/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - TalkBox guards box.Visible reads in watch, Escape and CharacterRemoving inside pcall

- **Fault / gap:** TalkBox watch, the Escape handler and CharacterRemoving read box.Visible raw, so a failed visibility read could error the heartbeat or the respawn cleanup. Fix: TalkBox.watch, the Escape handler and CharacterRemoving wrap their box.Visible reads inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-03/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - TalkBox.panelOpen guards the SnipeHud and panel FindFirstChild lookups inside pcall

- **Fault / gap:** TalkBox.panelOpen called playerGui FindFirstChild raw for SnipeHud and for each panel, so a failed GUI lookup could error the watch loop. Fix: TalkBox.panelOpen wraps the SnipeHud and panel FindFirstChild lookups inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-04/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - NpcTalk switch-to-new-NPC cleanup guards old line and old hold clears inside pcall

- **Fault / gap:** NpcTalk switch-to-new-NPC cleanup cleared the old speaker line and hold raw, so a failed clear could error the new talk. Fix: NpcTalk switch-to-new-NPC cleanup wraps the old line clear and old hold clear inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-05/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - NpcTalk trigger guards the HG_TalkHold write inside pcall

- **Fault / gap:** NpcTalk trigger wrote the HG_TalkHold attribute raw before sending the lines, so a failed hold write could stop the talk box from opening. Fix: NpcTalk trigger wraps the HG_TalkHold write inside pcall so lines still send.
- **Test:** `scripts/test/test_npc_pass24_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-06/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - NpcTalk trigger guards the HG_TalkCount write inside pcall

- **Fault / gap:** NpcTalk trigger wrote the HG_TalkCount attribute raw before FireClient, so a failed count write could stop the talk lines. Fix: NpcTalk trigger wraps the HG_TalkCount write inside pcall so FireClient still runs.
- **Test:** `scripts/test/test_npc_pass24_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-07/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - NpcTalk.customLinesFor guards the PersonLine attribute read inside pcall

- **Fault / gap:** NpcTalk.customLinesFor read the PersonLine attribute raw, so a failed attribute read could error linesFor instead of falling back to role lines. Fix: NpcTalk.customLinesFor wraps the PersonLine attribute read inside pcall and falls back to role lines.
- **Test:** `scripts/test/test_npc_pass24_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-08/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - People.stand guards the descendant CanCollide write inside pcall

- **Fault / gap:** People.stand wrote d.CanCollide raw on every body part, so a failed collision write could error the stand setup before the idle entry was stored. Fix: People.stand wraps the descendant CanCollide writes inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-09/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.walkLoop guards the root Anchored write inside pcall

- **Fault / gap:** People.walkLoop wrote root.Anchored raw, so a failed anchor release could error walker setup before the entry was stored. Fix: People.walkLoop wraps the root Anchored release inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-10/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.walkLoop guards the humanoid WalkSpeed write inside pcall

- **Fault / gap:** People.walkLoop wrote humanoid.WalkSpeed raw, so a failed speed write could error walker setup before the entry was stored. Fix: People.walkLoop wraps the humanoid WalkSpeed write inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-11/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.place guards the model PivotTo call inside pcall

- **Fault / gap:** People.place called model:PivotTo raw, so a failed pivot could error stand or walkLoop placement. Fix: People.place wraps the model PivotTo call inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-12/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.floorAt guards the hit Position Y read inside pcall

- **Fault / gap:** TownFolk.floorAt read pos.Y raw after the hit Position lookup, so a failed Y read could error floor placement. Fix: TownFolk.floorAt wraps the hit Position Y read inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-13/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.start guards the People.build call inside pcall

- **Fault / gap:** TownFolk.start called People.build raw, so one failed build could error the whole town build instead of skipping that person. Fix: TownFolk.start wraps the People.build call inside pcall and skips a failed person.
- **Test:** `scripts/test/test_npc_pass24_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-14/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.start guards the People.stand call inside pcall

- **Fault / gap:** TownFolk.start called People.stand raw, so one failed stander setup could error the town build and skip later people. Fix: TownFolk.start wraps the People.stand call inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-15/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the People.sit and People.walkLoop calls inside pcall

- **Fault / gap:** TownFolk.start called People.sit and People.walkLoop raw, so a failed sitter or walker setup could error the town build and skip later people. Fix: TownFolk.start wraps the People.sit and People.walkLoop calls inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-16/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.pulse bumpLight guards the PointLight lookup inside pcall

- **Fault / gap:** DeepWell.pulse bumpLight called parent FindFirstChildOfClass raw, so a failed light lookup could error the whole pulse. Fix: DeepWell.pulse bumpLight wraps the PointLight lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-17/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.pulse bumpLight guards the Brightness read and write inside pcall

- **Fault / gap:** DeepWell.pulse bumpLight read and wrote item.Brightness raw, so a failed light read or write could error the portal pulse. Fix: DeepWell.pulse bumpLight wraps the Brightness read and write inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-18/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.pulse bump guards the PulseFrom and PulseTo writes inside pcall

- **Fault / gap:** DeepWell.pulse bump wrote the PulseFrom and PulseTo attributes raw, so a failed pulse attribute write could error the pulse. Fix: DeepWell.pulse bump wraps the PulseFrom and PulseTo attribute writes inside pcall.
- **Test:** `scripts/test/test_npc_pass24_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-19/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.spawnGirls guards attaching a built girl and setting Home inside pcall

- **Fault / gap:** DeepWell.spawnGirls assigned model.Parent and Home raw, so a failed girl attach could error the spawn and leave a half-built girl behind. Fix: DeepWell.spawnGirls wraps attaching the girl and setting Home inside pcall, destroys the model and continues on failure.
- **Test:** `scripts/test/test_npc_pass24_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass24/round-20/`. Fix commit `146f662eb`.
- **Proof:** TEST ONLY, 0 Studio Play frames.
## Final check

- **Claimed number:** pass 24 was free after pass 23 closed; claimed 2026-12-18 13:48 CST on main `165fd92d1`. No closed pass overwritten. After pass 24 closes, pass 25 is not started.
- **Rounds:** 20 fresh rounds; all 20 focused tests failed first on old source then passed after their fix. Baseline run of all 20 tests on `165fd92d1`: `Ran 20 tests in 0.216s`, `FAILED (failures=20)` - every one of the 20 tests failed. Per-round before/after logs in `captures/npc-audit-pass24/round-01..20/checks.log`; summary in `captures/npc-audit-pass24/failing-first-rounds.log`.
- **Checks on final tree:** focused pass 24 `Ran 20 tests in 0.019s OK`; all NPC pass 1-24 tests `Ran 487 tests in 9.238s OK (skipped=12)` with a real Luau binary in the worktree (467 old + 20 new = 487); five BETA/map pairs byte-identical with `cmp` (`People`, `TownFolk`, `NpcTalk`, `DeepWell`, `TalkBox`); `proof_ledger.py --check` (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3854 rows`) and `queue_check.py` (`QUEUE OK`) pass at close. maintain.py --check full suite on merged tree `Ran 7269 tests in 183.642s`, `FAILED (failures=473, skipped=1722)`: 462 movement shell `python` alias 9009 failures, 2 count mirror (README/feed 7249 vs 7269 discovered, left to owners), 8 outside-lane stale pins already failing on main before pass 24 (world_pass4_round20 x2, world_pass4_round8 x2, world_pass5_round3 x1, world_pass12_round10 x1, map_pass19_round19 x1, map_pass2_round3 x1), and 1 map_audit_loop failure from duplicate old map audit round 6 board blocks that the merge kept; those 3 duplicate/malformed old blocks were removed (origin main kept both formatted entries), map_audit_loop `Ran 9 tests OK`, so 472 outside-lane/count-mirror failures stay with owners; no pass 24 test or touched NPC pin failed.
- **Running totals (NPC lane):** 24 passes, 20 rounds per pass, 487 NPC tests discovered, 487 run OK, 12 skipped. Fix/tests commit `146f662eb`; pin follow-up `f8b8f6064` keeps the literal `if box and box.Visible then` line inside the round 03 pcall guard so `test_r6_audit_round18` stays green.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map and protected `Pickaxe.luau` were not edited. Other lanes' failures and the count mirror are left to their owners.
- **Faults found and fixed in this pass:** 20 fresh guard rounds across all five NPC files: TalkBox hide open-state visibility read, say attribute writes, watch/Escape/CharacterRemoving visibility reads and panelOpen FindFirstChild lookups are guarded; NpcTalk switch cleanup line/hold clears, trigger HG_TalkHold and HG_TalkCount writes and customLinesFor PersonLine read are guarded; People stand CanCollide writes, walkLoop Anchored release and WalkSpeed write, and place PivotTo call are guarded; TownFolk floorAt Position Y read and start People.build, People.stand, People.sit and People.walkLoop calls are guarded; DeepWell pulse PointLight lookup, Brightness read/write, PulseFrom/PulseTo attribute writes and spawnGirls attach/Home writes are guarded. Existing pinned lines were kept inside their new pcall guards; assertions were not weakened.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 12 remaining skips are environment-gated, not failures. Real Studio Play is still owed.
- **Studio Play checklist owed on TahaLaptop (one real proof is enough; 0 frames taken here):**
  1. Open BETA v828 in Studio Play and walk Wellmouth: each named NPC and TownFolk person shows the Talk prompt on E; talk opens the one box, reveals the speaker name and shows up to three short lines. Confirm Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip and Ottilie each give three lines.
  2. Talk and close checks: the box opens and closes cleanly on all four ways out (shared Close button, tap outside, Escape, bag key); labels clear, walk speed returns, TalkClear is false after close, and Output shows no attribute or visibility errors.
  3. Open a talk box and change the window to a short phone-like 320x400 viewport: the box moves up, keeps a valid rect, and stays clear of the bars; confirm no layout error and no overlap with bag, guide or HUD.
  4. Talk to Toby or Rowe while they walk: they pause for the talk, then resume; no walker freezes forever, bunches up, or errors while moving; walk speed stays at or below 24.
  5. Restart TownFolk, NpcTalk and Deep Well in Play: there is exactly one Talk prompt per person, no nested duplicate or orphan prompt remains, every person stays attached under TownFolk, girls stay quiet and hidden, DeepWell.cheer still works for a pulled girl, and the portal pulse rings restore their colour without errors.
  6. Walk to a crowded spot and let the town settle: all nine named people appear, at least 10 studs separate standers, and the two walkers loop clear without piling up on one another or the player.
  7. Check the Output window for errors during the above; then stop Play. Do not save or publish.

- **Final merge notes:** Final origin merge joined card look pass 23 (`main` 7270, 7290 discovered after join); pass 24 focused 20 tests `Ran 20 tests in 0.019s OK` and all NPC 487 `Ran 487 tests in 9.238s OK (skipped=12)` were rerun green on the final tree, proof_ledger `TEST ONLY: 3854 rows`, `QUEUE OK`; full suite was not rerun after that join; count mirror 7270 vs 7290 and the 8 outside-lane stale pins stay with owners.
