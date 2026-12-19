# NPC audit - pass 19 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 19 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 19 was already claimed and round 1 was on newest main (`419d07b67`/`690b52169`) when this
lane was cut by a daily limit. This run continued the open pass 19 (no number was overwritten;
passes 1-18 stay closed) and finished rounds 2-20 plus the close. Master's goal of about 20 NPC
passes in total is met on the repo side; next free NPC pass is 20.

## What pass 19 adds beyond passes 1-18

| Round | New ground vs passes 1-18 |
|---|---|
| 1 | People.build guards the leg part IsA checks inside pcall |
| 2 | People.animateIdle reads the root Position inside pcall |
| 3 | People.blinkEyes guards the eye size write inside pcall |
| 4 | People.turnBody guards the root Parent read inside pcall |
| 5 | People.turnBody guards the root CFrame read and Lerp write inside pcall |
| 6 | People heartbeat reads the HG_TalkHold attribute inside pcall |
| 7 | NpcTalk triggered handler guards the oldSaid IsA check inside pcall |
| 8 | NpcTalk.nameFor reads the humanoid DisplayName inside pcall |
| 9 | NpcTalk.inTownFolk guards the parent Name and Parent reads inside pcall |
| 10 | NpcTalk.isPerson guards the DeepWellGirls parent reads inside pcall |
| 11 | NpcTalk.start guards the OnServerEvent connect inside pcall |
| 12 | NpcTalk.start guards the prompt Triggered connect inside pcall |
| 13 | NpcTalk triggered handler guards the said line write inside pcall |
| 14 | TalkBox.giveWalkBack reads the WalkSpeed for TalkWalk inside pcall |
| 15 | TalkBox.humanoid reads player.Character inside pcall |
| 16 | TalkBox.panelOpen guards the snipe frame lookup inside pcall |
| 17 | TalkBox.say guards the row text writes inside pcall |
| 18 | DeepWell.pulse bump helper guards the part IsA check inside pcall |
| 19 | DeepWell.pulse guards the beam IsA check inside pcall |
| 20 | DeepWell.pulse delayed light restore guards the Brightness write inside pcall |

## Rounds

## Round 1 - People.build guards the leg part IsA checks inside pcall

- **Fault / gap:** People.build called p:IsA raw for the Left Leg and Right Leg parts, so a malformed leg errored the build. Fix: Call p:IsA inside pcall and tint the leg only when the call succeeds and it is a BasePart.
- **Test:** `scripts/test/test_npc_pass19_round01.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-01/`. Fix commit `419d07b67`, proof commit `690b52169`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - People.animateIdle reads the root Position inside pcall

- **Fault / gap:** People.animateIdle read entry.root.Position raw, so a malformed root errored the idle loop. Fix: Read entry.root.Position inside pcall and keep the idle yaw when the read fails.
- **Test:** `scripts/test/test_npc_pass19_round02.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-02/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - People.blinkEyes guards the eye size write inside pcall

- **Fault / gap:** People.blinkEyes wrote eye.frame.Size raw, so a malformed eye frame errored the blink loop. Fix: Wrap the eye.frame.Size write inside pcall.
- **Test:** `scripts/test/test_npc_pass19_round03.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-03/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - People.turnBody guards the root Parent read inside pcall

- **Fault / gap:** People.turnBody read root.Parent raw, so a malformed root errored the body turn. Fix: Read root.Parent inside pcall and return when the parent read fails.
- **Test:** `scripts/test/test_npc_pass19_round04.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-04/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - People.turnBody guards the root CFrame read and Lerp write inside pcall

- **Fault / gap:** People.turnBody read and wrote root.CFrame raw, so a malformed root errored the turn apply. Fix: Wrap the root.CFrame Lerp read and write inside pcall.
- **Test:** `scripts/test/test_npc_pass19_round05.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-05/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - People heartbeat reads the HG_TalkHold attribute inside pcall

- **Fault / gap:** People heartbeat read entry.model:GetAttribute("HG_TalkHold") raw, so a malformed model errored the heartbeat. Fix: Read the HG_TalkHold attribute inside pcall and treat a failed read as no hold.
- **Test:** `scripts/test/test_npc_pass19_round06.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-06/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - NpcTalk triggered handler guards the oldSaid IsA check inside pcall

- **Fault / gap:** NpcTalk trigger read oldSaid:IsA("StringValue") raw when switching speaker, so a malformed old line errored the talk. Fix: Call oldSaid:IsA inside pcall and clear oldSaid.Value only for a validated StringValue.
- **Test:** `scripts/test/test_npc_pass19_round07.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-07/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - NpcTalk.nameFor reads the humanoid DisplayName inside pcall

- **Fault / gap:** NpcTalk.nameFor read humanoid.DisplayName raw, so a malformed Humanoid errored the name reveal. Fix: Read humanoid.DisplayName inside pcall and fall back to an empty display name.
- **Test:** `scripts/test/test_npc_pass19_round08.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-08/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - NpcTalk.inTownFolk guards the parent Name and Parent reads inside pcall

- **Fault / gap:** NpcTalk.inTownFolk read model.Parent and parent.Name raw, so a malformed parent errored the person check. Fix: Read the model parent and each parent Name and Parent inside pcall and fail closed.
- **Test:** `scripts/test/test_npc_pass19_round09.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-09/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk.isPerson guards the DeepWellGirls parent reads inside pcall

- **Fault / gap:** NpcTalk.isPerson read model.Parent and parent.Name raw in the girls loop, so a malformed parent errored the person check. Fix: Read the start parent and each parent Name and Parent inside pcall and keep the girls skip.
- **Test:** `scripts/test/test_npc_pass19_round10.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-10/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - NpcTalk.start guards the OnServerEvent connect inside pcall

- **Fault / gap:** NpcTalk.start called remote.OnServerEvent:Connect raw, so a bad remote event errored the talk setup. Fix: Wrap the OnServerEvent connect inside pcall and store wiredRemote and remoteConnection only on success; retry on failure.
- **Test:** `scripts/test/test_npc_pass19_round11.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-11/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - NpcTalk.start guards the prompt Triggered connect inside pcall

- **Fault / gap:** NpcTalk.start called prompt.Triggered:Connect raw, so a bad prompt errored the prompt setup. Fix: Wrap the prompt Triggered connect inside pcall and mark the prompt wired only on success.
- **Test:** `scripts/test/test_npc_pass19_round12.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-12/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - NpcTalk triggered handler guards the said line write inside pcall

- **Fault / gap:** NpcTalk trigger wrote said.Value raw for the talk lines, so a malformed line container errored the talk. Fix: Wrap the said.Value line write inside pcall.
- **Test:** `scripts/test/test_npc_pass19_round13.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-13/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TalkBox.giveWalkBack reads the WalkSpeed for TalkWalk inside pcall

- **Fault / gap:** TalkBox.giveWalkBack read hum.WalkSpeed raw for the TalkWalk attribute, so a malformed Humanoid errored the walk restore tail. Fix: Read hum.WalkSpeed inside pcall and set TalkWalk to -1 on a failed read.
- **Test:** `scripts/test/test_npc_pass19_round14.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-14/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TalkBox.humanoid reads player.Character inside pcall

- **Fault / gap:** TalkBox.humanoid read player.Character raw, so a malformed player errored the humanoid lookup. Fix: Read player.Character inside pcall and return nil when the read fails.
- **Test:** `scripts/test/test_npc_pass19_round15.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-15/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TalkBox.panelOpen guards the snipe frame lookup inside pcall

- **Fault / gap:** TalkBox.panelOpen called snipe:FindFirstChild raw, so a malformed SnipeHud errored the panel check every frame. Fix: Wrap snipe:FindFirstChild(name, true) inside pcall and skip the frame on a failed lookup.
- **Test:** `scripts/test/test_npc_pass19_round16.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-16/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TalkBox.say guards the row text writes inside pcall

- **Fault / gap:** TalkBox.say wrote rows[index].Text raw, so a malformed row label errored the talk show. Fix: Wrap each row text write inside pcall.
- **Test:** `scripts/test/test_npc_pass19_round17.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-17/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.pulse bump helper guards the part IsA check inside pcall

- **Fault / gap:** DeepWell.pulse bump called part:IsA("BasePart") raw, so a malformed portal part errored the pulse. Fix: Call part:IsA inside pcall inside the bump helper and set the pulse attributes only on a BasePart.
- **Test:** `scripts/test/test_npc_pass19_round18.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-18/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.pulse guards the beam IsA check inside pcall

- **Fault / gap:** DeepWell.pulse called beam:IsA("BasePart") raw, so a malformed portal beam errored the pulse. Fix: Call beam:IsA inside pcall and bump the beam only on a validated BasePart.
- **Test:** `scripts/test/test_npc_pass19_round19.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-19/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.pulse delayed light restore guards the Brightness write inside pcall

- **Fault / gap:** DeepWell.pulse bumpLight wrote item.Brightness raw in the delayed restore, so a malformed PointLight errored the task. Fix: Wrap the delayed item.Brightness restore inside pcall while keeping the parent check.
- **Test:** `scripts/test/test_npc_pass19_round20.py` failed first on old source, then passed; proof in `captures/npc-audit-pass19/round-20/`. Fix commit `e3c7553f6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Final check

- **Claimed number:** pass 19 was already open on newest main (round 1 landed at `419d07b67`/`690b52169`); this run continued pass 19 and did not overwrite passes 1-18 or any other lane. Next free NPC pass is 20.
- **Rounds:** 20 rounds total; round 1 was landed earlier; rounds 2-20 tests were created first and failed on old source (`Ran 20 tests in 0.010s`, `FAILED (failures=19)`), then all 20 passed after the fixes (`Ran 20 tests in 0.010s`, `OK`). Failing-first log in `captures/npc-audit-pass19/failing-first.log`.
- **Regression pins:** three own-lane pins updated for the guarded source shape: `test_npc_pass18_round17`, `test_npc_pass12_round08` and `test_npc_pass7_round14` (comments name the pass 19 guard).
- **Checks:** focused pass 19 `Ran 20 tests in 0.010s OK`; all NPC pass 1-19 tests `Ran 387 tests in 0.220s OK (skipped=129)` (129 shim tests skip because this cloud chat has no Luau binary); related tests `Ran 19 tests OK (skipped=10)` (`test_r6_audit_round18`, `test_talk_box`, `test_world_pass7_round11`, `test_map_pass19_round19`, `test_map_pass2_round3`); four shared pairs byte-identical with `cmp`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3454 rows` after rebase with newest main.
- **Copies:** `People`, `NpcTalk`, `TalkBox` and `DeepWell` BETA/map copies are byte-identical. All edited files keep LF line endings.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 stock body only, joint `C0` only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, pickaxe, movement, HUD, lighting and world source/tests were not edited. Count mirror and the 2 world stale pins are left to their owners.
- **Commit hashes:** round 1 fix `419d07b67`; rounds 2-20 fix `e3c7553f6`; proofs, ledger, board, doc, queue and handoff close commit follows.
- **Still owed:** real Studio Play proof on TahaLaptop for the NPC talk, prompt, walker, R6 look and talk box behaviour covered here; one real proof is enough. No Studio Play frame was taken in this pass.
