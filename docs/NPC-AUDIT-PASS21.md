# NPC audit - pass 21 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 21 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 21 was free on main after pass 20 closed (`docs/NPC-AUDIT-PASS20.md`) at `a895a9832`;
claimed at 2026-12-18 12:05 CST. No closed pass was overwritten. Pass 20 recorded no pass 21
started, so pass 21 started here and is closed now. Pass 22 is not started.

## What pass 21 adds beyond passes 1-20

| Round | New ground vs passes 1-20 |
|---|---|
| 1 | NpcTalk parses cleanly and walker speed clamps to 24 |
| 2 | NpcTalk rejects a blank PersonName outside TownFolk |
| 3 | TalkBox shortName breaks long names at a word boundary |
| 4 | TalkBox shortName drops trailing comma, semicolon and colon |
| 5 | TalkBox.hide clears the TalkClear layout flag |
| 6 | NpcTalk reuses and moves nested talk prompts and destroys extras |
| 7 | People ignores a legacy boolean HG_TalkHold instead of freezing the walker |
| 8 | NpcTalk.clipLine measures UTF-8 characters, not bytes |
| 9 | NpcTalk.nameFor guards the PersonName attribute read |
| 10 | NpcTalk guards destroying a malformed wrong-class old remote |
| 11 | People.nearWalker guards the other walker Position read |
| 12 | People heartbeat reads the live root Position inside pcall and uses that anchor for gaps and recovery |
| 13 | NpcTalk.nameFor guards the Humanoid lookup |
| 14 | TownFolk.floorAt guards the workspace raycast |
| 15 | TownFolk.clearAt guards the overlap query and fails closed |
| 16 | TownFolk.cacheDoors guards the workspace descendant scan |
| 17 | DeepWell.cheer rejects non-string ids and guards the attribute write |
| 18 | DeepWell.pulse guards ring colour reads, writes and delayed restore |
| 19 | TalkBox re-places an open box when the viewport changes |
| 20 | DeepWell.buildGirl stores sanitized string girl attributes |

## Rounds

## Round 1 - NpcTalk parses cleanly and walker speed clamps to 24

- **Fault / gap:** NpcTalk had a duplicate NpcTalk.LINES = { line and People.walkLoop dropped the safeWalkSpeed clamp. Fix: Removed the duplicate NpcTalk.LINES = { line; restored safeWalkSpeed in People.walkLoop; repaired stale Luau test shims and old mocks without weakening assertions.
- **Test:** `scripts/test/test_npc_pass21_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-01/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - NpcTalk rejects a blank PersonName outside TownFolk

- **Fault / gap:** NpcTalk.isPerson accepted a whitespace-only PersonName outside TownFolk and put a Talk prompt on it. Fix: NpcTalk.isPerson rejects a whitespace-only PersonName outside TownFolk while keeping empty-string fallback names.
- **Test:** `scripts/test/test_npc_pass21_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-02/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - TalkBox shortName breaks long names at a word boundary

- **Fault / gap:** TalkBox.shortName split a long speaker name in the middle of a word and put it on the name line. Fix: TalkBox.shortName cuts a long speaker name at the last space within MAX_NAME before adding dots.
- **Test:** `scripts/test/test_npc_pass21_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-03/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - TalkBox shortName drops trailing comma, semicolon and colon

- **Fault / gap:** TalkBox.shortName left a trailing comma, semicolon or colon in the revealed speaker name. Fix: TalkBox.shortName trims trailing comma, semicolon and colon from clipped and short speaker names.
- **Test:** `scripts/test/test_npc_pass21_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-04/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - TalkBox.hide clears the TalkClear layout flag

- **Fault / gap:** TalkBox.hide left TalkClear true after the box closed so the layout flag lied about an open box. Fix: TalkBox.hide sets TalkClear to false when the box closes.
- **Test:** `scripts/test/test_npc_pass21_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-05/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - NpcTalk reuses and moves nested talk prompts and destroys extras

- **Fault / gap:** NpcTalk left a nested HG_TalkPrompt where it was and created a second prompt on the model. Fix: NpcTalk.start scans model descendants for HG_TalkPrompt inside pcall, moves a nested one onto the model and destroys extras.
- **Test:** `scripts/test/test_npc_pass21_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-06/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - People ignores a legacy boolean HG_TalkHold instead of freezing the walker

- **Fault / gap:** People heartbeat treated boolean HG_TalkHold true as an eternal pause so the walker stood still forever. Fix: People heartbeat ignores boolean HG_TalkHold true so a legacy boolean cannot freeze a walker forever.
- **Test:** `scripts/test/test_npc_pass21_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-07/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - NpcTalk.clipLine measures UTF-8 characters, not bytes

- **Fault / gap:** NpcTalk.clipLine counted bytes, so a 30-letter accented line was clipped early as if it were over 46 letters. Fix: NpcTalk.clipLine counts UTF-8 characters with lineTooLong and clipLineChars instead of counting bytes.
- **Test:** `scripts/test/test_npc_pass21_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-08/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - NpcTalk.nameFor guards the PersonName attribute read

- **Fault / gap:** NpcTalk.nameFor let a PersonName attribute read error stop the talk trigger. Fix: NpcTalk.nameFor reads PersonName inside pcall and falls back to humanoid or model label on error.
- **Test:** `scripts/test/test_npc_pass21_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-09/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk guards destroying a malformed wrong-class old remote

- **Fault / gap:** NpcTalk.start let a wrong-class HG_Talk remote whose Destroy throws stop the fresh remote and all prompts. Fix: NpcTalk.start wraps old wrong-class remote Destroy inside pcall and still creates a fresh RemoteEvent.
- **Test:** `scripts/test/test_npc_pass21_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-10/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.nearWalker guards the other walker Position read

- **Fault / gap:** People.nearWalker let a bad other walker root Position read error the heartbeat for every walker. Fix: People.nearWalker reads the other walker root Position inside pcall and skips that walker if the read fails.
- **Test:** `scripts/test/test_npc_pass21_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-11/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People heartbeat reads the live root Position inside pcall and uses that anchor for gaps and recovery

- **Fault / gap:** People heartbeat read raw root.Position for the anchor, waypoint gap and stuck recovery outside pcall. Fix: People heartbeat reads root.Position inside pcall and uses that anchor for waypoint gap, direction, pause holds and stuck recovery.
- **Test:** `scripts/test/test_npc_pass21_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-12/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - NpcTalk.nameFor guards the Humanoid lookup

- **Fault / gap:** NpcTalk.nameFor let a failed Humanoid lookup error the talk trigger instead of falling back to the model label. Fix: NpcTalk.nameFor guards the Humanoid FindFirstChildOfClass lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass21_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-13/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.floorAt guards the workspace raycast

- **Fault / gap:** TownFolk.floorAt let a workspace raycast error stop town placement. Fix: TownFolk.floorAt wraps workspace:Raycast inside pcall and returns nil on failure.
- **Test:** `scripts/test/test_npc_pass21_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-14/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.clearAt guards the overlap query and fails closed

- **Fault / gap:** TownFolk.clearAt let a workspace overlap query error stop town placement instead of failing closed. Fix: TownFolk.clearAt wraps workspace:GetPartBoundsInBox inside pcall and fails closed on a failed query.
- **Test:** `scripts/test/test_npc_pass21_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-15/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.cacheDoors guards the workspace descendant scan

- **Fault / gap:** TownFolk.cacheDoors let a workspace descendant scan error stop doorway caching. Fix: TownFolk.cacheDoors wraps workspace:GetDescendants inside pcall and stops with empty doors on failure.
- **Test:** `scripts/test/test_npc_pass21_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-16/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.cheer rejects non-string ids and guards the attribute write

- **Fault / gap:** DeepWell.cheer indexed the girl table with a non-string key and let a failed cheer attribute write error the caller. Fix: DeepWell.cheer returns early on a non-string girl id and wraps the CheerUntil attribute write inside pcall.
- **Test:** `scripts/test/test_npc_pass21_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-17/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.pulse guards ring colour reads, writes and delayed restore

- **Fault / gap:** DeepWell.pulse let a malformed ring colour read, write or delayed restore error the portal pulse. Fix: DeepWell.pulse wraps ring colour read, write and delayed restore inside pcall.
- **Test:** `scripts/test/test_npc_pass21_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-18/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox re-places an open box when the viewport changes

- **Fault / gap:** TalkBox.watch never called place() for an open box, so a viewport change left the box at its old position. Fix: TalkBox.watch calls place() before reading the viewport so an open box moves on a viewport change; test mock follows viewport height.
- **Test:** `scripts/test/test_npc_pass21_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-19/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.buildGirl stores sanitized string girl attributes

- **Fault / gap:** DeepWell.buildGirl copied non-string name, line or role values straight into SetAttribute. Fix: DeepWell.buildGirl sanitizes GirlName, GirlLine and GirlRole to strings before SetAttribute.
- **Test:** `scripts/test/test_npc_pass21_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass21/round-20/`. Fix commit `eab0cb463`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Final check

- **Claimed number:** pass 21 was free after pass 20 closed; claimed 2026-12-18 12:05 CST on main `a895a9832`. No closed pass overwritten. After pass 21 closes, pass 22 is not started.
- **Rounds:** 20 fresh rounds; all 20 focused tests failed first on old source then passed after their fix. Baseline run of all 20 tests on `a895a9832`: `Ran 20 tests in 0.142s`, `FAILED (failures=19, errors=1)` - every one of the 20 tests failed (round 8 raised on the missing helper before the fix). Per-round before/after logs in `captures/npc-audit-pass21/round-01..20/checks.log`; summary in `captures/npc-audit-pass21/failing-first-rounds.log`.
- **Checks on final tree:** focused pass 21 `Ran 20 tests in 0.684s OK`; all NPC pass 1-21 tests `Ran 427 tests in 7.389s OK (skipped=12)` with a real Luau binary in the worktree (407 old + 20 new = 427); five BETA/map pairs byte-identical with `cmp` (`People`, `TownFolk`, `NpcTalk`, `DeepWell`, `TalkBox`); `proof_ledger.py --check` and `queue_check.py` pass at close.
- **Running totals (NPC lane):** 21 passes, 20 rounds per pass, 427 NPC tests discovered, 427 run OK, 12 skipped. Fix/tests commit `eab0cb463`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy's 13 read-only files, pickaxe, movement, HUD, lighting, card, map and protected `Pickaxe.luau` were not edited. Other lanes' failures and the count mirror are left to their owners.
- **Faults found and fixed in this pass:** duplicate `NpcTalk.LINES = {` made NpcTalk fail to parse on main; `People.walkLoop` lost the `safeWalkSpeed` clamp; stale Luau shims/mocks were repaired (cloud runs had skipped 129 Luau shim tests) and `test_npc_pass1.py` expected the old 2-line shopkeeper exchange instead of the 3-line pass 20 exchange (assertions were not weakened); 19 new guard/behaviour rounds above.
- **Faults found but not fixed:** none left in the NPC lane by this pass. The 12 remaining skips are environment-gated, not failures. Real Studio Play is still owed.
- **Studio Play checklist owed on TahaLaptop (one real proof is enough; 0 frames taken here):**
  1. Open BETA v828 in Studio Play and walk Wellmouth: each named NPC and TownFolk person shows the Talk prompt on E; talk opens the one box, reveals the speaker name with the gold WhoRule, and shows up to three short lines. Confirm Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip and Ottilie each give three lines.
  2. Long-name and punctuation talk checks: a long speaker name breaks at a word with dots; a name ending in comma/semicolon/colon shows without it; accented UTF-8 names/lines up to 46 characters are not clipped early.
  3. Close the talk box all four ways (shared Close button, tap outside, Escape, bag key) and confirm the box hides, walk speed returns, and TalkClear is false after close.
  4. Talk to Toby or Rowe while they walk: they pause for the talk, then resume; no walker freezes forever after a talk hold, no walker bunches up, and walk speed stays at or below 24.
  5. Open a talk box, change the window to a short phone-like 320x400 viewport: the box moves up and stays clear of the bars; confirm no overlap with the bag, guide or HUD.
  6. Restart TownFolk and Deep Well in Play: there is exactly one Talk prompt per person (no nested duplicate or orphan), the Deep Well girls stay quiet and hidden, DeepWell.cheer still works for a pulled girl, and the portal pulse rings restore their colour.
  7. Check the Output window for errors during the above; then stop Play. Do not save or publish.
