# NPC audit - pass 47 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish. No Studio writes.
`SAVE-LOCK.md` read only, never edited. Pass 47 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit, protected `Pickaxe.luau` and `Tools.luau` untouched, movement and mine untouched. Pass 46 and pass 27 to 45 guards and play-fault fixes stay intact. Outfits were not changed.

Pass 46 closed on main at `0fd814a65`. This pass started on `0fd814a65`. Fix and test commit `687bf0041`. Origin/main moved during close to `ab6301762` (pickaxe feel passes 79 and 80, map audit pass 45, card audit pass 46) and was merged keeping both sides in `eacfe9a85`. Final merged count mirror 9049 after origin card audit pass 47 merge.

## Focus

What the player sees standing next to an NPC: facing on talk open and return to normal facing on every close route, R6 walker and sitter motion, prompts and readability, name tags and clean display copy, and Deep Well girl idle pose and facing after Summon and after another talk ends.

## What pass 47 adds

20 fresh play-facing NPC fault rounds, not pcall guards.

| Round | File | Play-facing fault | Fix |
|---|---|---|---|
| 1 | NpcTalk.luau | NpcTalk prompt and click do not remember which player opened the talk. | Talk prompt and click open set HG_TalkUserId to the speaker UserId so People can face that player. |
| 2 | NpcTalk.luau | Manual Close and second press leave the old speaker link and no return facing cue. | endTalkFace clears HG_TalkUserId and sets HG_TalkReturn on manual close, second press and press-switch routes. |
| 3 | NpcTalk.luau | Reset, player leave, NPC removal and talk switch leave stale speaker facing state. | Reset, switch, PlayerRemoving and lost-speaker routes call endTalkFace to clear UserId and set the return window. |
| 4 | NpcTalk.luau | A cast model can keep a second baked TalkPrompt beside HG_TalkPrompt. | start scans descendants and destroys extra TalkPrompt prompts that are not the chosen prompt. |
| 5 | NpcTalk.luau | A baked cast prompt with a blank or internal ObjectText shows an unreadable prompt label. | When keeping a baked cast ObjectText, a blank, Villager, Humanoid or Person_/Girl_ label falls back to NpcTalk.PROMPT. |
| 6 | NpcTalk.luau | Speaker nameFor accepts placeholder or internal Person_/Girl_ names before the real PersonId name. | internalName rejects blank, Humanoid, Villager and Person_/Girl_ values for both PersonName and DisplayName. |
| 7 | People.luau | An NPC does not face a speaker who opens talk at 8 to 10 studs. | turnBody uses reach 10 while entry.talkFace is set, and keeps reach 7 otherwise. |
| 8 | People.luau | An NPC turns to the nearest player instead of the player who opened the talk. | Heartbeat resolves HG_TalkUserId to the speaker player and uses that position as the talk face target. |
| 9 | People.luau | After talk closes the NPC keeps facing a nearby player instead of returning to home facing. | Heartbeat reads HG_TalkReturn and turnBody skips player tracking while returning so home facing wins. |
| 10 | People.luau | Walker resumes from a pause with stale rest, nudge and stuck-cycle state. | Pause end clears rest, nudges and stuckCycles and sets moving true before MoveTo. |
| 11 | People.luau | Walker keeps driving at a reached waypoint for a frame and jitters. | Waypoint reached branch calls MoveTo(anchor) and sets moving false before the rest timer. |
| 12 | People.luau | Walker resumes from waypoint rest with stale counters and moving state. | Pause and rest branches set moving false; rest end clears nudges and stuckCycles and sets moving true. |
| 13 | People.luau | A stander or sitter can start with the last walk stride stuck in R6 joints. | People.stand resets shoulders, hips, root and neck C0 to base and starts walkPhase zero. |
| 14 | People.luau | A sitter twists toward every nearby player and jitters on the seat. | People.sit marks entry.sit; turnBody and idle attention skip nearby-player turning for sitters. |
| 15 | People.luau | Idle and walk joint C0 writes can error and stop all R6 motion after a rig change. | Idle and walk joint C0 writes are inside pcall; R6 C0 remains the only motion channel. |
| 16 | TownFolk.luau | TownFolk copy leaks raw Person_ or underscore ids as a display name. | cleanCopy strips Person_/Girl_, spaces underscores, falls back to FOLK_NAMES by id and to Villager. |
| 17 | TownFolk.luau | Name tag and talk header do not share one clean display copy. | TownFolk.start sets both PersonName and Humanoid.DisplayName from the same shownCopy. |
| 18 | DeepWell.luau | DeepWell girls can carry stale talk state and old facing on spawn and cheer. | spawnGirls and DeepWell.cheer set HG_HomeOnly true and clear HG_TalkHold, HG_TalkUserId and HG_TalkReturn. |
| 19 | People.luau | A home-only DeepWell girl turns to nearby players and stops facing the portal. | People.stand reads HG_HomeOnly; turnBody and idle attention keep her on home facing next to players. |
| 20 | People.luau | A pulled DeepWell girl has no cheer idle pose after Summon. | animateIdle reads CheerUntil and lifts arms and hops through R6 joint C0, returning to normal idle when it ends. |

## Rounds

## Round 01 - NpcTalk prompt and click do not remember which player opened the talk.

- **File:** `NpcTalk.luau` (BETA and map copies byte-identical)
- **Fault:** NpcTalk prompt and click do not remember which player opened the talk.
- **Fix:** Talk prompt and click open set HG_TalkUserId to the speaker UserId so People can face that player.
- **Test:** `scripts/test/test_npc_pass47_round01.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-01/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - Manual Close and second press leave the old speaker link and no return facing cue.

- **File:** `NpcTalk.luau` (BETA and map copies byte-identical)
- **Fault:** Manual Close and second press leave the old speaker link and no return facing cue.
- **Fix:** endTalkFace clears HG_TalkUserId and sets HG_TalkReturn on manual close, second press and press-switch routes.
- **Test:** `scripts/test/test_npc_pass47_round02.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-02/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - Reset, player leave, NPC removal and talk switch leave stale speaker facing state.

- **File:** `NpcTalk.luau` (BETA and map copies byte-identical)
- **Fault:** Reset, player leave, NPC removal and talk switch leave stale speaker facing state.
- **Fix:** Reset, switch, PlayerRemoving and lost-speaker routes call endTalkFace to clear UserId and set the return window.
- **Test:** `scripts/test/test_npc_pass47_round03.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-03/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - A cast model can keep a second baked TalkPrompt beside HG_TalkPrompt.

- **File:** `NpcTalk.luau` (BETA and map copies byte-identical)
- **Fault:** A cast model can keep a second baked TalkPrompt beside HG_TalkPrompt.
- **Fix:** start scans descendants and destroys extra TalkPrompt prompts that are not the chosen prompt.
- **Test:** `scripts/test/test_npc_pass47_round04.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-04/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - A baked cast prompt with a blank or internal ObjectText shows an unreadable prompt label.

- **File:** `NpcTalk.luau` (BETA and map copies byte-identical)
- **Fault:** A baked cast prompt with a blank or internal ObjectText shows an unreadable prompt label.
- **Fix:** When keeping a baked cast ObjectText, a blank, Villager, Humanoid or Person_/Girl_ label falls back to NpcTalk.PROMPT.
- **Test:** `scripts/test/test_npc_pass47_round05.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-05/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - Speaker nameFor accepts placeholder or internal Person_/Girl_ names before the real PersonId name.

- **File:** `NpcTalk.luau` (BETA and map copies byte-identical)
- **Fault:** Speaker nameFor accepts placeholder or internal Person_/Girl_ names before the real PersonId name.
- **Fix:** internalName rejects blank, Humanoid, Villager and Person_/Girl_ values for both PersonName and DisplayName.
- **Test:** `scripts/test/test_npc_pass47_round06.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-06/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - An NPC does not face a speaker who opens talk at 8 to 10 studs.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** An NPC does not face a speaker who opens talk at 8 to 10 studs.
- **Fix:** turnBody uses reach 10 while entry.talkFace is set, and keeps reach 7 otherwise.
- **Test:** `scripts/test/test_npc_pass47_round07.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-07/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - An NPC turns to the nearest player instead of the player who opened the talk.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** An NPC turns to the nearest player instead of the player who opened the talk.
- **Fix:** Heartbeat resolves HG_TalkUserId to the speaker player and uses that position as the talk face target.
- **Test:** `scripts/test/test_npc_pass47_round08.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-08/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - After talk closes the NPC keeps facing a nearby player instead of returning to home facing.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** After talk closes the NPC keeps facing a nearby player instead of returning to home facing.
- **Fix:** Heartbeat reads HG_TalkReturn and turnBody skips player tracking while returning so home facing wins.
- **Test:** `scripts/test/test_npc_pass47_round09.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-09/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - Walker resumes from a pause with stale rest, nudge and stuck-cycle state.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** Walker resumes from a pause with stale rest, nudge and stuck-cycle state.
- **Fix:** Pause end clears rest, nudges and stuckCycles and sets moving true before MoveTo.
- **Test:** `scripts/test/test_npc_pass47_round10.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-10/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Walker keeps driving at a reached waypoint for a frame and jitters.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** Walker keeps driving at a reached waypoint for a frame and jitters.
- **Fix:** Waypoint reached branch calls MoveTo(anchor) and sets moving false before the rest timer.
- **Test:** `scripts/test/test_npc_pass47_round11.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-11/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - Walker resumes from waypoint rest with stale counters and moving state.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** Walker resumes from waypoint rest with stale counters and moving state.
- **Fix:** Pause and rest branches set moving false; rest end clears nudges and stuckCycles and sets moving true.
- **Test:** `scripts/test/test_npc_pass47_round12.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-12/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - A stander or sitter can start with the last walk stride stuck in R6 joints.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** A stander or sitter can start with the last walk stride stuck in R6 joints.
- **Fix:** People.stand resets shoulders, hips, root and neck C0 to base and starts walkPhase zero.
- **Test:** `scripts/test/test_npc_pass47_round13.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-13/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - A sitter twists toward every nearby player and jitters on the seat.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** A sitter twists toward every nearby player and jitters on the seat.
- **Fix:** People.sit marks entry.sit; turnBody and idle attention skip nearby-player turning for sitters.
- **Test:** `scripts/test/test_npc_pass47_round14.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-14/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - Idle and walk joint C0 writes can error and stop all R6 motion after a rig change.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** Idle and walk joint C0 writes can error and stop all R6 motion after a rig change.
- **Fix:** Idle and walk joint C0 writes are inside pcall; R6 C0 remains the only motion channel.
- **Test:** `scripts/test/test_npc_pass47_round15.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-15/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk copy leaks raw Person_ or underscore ids as a display name.

- **File:** `TownFolk.luau` (BETA and map copies byte-identical)
- **Fault:** TownFolk copy leaks raw Person_ or underscore ids as a display name.
- **Fix:** cleanCopy strips Person_/Girl_, spaces underscores, falls back to FOLK_NAMES by id and to Villager.
- **Test:** `scripts/test/test_npc_pass47_round16.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-16/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - Name tag and talk header do not share one clean display copy.

- **File:** `TownFolk.luau` (BETA and map copies byte-identical)
- **Fault:** Name tag and talk header do not share one clean display copy.
- **Fix:** TownFolk.start sets both PersonName and Humanoid.DisplayName from the same shownCopy.
- **Test:** `scripts/test/test_npc_pass47_round17.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-17/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell girls can carry stale talk state and old facing on spawn and cheer.

- **File:** `DeepWell.luau` (BETA and map copies byte-identical)
- **Fault:** DeepWell girls can carry stale talk state and old facing on spawn and cheer.
- **Fix:** spawnGirls and DeepWell.cheer set HG_HomeOnly true and clear HG_TalkHold, HG_TalkUserId and HG_TalkReturn.
- **Test:** `scripts/test/test_npc_pass47_round18.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-18/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - A home-only DeepWell girl turns to nearby players and stops facing the portal.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** A home-only DeepWell girl turns to nearby players and stops facing the portal.
- **Fix:** People.stand reads HG_HomeOnly; turnBody and idle attention keep her on home facing next to players.
- **Test:** `scripts/test/test_npc_pass47_round19.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-19/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - A pulled DeepWell girl has no cheer idle pose after Summon.

- **File:** `People.luau` (BETA and map copies byte-identical)
- **Fault:** A pulled DeepWell girl has no cheer idle pose after Summon.
- **Fix:** animateIdle reads CheerUntil and lifts arms and hops through R6 joint C0, returning to normal idle when it ends.
- **Test:** `scripts/test/test_npc_pass47_round20.py` failed first, then passed; proof in `captures/npc-audit-pass47/round-20/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.015s FAILED (failures=20)` (`captures/npc-audit-pass47/failing-first.log`)
- Focused pass 47: `Ran 20 tests in 0.010s OK` (`captures/npc-audit-pass47/focused-pass47.log`)
- All NPC suite: `Ran 952 tests in 0.687s OK (skipped=172)` (`captures/npc-audit-pass47/all-npc.log`)
- Count mirror: 9049; proof ledger `--check` clean; `queue_check.py` `QUEUE OK`; 20 `npc pass 47` TEST ONLY ledger rows.
- BETA and map copies byte-identical with `cmp` for `NpcTalk.luau`, `People.luau`, `TownFolk.luau`, `DeepWell.luau`.

## Owed on TahaLaptop Studio Play

1. Talk to each TownFolk NPC at 7 to 10 studs and close by Close, Escape, walking away, dying and opening a card or cinema overlay: NPC faces the speaker while open and returns to its normal facing after close.
2. Walk past walkers and stand near sitters: R6 legs and arms swing on joint C0 only, no Right Shoulder.Transform; walkers stop and start cleanly at waypoints; sitters do not twist or jitter.
3. Read the prompt label and action for talk, shop and Summon NPCs; stand two NPCs close and rejoin to check no duplicate prompt or internal name.
4. Check name tags and talk headers on all nine TownFolk for clean names and no placeholder or internal id.
5. Pull at the Deep Well: both girls cheer and face the portal after Summon and after another talk ends nearby; they settle to normal idle when CheerUntil ends.

TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.
