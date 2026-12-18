# NPC audit - pass 10 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 10 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## What pass 10 adds beyond passes 1-9

| Round | New ground vs passes 1-9 |
|---|---|
| 1 | People.build validates every colour channel. |
| 2 | People.place refuses a home value without a finite position. |
| 3 | People heartbeat skips an entry with no finite anchor. |
| 4 | People.animateWalk sanitizes clock and walkPhase. |
| 5 | People.nearWalker skips corrupt other-walker roots. |
| 6 | TownFolk.nearestDoorway skips dead and non-finite doors. |
| 7 | TownFolk.pathSamples drops malformed waypoints. |
| 8 | TownFolk.pathClear refuses malformed waypoints. |
| 9 | TownFolk filters handle a missing TownFolk folder. |
| 10 | NpcTalk handlers skip a destroyed previous speaker. |
| 11 | NpcTalk orphan cleanup covers non-Model parents. |
| 12 | TalkBox rebinds a replaced HG_Talk remote. |
| 13 | TalkBox.say caps scanned input lines. |
| 14 | Guidance.wordsLeft rejects a non-finite time. |
| 15 | Guidance.tick ignores negative pulls. |
| 16 | Guidance.tick guards the root before the dark-tier check. |
| 17 | Guidance.blankState sanitizes start Shards. |
| 18 | DeepWell.copyCollection rejects corrupt counts. |
| 19 | DeepWell.addDust guards the Miner bonus count. |
| 20 | TownFolk.start validates look coordinates. |

## Rounds

## Round 1 - People.build validates every colour channel

- **Fault / gap:** People.build validColour checked only the red channel, so a colour with a finite red and a NaN green or blue passed and reached HumanoidDescription. Fix: read R, G and B and require all three to be finite before using the colour.
- **Test:** `scripts/test/test_npc_pass10_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `70cdadbd`.

## Round 2 - People.place refuses a home value without a finite position

- **Fault / gap:** People.place read floorCF.Position directly, so a number or boolean home errored. Fix: read the home position inside pcall and return when it is missing or unreadable.
- **Test:** `scripts/test/test_npc_pass10_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `d4cd4d4f`.

## Round 3 - People heartbeat skips an entry with no finite anchor

- **Fault / gap:** The heartbeat anchor was nil when HumanoidRootPart was not a BasePart or had no finite Position, so player distance arithmetic errored. Fix: accept only a live BasePart root with finite Position or a finite model pivot, and skip the entry when neither exists.
- **Test:** `scripts/test/test_npc_pass10_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `d4cd4d4f`.

## Round 4 - People.animateWalk sanitizes clock and walkPhase

- **Fault / gap:** A non-finite entry clock or walkPhase stayed NaN forever in animateWalk. Fix: reset non-finite clock and walkPhase to 0 before advancing the clock and computing the gait.
- **Test:** `scripts/test/test_npc_pass10_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `d4cd4d4f`.

## Round 5 - People.nearWalker skips corrupt other-walker roots

- **Fault / gap:** nearWalker did subtraction on other.root.Position without checking that the other walker root is a live BasePart with finite position. Fix: require a BasePart root and finite X/Y/Z before comparing the two walkers.
- **Test:** `scripts/test/test_npc_pass10_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `d4cd4d4f`.

## Round 6 - TownFolk.nearestDoorway skips dead and non-finite doors

- **Fault / gap:** nearestDoorway subtracted d.Position for every cached door, so a destroyed or non-finite door produced bad distances. Fix: require a parented door with finite position and valid query position before measuring.
- **Test:** `scripts/test/test_npc_pass10_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `1ed745e1`.

## Round 7 - TownFolk.pathSamples drops malformed waypoints

- **Fault / gap:** pathSamples read b.X and a.X on every point, so a malformed or non-finite waypoint wrote NaN samples. Fix: add pathPointOk and return the empty sample list when either endpoint is malformed or non-finite.
- **Test:** `scripts/test/test_npc_pass10_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `1ed745e1`.

## Round 8 - TownFolk.pathClear refuses malformed waypoints

- **Fault / gap:** pathClear did the same unchecked point arithmetic before floorAt, so a malformed waypoint errored or read a NaN floor. Fix: use pathPointOk on both endpoints and return false for a bad path.
- **Test:** `scripts/test/test_npc_pass10_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `1ed745e1`.

## Round 9 - TownFolk filters handle a missing TownFolk folder

- **Fault / gap:** floorAt and clearAt built FilterDescendantsInstances as a table holding a nil folder when the TownFolk folder did not exist. Fix: read the folder once and use an empty filter list when it is absent.
- **Test:** `scripts/test/test_npc_pass10_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `1ed745e1`.

## Round 10 - NpcTalk handlers skip a destroyed previous speaker

- **Fault / gap:** PlayerRemoving, the closed handler and speaker switching touched a previous speaker model without checking Parent, so a destroyed speaker could error. Fix: require previous.who.Parent before finding HG_LastLine or setting HG_TalkHold.
- **Test:** `scripts/test/test_npc_pass10_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a8190d2e`.

## Round 11 - NpcTalk orphan cleanup covers non-Model parents

- **Fault / gap:** Orphan prompt cleanup only checked Model parents, so an HG_TalkPrompt under a Folder or other non-person parent survived and kept HG_TalkDressed. Fix: clean any prompt whose parent is not a person, not only Model parents.
- **Test:** `scripts/test/test_npc_pass10_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a8190d2e`.

## Round 12 - TalkBox rebinds a replaced HG_Talk remote

- **Fault / gap:** TalkBox connected once to the first HG_Talk remote, so a replaced remote never delivered lines. Fix: track boundRemote, add bindRemote and check for a live HG_Talk remote in watch.
- **Test:** `scripts/test/test_npc_pass10_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `84511e20`.

## Round 13 - TalkBox.say caps scanned input lines

- **Fault / gap:** TalkBox.say looped over every entry in a supplied lines table even after enough bad entries. Fix: add MAX_SCAN 60 and scan at most min(#lines, MAX_SCAN) entries.
- **Test:** `scripts/test/test_npc_pass10_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `84511e20`.

## Round 14 - Guidance.wordsLeft rejects a non-finite time

- **Fault / gap:** Guidance.wordsLeft passed seconds straight to math.floor, so NaN or infinity produced a corrupt timer phrase. Fix: keep under a minute for any non-number or non-finite seconds and floor only finite numbers.
- **Test:** `scripts/test/test_npc_pass10_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `84511e20`.

## Round 15 - Guidance.tick ignores negative pulls

- **Fault / gap:** Guidance.tick copied any finite pulls attribute, including a negative value, into s.pulls. Fix: accept pulls only when non-negative and floor the value before storing it.
- **Test:** `scripts/test/test_npc_pass10_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `84511e20`.

## Round 16 - Guidance.tick guards the root before the dark-tier check

- **Fault / gap:** Guidance.tick read root.Position.Y without checking that root was a BasePart with finite Y. Fix: read rootY only from a BasePart with finite Position and use it for the dark-tier test.
- **Test:** `scripts/test/test_npc_pass10_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `84511e20`.

## Round 17 - Guidance.blankState sanitizes start Shards

- **Fault / gap:** blankState copied player DUST attribute or 0 without a type or finite check, so a string or NaN starting value could break tick comparisons. Fix: sanitize the start Shards value to a finite number before building the state.
- **Test:** `scripts/test/test_npc_pass10_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `92b7ad88`.

## Round 18 - DeepWell.copyCollection rejects corrupt counts

- **Fault / gap:** DeepWell.copyCollection copied any numeric collection count, including NaN, infinity and negatives. Fix: require finite non-negative counts and store the floored count.
- **Test:** `scripts/test/test_npc_pass10_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `92b7ad88`.

## Round 19 - DeepWell.addDust guards the Miner bonus count

- **Fault / gap:** DeepWell.addDust compared p.collection['miner'] > 0 without checking it was a finite number, so corrupt state errored. Fix: read the Miner count into a local and add the bonus only for a finite positive number.
- **Test:** `scripts/test/test_npc_pass10_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `92b7ad88`.

## Round 20 - TownFolk.start validates look coordinates

- **Fault / gap:** TownFolk.start passed cfg.look.X and cfg.look.Z straight to CFrame.lookAt without checking them, so a bad look row could face a NaN target. Fix: require finite look X and Z and fall back to x - 1, z.
- **Test:** `scripts/test/test_npc_pass10_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `92b7ad88`.


## Final check

- **Claimed number:** pass 10 was free on newest main at claim time (passes 1-9 were closed) and stayed pass 10 through the final push.
- **Rounds:** 20 fresh rounds; each new test failed on the pre-fix source and passed after the fix (`test_npc_pass10_round01.py` .. `round20.py`). Focused pass 10: 20 tests OK.
- **Regression pins:** three older NPC source pins (pass 6 round 15, pass 8 round 09, pass 9 round 14) were updated to the new TalkBox scan and NpcTalk conditions. All NPC pass 1-10 tests pass (207 tests, 129 skipped because no Luau binary).
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2212 rows` (includes 20 `npc pass 10` rows).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches with the same fixes in both copies.
- **Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5212 tests`, `FAILED (failures=96, errors=1, skipped=1836)`; 2 are count-mirror failures (README/progress mirror not updated because the suite is not green), and the rest are outside the NPC lane (card lane ~90, map pass 3 round 5, movement pass 11, pickaxe pass 8 round 11, world pass 1 and pass 8). 0 NPC failures. `python3 scripts/maintain.py --check` ran at close and reported the same full-suite failure, so `maintain.py --write` was NOT run.
- **After merging newest main:** the post-rebase maintain check at close ran 5212 tests with 96 failures and 1 error, all in other lanes (card, map, movement, pickaxe, world) plus 2 count-mirror failures; none is in NPC pass 10 or in People, TownFolk, NpcTalk, TalkBox, Guidance or DeepWell.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `70cdadbd`; rounds 2-5 fix `d4cd4d4f`; rounds 6-9 fix `1ed745e1`; rounds 10-11 fix `a8190d2e`; rounds 12-16 fix `84511e20`; rounds 17-20 fix `92b7ad88`; proof/doc/ledger and final close-out commits follow with FROM: BUCK headings.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass.
