# NPC audit - pass 20 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 20 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 20 was free on newest main after pass 19 closed at `a33401c6c`; claimed at `c22a63806`
(2026-12-18 02:30 CST). No closed pass was overwritten. Pass 20 is the final polish pass of
Master's about-20 NPC passes: whole-lane dialog, look, spread and talk polish. No NPC pass 21
is started here.

## What pass 20 adds beyond passes 1-19

| Round | New ground vs passes 1-19 |
|---|---|
| 1 | Marlow gets a three-line dialog exchange |
| 2 | Ida gets a three-line dialog exchange |
| 3 | Nell gets a three-line dialog exchange |
| 4 | Sedge gets a three-line dialog exchange |
| 5 | Bram gets a three-line dialog exchange |
| 6 | Toby gets a three-line dialog exchange |
| 7 | Rowe gets a three-line dialog exchange |
| 8 | Pip gets a three-line dialog exchange; old 47-letter first line shortened so 'Me.' is not clipped |
| 9 | Ottilie gets a three-line dialog exchange |
| 10 | Deep Well girls get three short lines; old 59/72-letter first lines shortened |
| 11 | blocked or missing walker loops fall back to a clear standing spot instead of vanishing |
| 12 | NpcTalk role fallback and DEFAULT get three short lines each |
| 13 | TalkBox draws a gold WhoRule between the revealed name and dialog rows |
| 14 | TownFolk guards the old folder destroy on a restart |
| 15 | People sets HealthDisplayType AlwaysOff as well as zero name and health distance |
| 16 | Deep Well buildGirl only passes string line2 and line3 extra lines |
| 17 | TownFolk findSpot ring reaches 15 studs for crowded areas |
| 18 | TalkBox sets TalkSpeaker to the raw revealed name and clears it on hide |
| 19 | NpcTalk lastLineFor guards creating and attaching HG_LastLine with a detached fallback |
| 20 | DeepWell spawnGirls guards the old folder destroy |

## Rounds

## Round 1 - Marlow gets a three-line dialog exchange

- **Fault / gap:** Marlow had one dialog line, so the talk box closed after a single sentence. Fix: Marlow now has three short lines: tools, Glimmer and a dry lantern, each at most 46 letters.
- **Test:** `scripts/test/test_npc_pass20_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-01/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - Ida gets a three-line dialog exchange

- **Fault / gap:** Ida had one dialog line, so the talk box closed after a single sentence. Fix: Ida now has three short lines: the early queue, the slow board and a miner's patience.
- **Test:** `scripts/test/test_npc_pass20_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-02/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - Nell gets a three-line dialog exchange

- **Fault / gap:** Nell had one dialog line, so the talk box closed after a single sentence. Fix: Nell now has three short lines: lantern and Glimmer, light in the dark and Glimmer up her sleeve.
- **Test:** `scripts/test/test_npc_pass20_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-03/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - Sedge gets a three-line dialog exchange

- **Fault / gap:** Sedge had two dialog lines and no word on the pull that wakes the Deep Well. Fix: Sedge now has three short lines, adding the pull that wakes the girls.
- **Test:** `scripts/test/test_npc_pass20_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-04/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - Bram gets a three-line dialog exchange

- **Fault / gap:** Bram had one dialog line, so the talk box closed after a single sentence. Fix: Bram now has three short lines: cut at the bench, steel memory and a core's worth.
- **Test:** `scripts/test/test_npc_pass20_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-05/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - Toby gets a three-line dialog exchange

- **Fault / gap:** Toby had one dialog line, so the talk box closed after a single sentence. Fix: Toby now has three short lines: the dry day, the ring walk and the honest ring.
- **Test:** `scripts/test/test_npc_pass20_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-06/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - Rowe gets a three-line dialog exchange

- **Fault / gap:** Rowe had one dialog line, so the talk box closed after a single sentence. Fix: Rowe now has three short lines: the loud falls, the seams below and the dry spray line.
- **Test:** `scripts/test/test_npc_pass20_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-07/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - Pip gets a three-line dialog exchange

- **Fault / gap:** Pip had one dialog line and it was 47 letters, so NpcTalk clipped the final 'Me.' off. Fix: Pip now has three short lines, with the first rewritten to 'I keep this Wellmouth street clean. Me.' at 40 letters.
- **Test:** `scripts/test/test_npc_pass20_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-08/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - Ottilie gets a three-line dialog exchange

- **Fault / gap:** Ottilie had one dialog line, so the talk box closed after a single sentence. Fix: Ottilie now has three short lines: the Deep Well view, warm stones and waiting until dusk.
- **Test:** `scripts/test/test_npc_pass20_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-09/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Deep Well girls get a three-line dialog exchange

- **Fault / gap:** Mica Vale and Pippa Posy each had one long line (59 and 72 letters) that NpcTalk clipped, and buildGirl passed only girl.line. Fix: DeepWell.GIRLS adds line2 and line3 for both girls and buildGirl passes all three; the first lines are short (42 and 43 letters).
- **Test:** `scripts/test/test_npc_pass20_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-10/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - blocked walkers stand on a clear spot instead of vanishing

- **Fault / gap:** A walker whose loop had no solid ground or was blocked was skipped with continue, so Wellmouth could lose Toby or Rowe. Fix: TownFolk.start clears loopPath on a missing or blocked loop, finds a clear spot with findSpot, builds the walker as a stander and occupies only that spot.
- **Test:** `scripts/test/test_npc_pass20_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-11/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - NpcTalk role fallback and default have three short lines

- **Fault / gap:** Eight NpcTalk.LINES roles and NpcTalk.DEFAULT had only two lines, so a fallback NPC gave a shorter exchange than a named one. Fix: All nine roles and DEFAULT now have three unique lines of 46 letters or less.
- **Test:** `scripts/test/test_npc_pass20_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-12/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TalkBox draws a gold rule under the revealed name

- **Fault / gap:** The revealed speaker name sat directly above the first dialog row with nothing between them. Fix: TalkBox adds WhoRule, a 1 px gold rule (186,146,84) 3 px under the name and 3 px above the first dialog row.
- **Test:** `scripts/test/test_npc_pass20_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-13/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk guards the old folder destroy on a restart

- **Fault / gap:** TownFolk.start destroyed an existing TownFolk folder raw, so a malformed old folder could error a restart. Fix: The existing holder destroy is wrapped in pcall.
- **Test:** `scripts/test/test_npc_pass20_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-14/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People turns health display off as well as name display

- **Fault / gap:** People hid name and health distance but never set HealthDisplayType, leaving the humanoid health display on its default. Fix: People.build sets humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff.
- **Test:** `scripts/test/test_npc_pass20_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-15/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Deep Well buildGirl only passes string extra lines

- **Fault / gap:** buildGirl would pass any non-string line2 or line3 value into the dialog list and could break the talk lines. Fix: buildGirl builds girlLines from girl.line and inserts line2 and line3 only when type(...) == 'string'.
- **Test:** `scripts/test/test_npc_pass20_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-16/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TownFolk findSpot ring reaches 15 studs for crowded areas

- **Fault / gap:** findSpot stopped at 12.5 studs, so a crowded street could fail to place a person even with clear ground nearby. Fix: The findSpot ring adds eight 15-stud offsets while keeping MIN_SPOT = 10.
- **Test:** `scripts/test/test_npc_pass20_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-17/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TalkBox exposes and clears the raw speaker name

- **Fault / gap:** TalkBox exposed only the uppercase TalkWho attribute, losing the raw case of the revealed name, and hide cleared only TalkWho. Fix: say sets TalkSpeaker to shownName and hide clears TalkSpeaker to an empty string.
- **Test:** `scripts/test/test_npc_pass20_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-18/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - NpcTalk lastLineFor guards creating and attaching HG_LastLine

- **Fault / gap:** lastLineFor created and parented HG_LastLine raw, so a malformed model could error the talk prompt. Fix: lastLineFor creates and attaches HG_LastLine inside pcall and falls back to a detached StringValue if the attach fails.
- **Test:** `scripts/test/test_npc_pass20_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-19/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell spawnGirls guards the old folder destroy

- **Fault / gap:** spawnGirls destroyed an old DeepWellGirls folder raw, so a malformed old tree could stop the girls spawning. Fix: The old folder destroy is wrapped in pcall.
- **Test:** `scripts/test/test_npc_pass20_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass20/round-20/`. Fix commit `92c749ba0`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Final check

- **Claimed number:** pass 20 was free on newest main after pass 19 closed at `a33401c6c`; claimed at `c22a63806` (02:30 CST). No closed pass was overwritten. After pass 20 closes, pass 21 is not started on this lane.
- **Rounds:** 20 fresh rounds; all 20 tests failed first on old source (`Ran 20 tests in 0.008s`, `FAILED (failures=20)`) and all 20 passed after the fixes (`Ran 20 tests in 0.009s`, `OK`). Failing-first log in `captures/npc-audit-pass20/failing-first.log`.
- **Checks:** focused pass 20 `Ran 20 tests in 0.009s OK`; all NPC pass 1-20 tests `Ran 407 tests in 0.227s OK (skipped=129)` (129 Luau shim tests skip because this cloud chat has no Luau binary); five BETA/map pairs byte-identical with `cmp` (`People`, `NpcTalk`, `TownFolk`, `DeepWell`, `TalkBox`).
- **Running totals (NPC lane):** 20 passes, 20 rounds per pass, 407 NPC tests discovered (278 run here, 129 shim-skipped). Master's goal of about 20 NPC passes is met on the repo side.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map and protected `Pickaxe.luau` were not edited. Other lanes' failures and the count mirror are left to their owners.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 129 Luau shim tests cannot run here (no Luau binary in this cloud chat) and need a run on a machine with Luau; they stay skipped, not failed.
- **Still owed:** real Studio Play proof on TahaLaptop for the NPC talk, prompt, walker, R6 look, spread and talk box behaviour covered here; one real proof is enough. No Studio Play frame was taken in this pass.
