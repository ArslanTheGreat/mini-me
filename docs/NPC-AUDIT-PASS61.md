# NPC audit pass 61 - TEST ONLY

Base after fresh origin fetch before start: `5992d7917` (origin main already at local HEAD, merge no-op, no conflicts). Fix/tests: `0d33e49be`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **10 stud prompt edge under movement.** `TalkBox.luau` adds a live prompt edge state machine (`promptEdgeBase`, `promptRawDistance`, `clearTalkPromptEdge`, `updateTalkPromptEdge`). The base talk radius 10 studs is stored once. When inside, the prompt stays open through the 0.75 stud band (up to 10.75) without a second open. Past 10.75 it clears once and resets the base radius. `PromptShown`, `PromptHidden`, the watch loop and `resetTalkPromptState` keep the state clean. Oscillating around 10 to 10.7 gives one open and no clear; leaving past 10.75 gives one clear; entering again gives the next single open. Exact 10 and 9 are inside, 11 is outside.
2. **Talking while riding.** `TalkBox.luau` adds `RIDE_ATTRIBUTES`, `captureRideState` and `restoreRideState`. Talk open snapshots `HG_Ride`, `HG_RideSpeed`, `HG_RideBlocked` and `HG_Gliding` on the player and character, then restores only a value that changed. Talk close snapshots before `giveWalkBack` and restores after. The old pass 56 ride guards still skip stop walk and walk restore while riding. The talk never cancels a ride or writes a different ride speed.
3. **Same NPC talked to twice in a row.** `NpcTalk.luau` adds `lastClose`, `samePressClose` and `markPressClose`. A second-press close marks that press. A leftover duplicate click or prompt event from the same press is ignored for 0.35 seconds, so it cannot reopen. A manual X close sends `closed` and clears `lastClose`; a new press opens at once with one box and one prompt. Click and prompt routes both use the guard and clear it on a real new talk, death, respawn and leave.
4. **NPC walk leaves prompt range mid talk.** `NpcTalk.luau` adds `RANGE_MARGIN = 0.75`, `modelTalkPosition`, `playerTalkPosition`, `refreshTalkRanges` and `closeRangeTalk`. One Heartbeat watcher refreshes the hold expiry while the player is within 10 studs, so `People` keeps the walker paused in range. If the NPC moves past 10.75 studs, the talk closes clean: hold released, last line cleared, guidance finished, client gets the empty close, `HG_TalkClosed` and `HG_TalkRangeClosed` count, and no box stays open.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | TalkBox edge state helpers and map parity | Added edge base, distance, clear and update helpers with show and clear counters. | `captures/npc-audit-pass61/round-01/` TEST ONLY |
| 02 | PromptShown and PromptHidden count one open and one clear | Shown marks the open; Hidden clears only when outside the band. | `captures/npc-audit-pass61/round-02/` TEST ONLY |
| 03 | Watch updates live prompt edges and keeps old gate pin | Added edge loop beside the old refreshTalkPrompts call. | `captures/npc-audit-pass61/round-03/` TEST ONLY |
| 04 | promptInRange uses stored base and keeps pass 60 pins | Base radius read from edge state; old enter and margin lines stay. | `captures/npc-audit-pass61/round-04/` TEST ONLY |
| 05 | Strafe across edge and band gives one open and one clear per cycle | Model proves 1 open and 1 clear around 10 to 10.7 and 10.8 exit, 2 and 2 over two cycles. | `captures/npc-audit-pass61/round-05/` TEST ONLY |
| 06 | Ride snapshot helpers and map parity | Added RIDE_ATTRIBUTES, captureRideState and restoreRideState. | `captures/npc-audit-pass61/round-06/` TEST ONLY |
| 07 | Open and close guard ride around old pins | Talk open and close snapshot before old stopWalk/giveWalkBack calls and restore after. | `captures/npc-audit-pass61/round-07/` TEST ONLY |
| 08 | Restore writes only a changed ride signal | Restore compares each ride attribute before writing; pass 56 ride guards stay. | `captures/npc-audit-pass61/round-08/` TEST ONLY |
| 09 | TalkBox never cancels ride or changes speed | No direct ride attribute writes in TalkBox; ride restore uses snapshot only. | `captures/npc-audit-pass61/round-09/` TEST ONLY |
| 10 | Ride state stays equal after talk lifecycle | Model proves zero writes when ride state is unchanged and restore calls are present. | `captures/npc-audit-pass61/round-10/` TEST ONLY |
| 11 | Recent close guard helpers exist | Added lastClose, samePressClose and markPressClose with 0.35 second window. | `captures/npc-audit-pass61/round-11/` TEST ONLY |
| 12 | Click route ignores leftover close event and marks second press | samePressClose check before duplicate check; markPressClose in second-press close. | `captures/npc-audit-pass61/round-12/` TEST ONLY |
| 13 | Prompt route ignores leftover close event and marks second press | samePressClose check before duplicate check; markPressClose in second-press close. | `captures/npc-audit-pass61/round-13/` TEST ONLY |
| 14 | Guard state clears on reset, leave and reopen | Reset, leave and new valid open clear lastClose. | `captures/npc-audit-pass61/round-14/` TEST ONLY |
| 15 | Second-press close blocks duplicate but manual close allows reopen | Guard marks only the two second-press branches; closed action allows immediate new open. | `captures/npc-audit-pass61/round-15/` TEST ONLY |
| 16 | Range watcher constants and position helpers | Added RANGE_MARGIN and speaker/player position reads. | `captures/npc-audit-pass61/round-16/` TEST ONLY |
| 17 | In range refreshes hold; out of range closes clean | Refresh extends hold up to 10 studs and closes beyond 10.75 with empty client close. | `captures/npc-audit-pass61/round-17/` TEST ONLY |
| 18 | Range watcher wires once inside NpcTalk.start | rangeWired guard connects one Heartbeat; rangeLink kept. | `captures/npc-audit-pass61/round-18/` TEST ONLY |
| 19 | People walker hold fits range refresh | People still reads HG_TalkHold and pauses; NpcTalk refreshes expiry in range. | `captures/npc-audit-pass61/round-19/` TEST ONLY |
| 20 | BETA and map copies stay identical with all four fixes | Six pairs match byte-for-byte; pass 61 markers present. | `captures/npc-audit-pass61/round-20/` TEST ONLY |

## Checks

- Fresh origin fetch before start: origin main equal to local HEAD `5992d7917`; merge no-op, no conflicts.
- Fail-first against clean pre-fix worktree at `5992d7917`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 61 on edited tree: `Ran 20 tests OK`.
- All NPC suite: `Ran 1232 tests OK (skipped=172)`.
- BETA/map byte-identical: `People.luau`, `TalkBox.luau`, `Guidance.luau`, `GuidanceHud.luau`, `NpcTalk.luau`, `TownFolk.luau`. Map-only `Ride.luau` is outside this pass and untouched.
- Two old pass 32/35 pins needed the exact old last-press pcall kept beside the new guard; no old assertion was weakened.
- 20 `npc pass 61` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `proof_ledger.py --check` clean; `queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. Strafe in and out across the 10 stud talk edge many times: prompt opens once at 10, stays through 10.7, clears once past 10.75, and opens once again on re-entry with no flicker or double open.
2. Ride a bike, skates or board to an NPC and open the talk: the ride stays active with the same speed, and closing the talk leaves the ride exactly as before.
3. Talk to one NPC, close and reopen at once several times: one box only and one prompt per press, including closing by the second prompt press.
4. Start a talk with a walking NPC: it holds in range while talking; if it walks out of range the box closes clean with no box left open.
5. Confirm no red Output from People, TalkBox, NpcTalk or Ride. Earlier pass checklists remain owed.
