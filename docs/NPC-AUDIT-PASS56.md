# NPC audit pass 56 - TEST ONLY

Base fresh origin: `4f18c516f`. Fix/tests: `f87dda42a`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **NpcTalk - two players talk to the same NPC.** `NpcTalk.luau` now keeps one hold per player per model in `talkHolds`. `acquireHold` adds only the current player, and `publishHolds` sets the latest expiry and chosen speaker for People. `releaseHold` drops only that player; it clears the shared line and return face only when no other holder remains. X close, second press, leave, respawn and speaker switch all use the per-player release path. Each player still gets their own `FireClient` prompt, and closing one no longer closes or freezes the other.
2. **People - walker mid-walk when player leaves and zone unloads.** Added `walkerAlive`, which checks the model is still in the workspace, and `bindModelCleanup`, which hooks `Destroying` and `AncestryChanged` to `untrack` each walker and stander. Heartbeat cleanup uses `walkerAlive`. `resumeWalkersAfterLeave` removes unloaded entries first and never calls `MoveTo` on a dead walker. A live walker resumes once at its stored waypoint index, so there is no orphan entry and no resume in the wrong spot on return.
3. **TalkBox / Guidance - first-time hint while riding.** In `TalkBox.luau`, `ridingNow` reads `HG_Riding`, `HG_Ride` on player or character, and `Humanoid.Sit`. `stopWalk`, `giveWalkBack` and the watch loop leave the ride speed alone while riding, so a first-time hint talk does not block or overwrite the ride. **Guidance server was already correct:** `Guidance.talkDone` guards `s.talked[key] ~= true`, sets it once, and writes no Humanoid, WalkSpeed, Seat or ride data. Check ran: `check_guidance` + focused 20 OK, all NPC 1132 OK (skipped 172). No Guidance source edit was needed.
4. **People / TownFolk - player standing on the spot an NPC walks to.** Added `playerAtPoint` to `People.luau`. A walker pauses outside the player, counts `playerWait` when its next waypoint is occupied, and after 1.2 seconds advances to the next waypoint with clean pause and stuck counters. If a player is already on the arrival spot, the walker skips the rest and moves on. It does not step into the player, does not rest inside them, and does not stall forever. TownFolk walkers inherit this through `People.walkLoop`; TownFolk copies stay byte-identical.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | NpcTalk per-player hold table | Add talkHolds keyed by model and player; acquireHold adds this player's own hold. | `captures/npc-audit-pass56/round-01/` TEST ONLY |
| 02 | NpcTalk aggregate hold expiry | publishHolds picks max expiry and sets HG_TalkHold and HG_TalkUserId. | `captures/npc-audit-pass56/round-02/` TEST ONLY |
| 03 | NpcTalk release keeps other holder | releaseHold clears line and return face only when no holder remains. | `captures/npc-audit-pass56/round-03/` TEST ONLY |
| 04 | NpcTalk click and prompt keep other prompt open | Use acquireHold on both open routes and closedBusy releaseHold on X close. | `captures/npc-audit-pass56/round-04/` TEST ONLY |
| 05 | NpcTalk leave drops only own holds | releaseStaleTalks checks hadHold and clears only this player; pair stays identical. | `captures/npc-audit-pass56/round-05/` TEST ONLY |
| 06 | People walkerAlive and model cleanup binding | walkerAlive checks workspace descent; bindModelCleanup hooks Destroying and AncestryChanged. | `captures/npc-audit-pass56/round-06/` TEST ONLY |
| 07 | People heartbeat drops unloaded walkers | Heartbeat removes every entry where walkerAlive is false. | `captures/npc-audit-pass56/round-07/` TEST ONLY |
| 08 | People resume removes dead walker first | resumeWalkersAfterLeave walks backwards, removes dead entries and never resumes them. | `captures/npc-audit-pass56/round-08/` TEST ONLY |
| 09 | People resume keeps one valid waypoint | Alive walkers resume their stored waypoint index with one MoveTo. | `captures/npc-audit-pass56/round-09/` TEST ONLY |
| 10 | People destroy and ancestry hooks untrack | Hook model.Destroying and AncestryChanged to untrack both walkers and standers. | `captures/npc-audit-pass56/round-10/` TEST ONLY |
| 11 | TalkBox ride signals | ridingNow reads HG_Riding, HG_Ride on player or character and Humanoid.Sit. | `captures/npc-audit-pass56/round-11/` TEST ONLY |
| 12 | TalkBox stopWalk keeps ride speed | stopWalk returns before saving or zeroing when ridingNow is true. | `captures/npc-audit-pass56/round-12/` TEST ONLY |
| 13 | TalkBox giveWalkBack keeps ride speed | giveWalkBack skips saved speed restore while riding and clears saved state. | `captures/npc-audit-pass56/round-13/` TEST ONLY |
| 14 | TalkBox watch loop keeps ride speed | Watch loop skips save and zero while ridingNow is true. | `captures/npc-audit-pass56/round-14/` TEST ONLY |
| 15 | TalkBox pair and Guidance once-only check | Keep TalkBox copies identical; check Guidance.s.talked[key] ~= true and no movement writes in talkDone. | `captures/npc-audit-pass56/round-15/` TEST ONLY |
| 16 | People playerAtPoint helper | Add playerAtPoint using each player HumanoidRootPart and flat Y-checked radius. | `captures/npc-audit-pass56/round-16/` TEST ONLY |
| 17 | People occupied target timeout skip | Count playerWait while target busy; after 1.2 s advance waypoint and MoveTo next. | `captures/npc-audit-pass56/round-17/` TEST ONLY |
| 18 | People arrival on player spot skips rest | If playerAtPoint(target, 2.5) at arrival, move on at once without rest. | `captures/npc-audit-pass56/round-18/` TEST ONLY |
| 19 | People occupied skip clears pause and stuck state | Clear pause, paused, rest, stuckFor, nudges and stuckCycles, then move to next. | `captures/npc-audit-pass56/round-19/` TEST ONLY |
| 20 | TownFolk walkers inherit occupied guard | Keep TownFolk copies identical and confirm People.walkLoop carries playerAtPoint skip. | `captures/npc-audit-pass56/round-20/` TEST ONLY |

## Checks

- Fail-first against pre-fix HEAD `4f18c516f`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 56 on edited tree: `Ran 20 tests OK`.
- All NPC suite: `Ran 1132 tests OK (skipped=172)`.
- BETA/map byte-identical: `NpcTalk.luau`, `People.luau`, `TalkBox.luau`, `TownFolk.luau`, `Guidance.luau`.
- 22 stale pins refreshed tests only for the new per-player hold, unload and ride-safe patterns.
- 20 `npc pass 56` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. Two players talk to the same NPC at once: each sees their own prompt; closing one keeps the other open and moving.
2. Leave the zone mid-walk and return: no orphan walker and no walk resumes in a wrong spot.
3. Open a first-time hint talk while riding the board, skates, bike or a seat: the ride keeps moving and closing keeps ride speed; the hint is still seen only once after rejoin.
4. Stand on the spot a walker is walking to: it stops outside you, moves on within about 1.2 seconds, never enters or rests inside you, and never stalls there.
5. Confirm no red Output from NpcTalk, People, TalkBox or Guidance on boot, leave/return, double talk and ride.
6. Earlier pass 45-55 Studio Play checklists remain owed.
