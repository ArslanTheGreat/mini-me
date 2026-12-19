# NPC audit pass 55 - TEST ONLY

Base after fresh origin merge: `3cf6e494d` (fast-forward from pass 54 head `03993f8bc`, keeps both sides; includes newer Boofy commits). Fix/tests: `e5568d3d7`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Scope (four targets only)

1. **People - player leaves the zone and comes back mid-walk.** Added `resumeWalkersAfterLeave(plr)` and a `Players.PlayerRemoving` hook. It clears `paused`, `pause`, `rest`, `stuckFor`, `nudges` and `stuckCycles`, sets `moving = true`, and calls `MoveTo(entry.waypoints[idx])` once with a guarded index. It skips a walker still held by a different player's `HG_TalkHold`/`HG_TalkUserId`. Walkers keep one tracked entry and resume their loop instead of stopping dead or doubling up.
2. **TownFolk - walker reaches loop end and turns back.** `TownFolk.luau` drops a near-zero end segment (`(dense[#dense] - dense[1]).Magnitude < 0.5`) before accepting the loop, preventing a wrap stick or hop. `People.luau` now calls `animateWalk(entry, dt, entry.moving == true)` at the rest branch so the turn point resumes in the walk pose with no one-frame idle pose. Wrap still uses `entry.index % #entry.waypoints + 1`.
3. **NpcTalk - X close then reopen at once.** `releaseStaleTalks(player, keepModel)` now accepts nil `keepModel`, clearing every stale `HG_TalkHold`/`HG_TalkUserId` hold and old line for the player. The `closed` action calls `releaseStaleTalks(player, nil)` before reading `previous`, so an X close drops stale holds even when `last[player]` is gone. `resetPlayerTalk` also clears all holds on leave or respawn.
4. **Guidance - first-time hint fires once and does not replay on rejoin.** Added `hasTalkMemory(s)` for `npcDoneKey` and `talked`. When the save profile answers late, `record` merges pending `talked` and matching `npcDoneKey` into the restored state, then saves at once with `Save.save(player)` when the state has progress or talk memory. First-hint memory now survives a late profile and rejoin.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | People player leave resume hook | Add resumeWalkersAfterLeave and connect it to PlayerRemoving. | `captures/npc-audit-pass55/round-01/` TEST ONLY |
| 02 | People resume clears pause and stuck state | Clear paused, pause, rest, stuckFor, nudges, stuckCycles and set moving true. | `captures/npc-audit-pass55/round-02/` TEST ONLY |
| 03 | People resume respects another player hold | Check HG_TalkHold and HG_TalkUserId against leavingId. | `captures/npc-audit-pass55/round-03/` TEST ONLY |
| 04 | People resume sends one MoveTo waypoint | Guard entry.index and call MoveTo(entry.waypoints[idx]) once. | `captures/npc-audit-pass55/round-04/` TEST ONLY |
| 05 | People copies match with leave resume | Keep both copies byte-identical with the leave resume hook. | `captures/npc-audit-pass55/round-05/` TEST ONLY |
| 06 | People turn resumes in walk pose | Call animateWalk with entry.moving == true. | `captures/npc-audit-pass55/round-06/` TEST ONLY |
| 07 | People turn keeps rest and counters | Keep rest nil, counters zero and MoveTo(next waypoint) in the rest branch. | `captures/npc-audit-pass55/round-07/` TEST ONLY |
| 08 | TownFolk drops near-zero end segment | Remove dense end point when within 0.5 studs of loop start. | `captures/npc-audit-pass55/round-08/` TEST ONLY |
| 09 | TownFolk end guard before loop accept | Place the 0.5 stud guard before loopPath = dense. | `captures/npc-audit-pass55/round-09/` TEST ONLY |
| 10 | TownFolk copies match and wrap remains | Keep both copies identical and entry.index % #entry.waypoints + 1. | `captures/npc-audit-pass55/round-10/` TEST ONLY |
| 11 | NpcTalk release allows nil keepModel | Change guard to player == nil only. | `captures/npc-audit-pass55/round-11/` TEST ONLY |
| 12 | NpcTalk X close clears all holds first | Call releaseStaleTalks(player, nil) at the top of closed. | `captures/npc-audit-pass55/round-12/` TEST ONLY |
| 13 | NpcTalk leave and respawn clear all holds | Call releaseStaleTalks(player, nil) before last[player] = nil in resetPlayerTalk. | `captures/npc-audit-pass55/round-13/` TEST ONLY |
| 14 | NpcTalk X close clears hold with no previous | Call the all-hold clear before the previous check. | `captures/npc-audit-pass55/round-14/` TEST ONLY |
| 15 | NpcTalk copies match with both clears | Keep both copies identical and two releaseStaleTalks(player, nil) calls. | `captures/npc-audit-pass55/round-15/` TEST ONLY |
| 16 | Guidance hasTalkMemory tracks hint talk | Add hasTalkMemory for npcDoneKey and talked. | `captures/npc-audit-pass55/round-16/` TEST ONLY |
| 17 | Guidance restore keeps pending talked | Merge pending.talked into restored s.talked. | `captures/npc-audit-pass55/round-17/` TEST ONLY |
| 18 | Guidance restore keeps pending npcDoneKey | Copy pending.npcDoneKey when saved key is empty for the same step. | `captures/npc-audit-pass55/round-18/` TEST ONLY |
| 19 | Guidance record saves first-hint memory | Save when hasProgress or hasTalkMemory, with Save.save. | `captures/npc-audit-pass55/round-19/` TEST ONLY |
| 20 | Guidance copies match with snapshot persistence | Keep copies identical and snapshot/restore talked and npcDoneKey. | `captures/npc-audit-pass55/round-20/` TEST ONLY |

## Checks

- Fail-first against pre-fix HEAD `3cf6e494d`: `Ran 20 tests in 0.036s FAILED (failures=20)`.
- Focused pass 55 on edited tree: `Ran 20 tests in 0.005s OK`.
- All NPC suite: `Ran 1112 tests in 5.902s OK (skipped=172)`.
- BETA/map byte-identical: `People.luau`, `TownFolk.luau`, `NpcTalk.luau`, `Guidance.luau`.
- Stale pins refreshed tests only for origin's Guidance/NpcTalk v900 wording changes and the pass 55 `hasTalkMemory` condition.
- 20 `npc pass 55` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Owed on TahaLaptop Studio Play

1. Leave and rejoin while Toby or Rowe is mid-walk: each walker resumes its own loop, with no stop and no duplicate walker.
2. Watch Toby and Rowe through a full loop and the end turn: no stuck frame and no hop at the turn point.
3. Close a talk with X and reopen the same NPC at once: the new prompt opens and the stale hold does not block it.
4. Talk to Bram for the first-time hint, rejoin, and confirm the hint does not replay; check a late-profile join too.
5. Confirm no red Output from People, TownFolk, NpcTalk or Guidance on fresh boot, leave and rejoin.
6. Earlier pass 45-54 Studio Play checklists remain owed.
