# NPC audit - pass 9 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 9 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## What pass 9 adds beyond passes 1-8

| Round | New ground vs passes 1-8 |
|---|---|
| 1 | People.build no longer mutates the caller's cfg table. |
| 2 | stand/sit/walkLoop reject nil or non-Model arguments before any model read. |
| 3 | walkLoop snapshots a caller waypoint list so later caller edits cannot move the path. |
| 4 | Heartbeat ignores a malformed or nil player HumanoidRootPart Position. |
| 5 | animateIdle uses a finite, parented root position for breathing and head look. |
| 6 | turnBody guards non-finite root/nearest/home CFrames and look vectors. |
| 7 | blinkEyes sanitizes non-finite clock/phase and skips destroyed eye frames. |
| 8 | People.build replaces `/` in talk lines so one line cannot split into two speakers. |
| 9 | TownFolk.floorAt rejects non-finite raycast hit Y. |
| 10 | TownFolk.clearAt treats non-finite transparency as not clear. |
| 11 | TownFolk.clearOfDoors skips destroyed doors and non-finite door positions/sizes. |
| 12 | TownFolk.farFromOccupied skips malformed or non-finite occupied spot entries. |
| 13 | NpcTalk re-start publishes the total HG_TalkPrompts count, not only new prompts. |
| 14 | NpcTalk removes orphan talk prompts from models that stop being people. |
| 15 | NpcTalk safeCount sanitizes HG_TalkCount and HG_TalkClosed stored values. |
| 16 | TalkBox.short returns empty when the long punctuation cut leaves no text. |
| 17 | TalkBox.stopWalk refreshes stale savedHumanoid/savedWalk after a respawn. |
| 18 | Guidance reused QuestPrompt also gets Priority 10 so Accept quest outranks Talk. |
| 19 | DeepWell.spawnGirls clears DeepWell.girls before rebuilding girls on respawn. |
| 20 | DeepWell.cheer requires a live parented girl model before setting CheerUntil. |

## Round 1 - People.build keeps the caller cfg

- **Fault / gap:** People.build rewrote the caller's cfg table (`cfg.id = idText`, `cfg.accent = nil`, `cfg.hair = nil` and the fallback writes), so a shared folk config lost its original id and face colours after one build. Fix: keep trimmed id, accent and hair in locals; use idText for model name, PersonId and PersonName and resolved accent/hair in faceOn.
- **Test:** `scripts/test/test_npc_pass9_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a2b69a1c`.

## Round 2 - People.stand, sit and walkLoop refuse a non-Model

- **Fault / gap:** People.stand, People.sit and People.walkLoop read model:FindFirstChild or model:IsA before checking the argument, so a nil or non-Model argument errored. Fix: each function returns nil for a missing or non-Model argument; walkLoop checks before any model read.
- **Test:** `scripts/test/test_npc_pass9_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `d45f9681`.

## Round 3 - walkLoop snapshots its waypoint list

- **Fault / gap:** People.walkLoop stored the caller's waypoint table by reference, so a later caller edit changed the walker's path or left entry.index past the list. Fix: copy each waypoint into a fresh path table of Vector3 values and use that table for the entry and MoveTo.
- **Test:** `scripts/test/test_npc_pass9_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `d45f9681`.

## Round 4 - heartbeat ignores a malformed player root

- **Fault / gap:** The People heartbeat read hrp.Position from any HumanoidRootPart and did arithmetic on it, so a malformed or nil Position crashed the whole NPC loop. Fix: read pos = hrp and hrp.Position, require finite X/Y/Z and a finite distance before using it as the nearest player.
- **Test:** `scripts/test/test_npc_pass9_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `d45f9681`.

## Round 5 - animateIdle skips a destroyed or missing root

- **Fault / gap:** animateIdle read entry.root.Position directly for attentive breathing and head look, so a stander whose HumanoidRootPart was gone errored every heartbeat. Fix: compute rootPos only from a parented root with finite Position and use it for attentive and head look.
- **Test:** `scripts/test/test_npc_pass9_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `d45f9681`.

## Round 6 - People turnBody rejects non-finite targets and home look

- **Fault / gap:** People.turnBody read root.Position, nearest and entry.home.LookVector directly, so a bad home CFrame or non-finite target wrote a NaN root CFrame. Fix: require a finite root Position, finite nearest dx/dz and a finite horizontal home LookVector before building the target.
- **Test:** `scripts/test/test_npc_pass9_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `94b0642b`.

## Round 7 - People blinkEyes skips destroyed eye frames and bad timing

- **Fault / gap:** People.blinkEyes wrote Size on every stored eye frame even after the face was destroyed, and used non-finite entry clock or phase in the cycle. Fix: sanitize clock and phase with finite() and write only eye frames that still have a Parent.
- **Test:** `scripts/test/test_npc_pass9_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `94b0642b`.

## Round 8 - People.build sanitizes slashes in talk lines

- **Fault / gap:** People.build stored a line containing a slash verbatim and NpcTalk uses ' / ' as its line delimiter, so one line with a slash split into two speaker lines. Fix: replace '/' with '-' in each trimmed talk line before dedupe and PersonLine join.
- **Test:** `scripts/test/test_npc_pass9_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `94b0642b`.

## Round 9 - TownFolk.floorAt rejects a non-finite hit height

- **Fault / gap:** TownFolk.floorAt returned hit.Position.Y with no finite check, so a non-finite raycast hit height reached findSpot and placed a person at a bad coordinate. Fix: require hit and hit.Position and a finite numeric Y before returning the floor height.
- **Test:** `scripts/test/test_npc_pass9_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `94b0642b`.

## Round 10 - TownFolk.clearAt treats non-finite transparency as blocking

- **Fault / gap:** TownFolk.clearAt checked part.Transparency < 1 directly, so a non-finite or non-number transparency read as clear and a person could be placed inside that part. Fix: read part.Transparency into tr and block unless tr is a finite number at least 1 and CanCollide is false.
- **Test:** `scripts/test/test_npc_pass9_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `fff80065`.

## Round 11 - TownFolk.clearOfDoors skips destroyed and non-finite doors

- **Fault / gap:** TownFolk.clearOfDoors read d.Position and d.Size on every cached door, so a destroyed door or non-finite position errored or produced a NaN clearance test. Fix: skip doors without Parent, Position or Size and require finite numeric dx, dz and span before the clearance check.
- **Test:** `scripts/test/test_npc_pass9_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `fff80065`.

## Round 12 - TownFolk.farFromOccupied skips malformed occupied entries

- **Fault / gap:** TownFolk.farFromOccupied did arithmetic with spot.x and spot.z on every occupied entry, so a malformed table or non-finite coordinate errored or rejected every candidate spot. Fix: require a table with finite numeric x and z before the spacing check; other entries are skipped.
- **Test:** `scripts/test/test_npc_pass9_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `fff80065`.

## Round 13 - NpcTalk re-start keeps the total talk prompt count

- **Fault / gap:** NpcTalk.start set workspace HG_TalkPrompts to the newly created prompt count, so a re-start on existing prompts reported 0 prompts while the people still had prompts. Fix: count totalPrompts for every dressed person and publish that total while the print still reports newly made prompts.
- **Test:** `scripts/test/test_npc_pass9_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `fff80065`.

## Round 14 - NpcTalk.start removes orphan talk prompts

- **Fault / gap:** NpcTalk.start only dressed current people, so a model that stopped being a person kept its HG_TalkPrompt and HG_TalkDressed flag as an orphan prompt. Fix: after dressing people, collect HG_TalkPrompt prompts on non-person Models, clear their HG_TalkDressed flag and destroy the orphan prompts before publishing the count.
- **Test:** `scripts/test/test_npc_pass9_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a8cb6510`.

## Round 15 - NpcTalk sanitizes corrupted talk counters

- **Fault / gap:** NpcTalk read HG_TalkCount and HG_TalkClosed with or 0 and added 1, so a string, NaN, infinite or negative stored value errored or corrupted the counter. Fix: safeCount returns a finite non-negative floored number or 0, and both counters use it before adding one.
- **Test:** `scripts/test/test_npc_pass9_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a8cb6510`.

## Round 16 - TalkBox.short drops a long punctuation-only cut

- **Fault / gap:** TalkBox.short cut a long line to 45 chars, stripped trailing punctuation and appended a stop even when the cut became empty, so a line whose cut was only commas became a lone full stop. Fix: when the cleaned cut is empty, return an empty line so TalkBox.say drops it.
- **Test:** `scripts/test/test_npc_pass9_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a8cb6510`.

## Round 17 - TalkBox.stopWalk refreshes a stale saved humanoid

- **Fault / gap:** TalkBox.stopWalk only saved a humanoid when savedHumanoid was nil, so after a respawn a new body was frozen to WalkSpeed 0 while savedHumanoid still pointed at the old body and giveWalkBack refused to restore it. Fix: refresh savedHumanoid and savedWalk when the current humanoid differs from savedHumanoid.
- **Test:** `scripts/test/test_npc_pass9_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a8cb6510`.

## Round 18 - Guidance reused QuestPrompt keeps Priority 10

- **Fault / gap:** Guidance.attach set Priority 10 only on a newly created QuestPrompt, so a reused existing QuestPrompt kept the default priority and could lose the E key to NpcTalk's Talk prompt. Fix: set prompt.Priority = 10 in the reuse branch too, keeping the new-prompt branch unchanged.
- **Test:** `scripts/test/test_npc_pass9_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `2b79117e`.

## Round 19 - DeepWell.spawnGirls clears stale girl references

- **Fault / gap:** DeepWell.spawnGirls replaced the DeepWellGirls folder but did not clear DeepWell.girls first, so a girl that failed to build on respawn left a destroyed model in the lookup table. Fix: reset DeepWell.girls = {} before destroying the old folder and rebuilding the girls.
- **Test:** `scripts/test/test_npc_pass9_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `2b79117e`.

## Round 20 - DeepWell.cheer ignores a stale or destroyed girl model

- **Fault / gap:** DeepWell.cheer set CheerUntil on any truthy DeepWell.girls entry, so a destroyed or stale girl model was written after a rebuild. Fix: require model and model.Parent before setting CheerUntil.
- **Test:** `scripts/test/test_npc_pass9_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `2b79117e`.

## Final check

- **Claimed number:** pass 9 was free on newest main at claim time (passes 1-8 were closed) and stayed pass 9 through the final push.
- **Rounds:** 20 fresh rounds; each new test failed on the pre-fix source and passed after the fix (`test_npc_pass9_round01.py` .. `round20.py`). Focused pass 9: `Ran 20 tests - OK` (exit 0).
- **Regression pins:** 8 older NPC source pins (pass 2 round 03, pass 4 rounds 13-14, pass 5 rounds 02/19, pass 6 rounds 03/18/20) were updated to the new People local names and the pass 9 walkLoop snapshot kept the old `waypoints` name so `test_map_pass19_round19` still passes. Those focused tests pass.
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2101 rows` at pass 9 close; merging newest main raised the shared total to 2132 rows with other lanes' rows.
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches and both copies set `prompt.Priority = 10`.
- **Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5105 tests in 94.196s`, 4 failures: 2 count-mirror failures (README/progress still say 5020; `maintain.py --write` was NOT run because the full suite is not green), `test_pickaxe_pass8_round11` (`not (liveHealth > 0)` pin) and `test_r6_audit_round12` (FootIK weight pin) are outside the NPC lane and left to their owners.
- **After merging newest main:** the post-rebase `python3 scripts/maintain.py --check` at close ran 5105 tests with 102 failures and 1 error, all in other lanes' map/HUD tests (newest main included movement pass 29 close, pickaxe pass 30 close and map audit round 16); none of the failures is in NPC pass 9 or in People, TownFolk, NpcTalk, TalkBox, DeepWell or Guidance. The 4-failure result above is the pass 9 branch before those other-lane commits merged.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `a2b69a1c`; rounds 2-5 fix `d45f9681`; rounds 6-9 fix `94b0642b`; rounds 10-13 fix `fff80065`; rounds 14-17 fix `a8cb6510`; rounds 18-20 fix `2b79117e`; proof/doc/ledger and final close-out commits follow with FROM: BUCK headings.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk/prompt behaviour covered here; no Studio Play frame was taken in this pass.


