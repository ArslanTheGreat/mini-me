# NPC audit - pass 22 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 22 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 22 was free on main after pass 21 closed (`docs/NPC-AUDIT-PASS21.md`) at `b0a8365c1`;
claimed at 2026-12-18 12:39 CST. No closed pass was overwritten. Pass 21 recorded no pass 22 started, so
pass 22 started here and is closed now. Pass 23 is not started.

## What pass 22 adds beyond passes 1-21

| Round | New ground vs passes 1-21 |
|---|---|
| 1 | TalkBox shortName falls back to Villager for punctuation-only long names |
| 2 | TalkBox.hide guards clearing the speaker and row labels inside pcall |
| 3 | TalkBox.panelOpen guards the playerGui EdgeMenu attribute read inside pcall |
| 4 | TalkBox.panelOpen guards the panel descendant scan inside pcall |
| 5 | TalkBox.place guards the layout rect read and box write inside pcall |
| 6 | TalkBox.say guards displayName and falls back to the plain shown name inside pcall |
| 7 | TalkBox.watch guards the live HG_Talk lookup inside pcall |
| 8 | People.place guards the floor raycast and hit Position read inside pcall |
| 9 | People heartbeat guards the player HRP Position read inside pcall |
| 10 | People.blinkEyes guards the eye frame Parent read inside pcall |
| 11 | People heartbeat guards the cleanup model Parent read inside pcall |
| 12 | People heartbeat guards every walker MoveTo call inside pcall |
| 13 | NpcTalk.start guards both workspace descendant scans inside pcall |
| 14 | NpcTalk.start guards the HG_TalkDressed attribute write inside pcall |
| 15 | NpcTalk.nameFor guards the fallback model Name read inside pcall |
| 16 | NpcTalk.lastLineFor guards the HG_LastLine lookup inside pcall |
| 17 | NpcTalk orphan prompt cleanup guards parent reads, attributes and destroy inside pcall |
| 18 | TownFolk.start guards the holder descendant count scan inside pcall |
| 19 | DeepWell.pulse guards the portal child scan inside pcall |
| 20 | DeepWell.buildGirl keeps the first dialog line a string |

## Rounds

## Round 1 - TalkBox shortName falls back to Villager for punctuation-only long names

- **Fault / gap:** TalkBox.shortName turned a long punctuation-only speaker name into three dots instead of the Villager fallback. Fix: TalkBox.shortName falls back to an empty name when the clipped name is only punctuation, so TalkBox.say uses Villager.
- **Test:** `scripts/test/test_npc_pass22_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-01/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - TalkBox.hide guards clearing the speaker and row labels inside pcall

- **Fault / gap:** TalkBox.hide wrote who.Text and every row Text raw, so a malformed label could error hide. Fix: TalkBox.hide wraps clearing who.Text and rows[index].Text inside pcall.
- **Test:** `scripts/test/test_npc_pass22_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-02/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - TalkBox.panelOpen guards the playerGui EdgeMenu attribute read inside pcall

- **Fault / gap:** TalkBox.panelOpen read playerGui EdgeMenu raw, so a bad attribute read could error the watch loop and leave the box open. Fix: TalkBox.panelOpen wraps the playerGui EdgeMenu attribute read inside pcall and uses nil on failure.
- **Test:** `scripts/test/test_npc_pass22_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-03/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - TalkBox.panelOpen guards the panel descendant scan inside pcall

- **Fault / gap:** TalkBox.panelOpen called gui:GetDescendants raw, so a failed panel scan could error the watch loop. Fix: TalkBox.panelOpen wraps the panel GetDescendants loop inside pcall and returns open only on a valid true.
- **Test:** `scripts/test/test_npc_pass22_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-04/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - TalkBox.place guards the layout rect read and box write inside pcall

- **Fault / gap:** TalkBox.place read HudLayout.talkBox and wrote the box rect raw, so a bad layout rect could error TalkBox.say. Fix: TalkBox.place wraps HudLayout.talkBox and the box rect writes inside pcall and returns without moving on failure.
- **Test:** `scripts/test/test_npc_pass22_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-05/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - TalkBox.say guards displayName and falls back to the plain shown name inside pcall

- **Fault / gap:** TalkBox.say called HudLayout.displayName raw, so a failing display-name lookup could error the talk box before it opened. Fix: TalkBox.say wraps displayName inside pcall and falls back to string.upper(shownName) inside pcall.
- **Test:** `scripts/test/test_npc_pass22_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-06/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - TalkBox.watch guards the live HG_Talk lookup inside pcall

- **Fault / gap:** TalkBox.watch called ReplicatedStorage:FindFirstChild for HG_Talk raw, so a failed lookup could error the heartbeat. Fix: TalkBox.watch wraps the live HG_Talk FindFirstChild lookup inside pcall and uses nil on failure.
- **Test:** `scripts/test/test_npc_pass22_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-07/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - People.place guards the floor raycast and hit Position read inside pcall

- **Fault / gap:** People.place called workspace:Raycast and read hit.Position raw, so a failed floor cast could error placement. Fix: People.place wraps workspace:Raycast and the hit Position check inside pcall and keeps the base floor on failure.
- **Test:** `scripts/test/test_npc_pass22_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-08/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - People heartbeat guards the player HRP Position read inside pcall

- **Fault / gap:** People heartbeat read hrp.Position raw after the BasePart check, so a failing player Position read could error the heartbeat. Fix: People heartbeat wraps the player hrp.Position read inside pcall and uses nil on failure.
- **Test:** `scripts/test/test_npc_pass22_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-09/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.blinkEyes guards the eye frame Parent read inside pcall

- **Fault / gap:** People.blinkEyes read eye.frame.Parent raw, so a malformed eye frame could error the idle or walk animation. Fix: People.blinkEyes wraps the eye.frame.Parent read inside pcall while keeping the existing line and size guard.
- **Test:** `scripts/test/test_npc_pass22_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-10/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People heartbeat guards the cleanup model Parent read inside pcall

- **Fault / gap:** People heartbeat cleanup read entry.model.Parent raw, so a failing Parent read could error the whole heartbeat. Fix: People heartbeat cleanup wraps entry.model.Parent inside pcall and removes the walker on failure.
- **Test:** `scripts/test/test_npc_pass22_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-11/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People heartbeat guards every walker MoveTo call inside pcall

- **Fault / gap:** People heartbeat called entry.humanoid:MoveTo raw in pause, resume, rest and stuck recovery, so a failed MoveTo could error the heartbeat. Fix: People heartbeat wraps every walker MoveTo call in pause, resume, rest and stuck recovery inside pcall.
- **Test:** `scripts/test/test_npc_pass22_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-12/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - NpcTalk.start guards both workspace descendant scans inside pcall

- **Fault / gap:** NpcTalk.start called workspace:GetDescendants raw in both the person and orphan scans, so a failed scan could error startup. Fix: NpcTalk.start wraps both workspace:GetDescendants scans inside pcall and uses empty lists on failure.
- **Test:** `scripts/test/test_npc_pass22_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-13/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - NpcTalk.start guards the HG_TalkDressed attribute write inside pcall

- **Fault / gap:** NpcTalk.start wrote model HG_TalkDressed raw, so a failed attribute write skipped the person prompt and errored startup. Fix: NpcTalk.start wraps model:SetAttribute("HG_TalkDressed", true) inside pcall.
- **Test:** `scripts/test/test_npc_pass22_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-14/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - NpcTalk.nameFor guards the fallback model Name read inside pcall

- **Fault / gap:** NpcTalk.nameFor read the fallback model.Name raw, so a failing Name read could error the prompt trigger. Fix: NpcTalk.nameFor wraps the fallback model.Name read inside pcall and uses nil on failure.
- **Test:** `scripts/test/test_npc_pass22_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-15/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - NpcTalk.lastLineFor guards the HG_LastLine lookup inside pcall

- **Fault / gap:** NpcTalk.lastLineFor called model:FindFirstChild for HG_LastLine raw, so a failed lookup could error startup and prompt presses. Fix: NpcTalk.lastLineFor wraps model:FindFirstChild("HG_LastLine") inside pcall and uses nil on failure.
- **Test:** `scripts/test/test_npc_pass22_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-16/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - NpcTalk orphan prompt cleanup guards parent reads, attributes and destroy inside pcall

- **Fault / gap:** NpcTalk orphan cleanup read parent, attributes and called item:Destroy raw, so a bad orphan could error startup. Fix: NpcTalk orphan cleanup wraps the parent read, HG_TalkDressed GetAttribute and SetAttribute and item:Destroy inside pcall.
- **Test:** `scripts/test/test_npc_pass22_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-17/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TownFolk.start guards the holder descendant count scan inside pcall

- **Fault / gap:** TownFolk.start called holder:GetDescendants raw for the Humanoid and part counts, so a failed scan could error the town build report. Fix: TownFolk.start wraps the holder:GetDescendants count scan inside pcall, uses an empty list on failure and prints #list.
- **Test:** `scripts/test/test_npc_pass22_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-18/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.pulse guards the portal child scan inside pcall

- **Fault / gap:** DeepWell.pulse called portal:GetChildren raw, so a failed portal child scan could error the portal pulse. Fix: DeepWell.pulse wraps portal:GetChildren inside pcall and uses an empty list on failure.
- **Test:** `scripts/test/test_npc_pass22_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-19/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.buildGirl keeps the first dialog line a string

- **Fault / gap:** DeepWell.buildGirl copied a non-string first dialog line into the girl model lines. Fix: DeepWell.buildGirl keeps the first dialog line a string before adding the extra lines.
- **Test:** `scripts/test/test_npc_pass22_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass22/round-20/`. Fix commit `58557454a`.
- **Proof:** TEST ONLY, 0 Studio Play frames.
## Final check

- **Claimed number:** pass 22 was free after pass 21 closed; claimed 2026-12-18 12:39 CST on main `b0a8365c1`. No closed pass overwritten. After pass 22 closes, pass 23 is not started.
- **Rounds:** 20 fresh rounds; all 20 focused tests failed first on old source then passed after their fix. Baseline run of all 20 tests on `b0a8365c1`: `Ran 20 tests in 0.169s`, `FAILED (failures=20)` - every one of the 20 tests failed. Per-round before/after logs in `captures/npc-audit-pass22/round-01..20/checks.log`; summary in `captures/npc-audit-pass22/failing-first-rounds.log`.
- **Checks on final tree:** focused pass 22 `Ran 20 tests in 0.684s OK`; all NPC pass 1-22 tests `Ran 447 tests in 8.010s OK (skipped=12)` with a real Luau binary in the worktree (427 old + 20 new = 447); five BETA/map pairs byte-identical with `cmp` (`People`, `TownFolk`, `NpcTalk`, `DeepWell`, `TalkBox`); `proof_ledger.py --check` (`PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3718 rows`) and `queue_check.py` (`QUEUE OK`) pass at close. Follow-up commit `923b75e64` keeps the world pass 7 EdgeMenu pin line inside the round 03 pcall; `test_npc_pass22_round03` + `test_world_pass7_round11` pass (`Ran 2 tests OK`). `python scripts/maintain.py --check` full suite before that follow-up: `Ran 7151 tests in 169.417s, FAILED (failures=474, skipped=1722)` - the 1 new failure was the world pin fixed by `923b75e64`, 2 are the count mirror (owner), 462 are movement tests failing in this shell (`python` alias 9009), and 9 are outside-lane baseline failures; full suite not rerun after the pin follow-up.
- **Running totals (NPC lane):** 22 passes, 20 rounds per pass, 447 NPC tests discovered, 447 run OK, 12 skipped. Fix/tests commit `58557454a`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map and protected `Pickaxe.luau` were not edited. Other lanes' failures and the count mirror are left to their owners.
- **Faults found and fixed in this pass:** 20 fresh guard and behaviour rounds: punctuation-only long speaker names fall back to Villager; TalkBox hide, EdgeMenu, panel scan, place/layout, displayName and live remote lookup are guarded; People floor raycast and hit Position, player HRP Position, eye frame Parent, cleanup model Parent and every walker MoveTo call are guarded; NpcTalk workspace scans, dressed attribute write, fallback model Name, HG_LastLine lookup and orphan cleanup are guarded; TownFolk holder descendant scan and DeepWell portal scan are guarded; DeepWell keeps the first girl dialog line a string. Existing pinned lines were kept inside their new pcall guards; assertions were not weakened.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 12 remaining skips are environment-gated, not failures. Real Studio Play is still owed.
- **Studio Play checklist owed on TahaLaptop (one real proof is enough; 0 frames taken here):**
  1. Open BETA v828 in Studio Play and walk Wellmouth: each named NPC and TownFolk person shows the Talk prompt on E; talk opens the one box, reveals the speaker name and shows up to three short lines. Confirm Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip and Ottilie each give three lines.
  2. Talk-name checks: a long speaker name breaks at a word with dots; a punctuation-only very long name falls back to VILLAGER instead of "..."; a name ending in comma, semicolon or colon shows without it; no display-name error appears.
  3. Close the talk box all four ways (shared Close button, tap outside, Escape, bag key); confirm the box hides, the who and line labels clear, walk speed returns, and TalkClear is false after close.
  4. Open a talk box and change the window to a short phone-like 320x400 viewport: the box moves up, keeps a valid rect, and stays clear of the bars; confirm no layout error and no overlap with bag, guide or HUD.
  5. Talk to Toby or Rowe while they walk: they pause for the talk, then resume; no walker freezes forever, bunches up, or errors while moving; walk speed stays at or below 24.
  6. Restart TownFolk, NpcTalk and Deep Well in Play: there is exactly one Talk prompt per person, no nested duplicate or orphan prompt remains, girls stay quiet and hidden, DeepWell.cheer still works for a pulled girl, and the portal pulse rings restore their colour without errors.
  7. Check the Output window for errors during the above; then stop Play. Do not save or publish.
