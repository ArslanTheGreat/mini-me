# NPC audit - pass 12 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 12 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

Pass 12 was the next free number on newest main at claim time (passes 1-11 were closed;
pass 11 close was already on main by the time round 1 was pushed).

## What pass 12 adds beyond passes 1-11

| Round | New ground vs passes 1-11 |
|---|---|
| 1 | People.stand keeps only a BasePart root on the tracked entry. |
| 2 | People.eyesOf collects only GuiObject eye frames. |
| 3 | People.animateIdle checks head-look local point before atan2. |
| 4 | People heartbeat normalizes a corrupt walker waypoint index. |
| 5 | TownFolk.start rejects a zero-length look target. |
| 6 | TownFolk.clearOfDoors rejects non-finite input coordinates. |
| 7 | TownFolk.clearOfDoors reads door Position and Size inside pcall. |
| 8 | NpcTalk.start disconnects the old server remote listener. |
| 9 | NpcTalk Triggered checks the stored press time before the second press. |
| 10 | NpcTalk.clipLine trims trailing spaces after stripped punctuation. |
| 11 | TalkBox.viewport reads ViewportSize X and Y inside pcall. |
| 12 | TalkBox.giveWalkBack ignores a non-finite saved walk speed. |
| 13 | TalkBox.bindRemote guards the event IsA check. |
| 14 | Guidance.attach rejects a non-Instance target before GetChildren. |
| 15 | Guidance.bodyOf rejects a non-Instance model before IsA. |
| 16 | Guidance.restore validates awardPartial indices as whole steps. |
| 17 | Guidance.boardPad validates board and post positions. |
| 18 | DeepWell.addDust no-profile branch validates the Wallet balance. |
| 19 | DeepWell.rollOnce sanitizes a corrupt owned collection count. |
| 20 | DeepWell.spawnGirls skips a girl with no spot offset. |

## Rounds

## Round 1 - People.stand stores root only when it is a BasePart

- **Fault / gap:** People.stand kept any child named HumanoidRootPart on the tracked entry root, so a Folder or other non-BasePart root errored when the heartbeat read root.Position. Fix: require root:IsA("BasePart") before anchoring and storing entry.root, else root = nil so the heartbeat falls back to the model pivot.
- **Test:** `scripts/test/test_npc_pass12_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `7ae63e55`.

## Round 2 - People.eyesOf keeps only GuiObject eye frames

- **Fault / gap:** eyesOf collected any descendant named EyeLeft or EyeRight, so blinkEyes wrote Size on a non-GuiObject eye entry and errored. Fix: require d:IsA("GuiObject") before adding an eye frame.
- **Test:** `scripts/test/test_npc_pass12_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a125e65b`.

## Round 3 - People.animateIdle checks head-look local point before atan2

- **Fault / gap:** animateIdle fed the VectorToObjectSpace result straight to atan2, so a missing or non-finite local point wrote a NaN head yaw. Fix: check localPoint and finite localPoint.X and localPoint.Z before the clamp and atan2.
- **Test:** `scripts/test/test_npc_pass12_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a125e65b`.

## Round 4 - People heartbeat normalizes a corrupt walker waypoint index

- **Fault / gap:** The People heartbeat indexed entry.waypoints with any entry.index value, so a nil, NaN, zero, fractional or out-of-range index froze the walker. Fix: normalize a bad entry.index to 1 before the pause, rest and waypoint logic runs.
- **Test:** `scripts/test/test_npc_pass12_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a125e65b`.

## Round 5 - TownFolk.start rejects a zero-length look target

- **Fault / gap:** TownFolk.start passed a look target equal to the spot straight to CFrame.lookAt, which faces a zero-direction vector. Fix: compute lookDX and lookDZ and fall back to x - 1, z when they are non-finite or within 0.000001.
- **Test:** `scripts/test/test_npc_pass12_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `a125e65b`.

## Round 6 - TownFolk.clearOfDoors rejects non-finite input coordinates

- **Fault / gap:** clearOfDoors skipped every doorway comparison for a NaN or infinite input and returned true, so a bad query counted as clear. Fix: return false at the top for non-number or non-finite x or z.
- **Test:** `scripts/test/test_npc_pass12_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aabd262c`.

## Round 7 - TownFolk.clearOfDoors reads door Position and Size inside pcall

- **Fault / gap:** clearOfDoors indexed d.Position and d.Size before checking them, so a malformed door position or size errored the clearance loop. Fix: read d.Position and d.Size and their fields inside pcall and skip a door that fails.
- **Test:** `scripts/test/test_npc_pass12_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aabd262c`.

## Round 8 - NpcTalk.start disconnects the old server remote listener

- **Fault / gap:** Replacing the HG_Talk remote left the old remote OnServerEvent connection live, so a stale remote could still take closed actions. Fix: track remoteConnection, disconnect the old listener inside pcall before wiring the new remote.
- **Test:** `scripts/test/test_npc_pass12_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aabd262c`.

## Round 9 - NpcTalk Triggered checks the stored press time before the second press

- **Fault / gap:** The Triggered handler compared now with previous.at without a type or finite check, so a corrupt stored press time could misread or error the second press. Fix: read previousAt and require a finite number before the recent second-press test.
- **Test:** `scripts/test/test_npc_pass12_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aabd262c`.

## Round 10 - NpcTalk.clipLine trims trailing spaces after stripped punctuation

- **Fault / gap:** clipLine stripped a trailing comma, semicolon or colon but kept the space before it, then appended a period after the space. Fix: trim trailing whitespace from the stripped tail before adding the period.
- **Test:** `scripts/test/test_npc_pass12_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aabd262c`.

## Round 11 - TalkBox.viewport reads ViewportSize X and Y inside pcall

- **Fault / gap:** TalkBox.viewport read size.X and size.Y from any ViewportSize value, so a malformed camera size errored the box layout. Fix: read size.X and size.Y inside pcall and fall back to 1280 x 720 when unreadable.
- **Test:** `scripts/test/test_npc_pass12_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `b3ef3647`.

## Round 12 - TalkBox.giveWalkBack ignores a non-finite saved walk speed

- **Fault / gap:** giveWalkBack restored savedWalk whenever it was truthy, so a NaN or infinite saved speed was written back to the humanoid. Fix: require savedWalk to be a finite number before writing WalkSpeed.
- **Test:** `scripts/test/test_npc_pass12_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `b3ef3647`.

## Round 13 - TalkBox.bindRemote guards the event IsA check

- **Fault / gap:** bindRemote called event:IsA directly, so a non-Instance event errored the bind instead of being ignored. Fix: call event:IsA inside pcall and connect the OnClientEvent listener only when ok and the event is a RemoteEvent.
- **Test:** `scripts/test/test_npc_pass12_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `b3ef3647`.

## Round 14 - Guidance.attach rejects a non-Instance target before GetChildren

- **Fault / gap:** Guidance.attach called inst:GetChildren on any truthy inst, so a number or table target errored the giver setup. Fix: return nil when inst is missing or typeof(inst) is not Instance.
- **Test:** `scripts/test/test_npc_pass12_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `b3ef3647`.

## Round 15 - Guidance.bodyOf rejects a non-Instance model before IsA

- **Fault / gap:** Guidance.bodyOf called model:IsA on any truthy model, so a malformed model errored prompt placement. Fix: return nil when model is missing or typeof(model) is not Instance.
- **Test:** `scripts/test/test_npc_pass12_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `b3ef3647`.

## Round 16 - Guidance.restore validates awardPartial indices as whole steps

- **Fault / gap:** Guidance.restore copied any tonumber key from saved awardPartial, including fractional, infinite or out-of-range indices. Fix: accept only a finite whole index from 1 to #STEPS + 1 before storing the partial reward.
- **Test:** `scripts/test/test_npc_pass12_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `4d731a37`.

## Round 17 - Guidance.boardPad validates board and post positions

- **Fault / gap:** Guidance.boardPad placed the tap pad from raw board and post Position and Size fields, so a non-finite board or post sent the pad to NaN. Fix: validate bpos X, Y and Z, and use post Position.Y and Size.Y only when both are finite; otherwise keep y 3.0.
- **Test:** `scripts/test/test_npc_pass12_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `4d731a37`.

## Round 18 - DeepWell.addDust no-profile branch validates the Wallet balance

- **Fault / gap:** The no-profile branch of DeepWell.addDust returned any numeric Wallet.add balance, including NaN, infinite or negative values. Fix: require the balance to be finite and non-negative before returning it, else return 0.
- **Test:** `scripts/test/test_npc_pass12_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `4d731a37`.

## Round 19 - DeepWell.rollOnce sanitizes a corrupt owned collection count

- **Fault / gap:** DeepWell.rollOnce used p.collection[girl.id] raw, so a string or NaN owned count errored the duplicate test or increment. Fix: read rawOwned and store a finite positive whole count or 0 before incrementing.
- **Test:** `scripts/test/test_npc_pass12_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `4d731a37`.

## Round 20 - DeepWell.spawnGirls skips a girl with no spot offset

- **Fault / gap:** DeepWell.spawnGirls added spots[girl.id] to the portal position without checking it, so a girl with no offset errored on nil arithmetic. Fix: read offset first and continue when it is missing before building the model.
- **Test:** `scripts/test/test_npc_pass12_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `4d731a37`.

## Final check

- **Claimed number:** pass 12 was the next free number on newest main at claim time (passes 1-11 were closed) and stayed pass 12 through the final push.
- **Rounds:** 20 fresh rounds; each new test failed on the pre-fix source and passed after the fix (`test_npc_pass12_round01.py` .. `round20.py`). Focused pass 12: 20 tests OK.
- **Regression pins:** six older pins updated to the new guarded source shape: `test_npc_pass4_round10`, `test_npc_pass5_round11`, `test_npc_pass9_round11` (clearOfDoors pcall fields), `test_r6_audit_round18` (TalkBox giveWalkBack finite guard), `test_world_pass3_round19` (TalkBox viewport pcall) and `test_world_pass6_round11` (Guidance boardPad bpos). All NPC pass 1-12 tests pass (247 tests, 129 skipped because no Luau binary).
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2386 rows` (includes 20 `npc pass 12` rows).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches with the same pass 12 fixes in both copies (the map branches were restored and re-patched after an early copy overwrote them). All edited files keep LF line endings.
- **Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5494 tests in 95.893s`, `FAILED (failures=4, skipped=1836)`; 2 are count-mirror failures (README/progress mirror not updated because the suite is not green), and 2 are outside the NPC lane (`test_world_pass1_round3` GearPanel stale pin and `test_world_pass7_round16` UltimateCinema stale pin). 0 NPC failures. `python3 scripts/maintain.py --write` was NOT run.
- **Maintain check:** `python3 scripts/maintain.py --check` exited 1: test suite failed (the same full-suite failures) with the optional Pillow missing notice. The count mirror stays unchanged because the full suite is not green.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited (only stale source pins above were updated).
- **Commit hashes:** round 1 fix `7ae63e55`; rounds 2-5 fix `a125e65b`; rounds 6-10 fix `aabd262c`; rounds 11-15 fix `b3ef3647`; rounds 16-20 fix `4d731a37`; proof/doc/ledger/stale-pin close-out commit follows with a FROM: BUCK heading.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass.
