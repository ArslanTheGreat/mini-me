# NPC audit - pass 11 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 11 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## What pass 11 adds beyond passes 1-10

| Round | New ground vs passes 1-10 |
|---|---|
| 1 | People.animateIdle sanitizes a non-finite entry clock before adding dt. |
| 2 | People.stand validates the home CFrame before storing it on the entry. |
| 3 | People.build sets PrimaryPart only when the root is a BasePart. |
| 4 | People heartbeat pause and rest MoveTo use the validated anchor. |
| 5 | People.walkLoop rejects a non-finite waypoint segment magnitude. |
| 6 | TownFolk.pathPointOk validates Y as well as X and Z. |
| 7 | TownFolk.farFromOccupied accepts a non-table occupied list. |
| 8 | TownFolk pathSamples and pathClear cap and reject huge or non-finite sample counts. |
| 9 | TownFolk.nearestDoorway guards a malformed query position. |
| 10 | NpcTalk.linesFor guards a malformed model argument. |
| 11 | NpcTalk.start prunes destroyed prompts from wiredPrompts. |
| 12 | TalkBox.short clears punctuation-only short text instead of a lone dot. |
| 13 | TalkBox.short trims trailing spaces left by stripped punctuation. |
| 14 | TalkBox.bindRemote disconnects the old remote OnClientEvent listener. |
| 15 | Guidance.seamSpot validates the player root position before measuring. |
| 16 | Guidance.starterSpot validates the starter rock pivot and position. |
| 17 | Guidance.coreSpot and benchSpot validate their target positions. |
| 18 | Guidance.blankState clamps a negative starting Shards value to 0. |
| 19 | DeepWell.walletShards sanitizes a corrupt Wallet balance. |
| 20 | DeepWell.addDust validates the balance returned by Wallet.add. |

## Rounds

## Round 1 - People.animateIdle sanitizes a non-finite clock

- **Fault / gap:** People.animateIdle added any entry clock value to dt, so a NaN or infinite entry.clock stayed NaN forever and wrote NaN joint C0 angles on every heartbeat. Fix: reset a non-finite entry.clock to 0 before adding dt in animateIdle.
- **Test:** `scripts/test/test_npc_pass11_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `da8f3dac`.

## Round 2 - People.stand validates the home CFrame

- **Fault / gap:** People.stand stored any home value on the entry, so a number or table without LookVector passed to turnBody and errored when it read entry.home.LookVector. Fix: read home.LookVector inside pcall and store safeHome only when X and Z are finite and non-zero; otherwise store nil.
- **Test:** `scripts/test/test_npc_pass11_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `dcb0f1f5`.

## Round 3 - People.build sets PrimaryPart only for a BasePart root

- **Fault / gap:** People.build assigned model.PrimaryPart to any child named HumanoidRootPart even when that child was not a BasePart, which can error on a malformed model. Fix: require root:IsA("BasePart") before assigning model.PrimaryPart = root.
- **Test:** `scripts/test/test_npc_pass11_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `dcb0f1f5`.

## Round 4 - People heartbeat pauses walkers at the validated anchor

- **Fault / gap:** The People Heartbeat pause and rest branches called humanoid:MoveTo(root.Position) with the raw root position even after the loop had already validated a finite anchor elsewhere. Fix: use the validated finite anchor for both pause and rest MoveTo calls.
- **Test:** `scripts/test/test_npc_pass11_round04.py` failed first on old source, then passed; focused checks green. Old pass 2 round 05 pin updated from `MoveTo(root.Position)` to `MoveTo(anchor)`.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `dcb0f1f5`.

## Round 5 - People.walkLoop rejects non-finite waypoint segment lengths

- **Fault / gap:** People.walkLoop compared (second - first).Magnitude and (b - a).Magnitude with MIN_SEGMENT without checking finite, so overflowing finite coordinates produced an infinite segment distance that passed the guard. Fix: store each segment magnitude and reject it when not finite before the MIN_SEGMENT comparison.
- **Test:** `scripts/test/test_npc_pass11_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `dcb0f1f5`.

## Round 6 - TownFolk.pathPointOk validates Y as well as X and Z

- **Fault / gap:** TownFolk.pathPointOk only read and checked point.X and point.Z, so a waypoint with a NaN Y passed the guard and pathSamples copied the NaN Y into samples. Fix: read point.X, point.Y and point.Z and require all three finite.
- **Test:** `scripts/test/test_npc_pass11_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a73c776`.

## Round 7 - TownFolk.farFromOccupied accepts a non-table occupied list

- **Fault / gap:** TownFolk.farFromOccupied called ipairs(occupied or {}) without checking the container type, so a non-table occupied argument errored instead of allowing the spot check. Fix: return true at the top when type(occupied) is not table before iterating entries.
- **Test:** `scripts/test/test_npc_pass11_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a73c776`.

## Round 8 - TownFolk path sampling rejects huge and non-finite lengths

- **Fault / gap:** TownFolk.pathSamples and pathClear computed math.ceil(length / step) with no finite check or cap, so huge finite waypoint coordinates could trigger an enormous sample loop and raycast flood. Fix: add MAX_PATH_SAMPLES 512, reject non-finite length and NaN, infinite or oversized sample counts, and clamp to at least one sample.
- **Test:** `scripts/test/test_npc_pass11_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a73c776`.

## Round 9 - TownFolk.nearestDoorway guards a malformed query position

- **Fault / gap:** TownFolk.nearestDoorway read pos.X and pos.Z directly, so a number or other non-table query position errored before the finite guard could run. Fix: read pos.X and pos.Z inside pcall and only use them when the read succeeded.
- **Test:** `scripts/test/test_npc_pass11_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a73c776`.

## Round 10 - NpcTalk.linesFor guards a malformed model argument

- **Fault / gap:** NpcTalk.linesFor passed any non-nil model straight to customLinesFor, so a malformed model value errored on GetAttribute instead of falling back to role lines. Fix: call customLinesFor inside pcall and use its result only when the call succeeded and returned lines.
- **Test:** `scripts/test/test_npc_pass11_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `850c5bf3`.

## Round 11 - NpcTalk.start prunes destroyed prompts from wiredPrompts

- **Fault / gap:** NpcTalk kept every prompt key in wiredPrompts forever, so orphan prompts destroyed in start stayed in the table as dead memory. Fix: iterate wiredPrompts after orphan cleanup and clear entries whose Parent is nil.
- **Test:** `scripts/test/test_npc_pass11_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `850c5bf3`.

## Round 12 - TalkBox.short clears punctuation-only short text

- **Fault / gap:** TalkBox.short turned a short input made only of comma, semicolon or colon into a lone full stop because it stripped the punctuation to empty and then appended a period. Fix: append the period only when the stripped text is not empty.
- **Test:** `scripts/test/test_npc_pass11_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `850c5bf3`.

## Round 13 - TalkBox.short trims trailing spaces left by stripped punctuation

- **Fault / gap:** TalkBox.short stripped a trailing comma or colon but kept the space before it, so appending a period produced a space before the dot. Fix: trim trailing whitespace after stripping the trailing punctuation before adding the final period.
- **Test:** `scripts/test/test_npc_pass11_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `850c5bf3`.

## Round 14 - TalkBox.bindRemote disconnects the old remote listener

- **Fault / gap:** TalkBox.bindRemote replaced boundRemote and connected the new HG_Talk remote without disconnecting the old OnClientEvent connection, so lines from the old remote could still open the box. Fix: store the connection in boundConnection, disconnect a previous connection inside pcall, and save the new connection.
- **Test:** `scripts/test/test_npc_pass11_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `850c5bf3`.

## Round 15 - Guidance.seamSpot validates the player root position

- **Fault / gap:** Guidance.seamSpot read root.Position from any BasePart root without checking finite coordinates, so a corrupt root position produced NaN seam distances. Fix: start from SPAWN, read root.Position only when root is a BasePart and all three coordinates are finite, and use that position as from.
- **Test:** `scripts/test/test_npc_pass11_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a776a4d`.

## Round 16 - Guidance.starterSpot validates the starter rock position

- **Fault / gap:** Guidance.starterSpot returned rock:GetPivot().Position or rock.Position without checking finite coordinates, so a bad starter rock sent the quest target to NaN. Fix: read the model pivot inside pcall and accept the model or BasePart position only when all three coordinates are finite.
- **Test:** `scripts/test/test_npc_pass11_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a776a4d`.

## Round 17 - Guidance.coreSpot and benchSpot validate target positions

- **Fault / gap:** Guidance.coreSpot and benchSpot returned core.Position or bench.Position with no finite check, so a non-finite world part sent the quest target to NaN. Fix: read each position into a local and return it only when X, Y and Z are finite, otherwise keep the fallback spot.
- **Test:** `scripts/test/test_npc_pass11_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a776a4d`.

## Round 18 - Guidance.blankState clamps negative starting Shards

- **Fault / gap:** Guidance.blankState accepted a finite negative starting Shards value, so the next real Shards balance made earned count more than the player actually gained. Fix: clamp startDust below zero to 0 before building the state.
- **Test:** `scripts/test/test_npc_pass11_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a776a4d`.

## Round 19 - DeepWell.walletShards sanitizes a corrupt Wallet balance

- **Fault / gap:** DeepWell.walletShards returned whatever Wallet.balance returned when the pcall succeeded, so a non-number, NaN, infinite or negative balance flowed into push, state and paid pulls. Fix: return balance only when it is a finite non-negative number, otherwise return 0.
- **Test:** `scripts/test/test_npc_pass11_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a776a4d`.

## Round 20 - DeepWell.addDust validates the balance returned by Wallet.add

- **Fault / gap:** DeepWell.addDust assigned p.dust = balance whenever the Wallet.add pcall succeeded, so a non-number or non-finite return value corrupted the profile dust and saved state. Fix: require balance to be a finite number before assigning p.dust, otherwise return the previous p.dust.
- **Test:** `scripts/test/test_npc_pass11_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `8a776a4d`.

## Final check

- **Claimed number:** pass 11 was the next free number on newest main at claim time (passes 1-10 were closed) and stayed pass 11 through the final push.
- **Rounds:** 20 fresh rounds; each new test failed on the pre-fix source and passed after the fix (`test_npc_pass11_round01.py` .. `round20.py`). Focused pass 11: 20 tests OK.
- **Regression pins:** one older NPC pin updated: `test_npc_pass2_round05.py` now expects `MoveTo(anchor)` for the People pause/rest stops. All NPC pass 1-11 tests pass (247 tests, 129 skipped because no Luau binary).
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2306 rows` (includes 20 `npc pass 11` rows).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches with the same fixes in both copies. All edited files keep LF line endings.
- **Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5343 tests in 95.908s`, `FAILED (failures=96, errors=1, skipped=1836)`; 2 are count-mirror failures (README/progress mirror stays 5324 because the suite is not green), and the rest are outside the NPC lane (card lane, map pass3 round5, pickaxe pass8 round11, world pass1/pass8; 0 NPC failures). `python3 scripts/maintain.py --write` was NOT run.
- **Maintain check:** `python3 scripts/maintain.py --check` exited 1: test suite failed, `Ran 5343 tests in 102.244s`, `FAILED (failures=96, errors=1, skipped=1836)`, with the optional Pillow missing notice. The count mirror stays 5324 because the full suite is not green.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `da8f3dac`; rounds 2-5 fix `dcb0f1f5`; rounds 6-9 fix `8a73c776`; rounds 10-14 fix `850c5bf3`; rounds 15-20 fix `8a776a4d`; heading commit `164c6a05`; proof/doc/ledger and final close-out commits follow with FROM: BUCK headings.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass.
