# NPC audit - pass 30 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 30 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27, 28 and 29 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson
outfit was changed to uniform black; that decision stays with the owner.

Pass 30 was free on newest main `99a5e6a0d` (no NPC pass 30 doc, test or board claim). Claimed at
2026-12-18 16:28 CST. Pass 29 closed and untouched. Fix and test commit `b38ed27ff`.

## What pass 30 adds

| Round | File | New guard |
|---|---|---|
| 1 | People | faceOn eye Frame create/style/parent pcall |
| 2 | People | faceOn eye UICorner pcall |
| 3 | People | faceOn brow Frame create/style/parent pcall |
| 4 | People | faceOn mouth Frame create/style/parent pcall |
| 5 | People | faceOn mouth UICorner pcall |
| 6 | People | humanoid residual state writes pcall |
| 7 | People | R6 rig failure warn calls pcall |
| 8 | People | eyesOf PersonFace attribute read pcall |
| 9 | TalkBox | watch bindRemote(live) pcall |
| 10 | NpcTalk | linesFor clipLine call pcall |
| 11 | DeepWell | load push(player) pcall |
| 12 | DeepWell | load warn player.Name read pcall |
| 13 | DeepWell | periodic saveProfile(player) pcall |
| 14 | DeepWell | start onReady assignment pcall |
| 15 | DeepWell | start buildPortal call pcall |
| 16 | DeepWell | control State DeepWell.state read pcall |
| 17 | TownFolk | findSpot floorAt(cx, cz, 20) pcall |
| 18 | TownFolk | pathClear floorAt(sx, sz, 20) pcall |
| 19 | TownFolk | start floorY floorAt(x, z, 20) calls pcall (three) |
| 20 | TownFolk | start CFrame.lookAt fallback pcall |

## Rounds

## Round 01 - People faceOn guards eye Frame creation inside pcall

- **Fault / gap:** People.faceOn created, styled and parented each eye Frame raw, so a failed eye build could error the face build.
- **Fix:** People.faceOn wraps eye Frame creation, style and parent inside pcall and stores eyeFrame for the corner.
- **Test:** `scripts/test/test_npc_pass30_round01.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-01/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - People faceOn guards eye UICorner creation inside pcall

- **Fault / gap:** People.faceOn created the eye UICorner raw, so a failed corner build could error the face build.
- **Fix:** People.faceOn wraps eye UICorner creation, corner radius and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round02.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-02/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - People faceOn guards brow Frame creation inside pcall

- **Fault / gap:** People.faceOn created, styled and parented each brow Frame raw, so a failed brow build could error the face build.
- **Fix:** People.faceOn wraps brow Frame creation, style and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round03.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-03/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - People faceOn guards mouth Frame creation inside pcall

- **Fault / gap:** People.faceOn created, styled and parented the mouth Frame raw, so a failed mouth build could error the face build.
- **Fix:** People.faceOn wraps mouth Frame creation, style and parent inside pcall and stores mouthFrame.
- **Test:** `scripts/test/test_npc_pass30_round04.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-04/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - People faceOn guards mouth UICorner creation inside pcall

- **Fault / gap:** People.faceOn created the mouth UICorner raw, so a failed corner build could error the face build.
- **Fix:** People.faceOn wraps mouth UICorner creation, corner radius and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round05.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-05/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - People.build guards humanoid residual state writes inside pcall

- **Fault / gap:** People.build wrote the humanoid display distance type, health display type, walk speed and auto rotate raw, so a failed write could error the build.
- **Fix:** People.build wraps the four humanoid residual state writes inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round06.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-06/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - People.build guards R6 rig failure warn inside pcall

- **Fault / gap:** People.build called warn with model tostring on an R6 rig failure raw, so a failed warn string could error the failure path.
- **Fix:** People.build wraps both R6 rig failure warn calls inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round07.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-07/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - People.eyesOf guards PersonFace attribute read inside pcall

- **Fault / gap:** People.eyesOf read model:GetAttribute("PersonFace") raw, so a failed attribute read could error the eye setup.
- **Fix:** People.eyesOf wraps the PersonFace attribute read inside pcall and falls back to the default style.
- **Test:** `scripts/test/test_npc_pass30_round08.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-08/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - TalkBox watch guards bindRemote(live) call inside pcall

- **Fault / gap:** TalkBox watch called bindRemote(live) raw when a new remote appeared, so a failed bind could error the watch loop.
- **Fix:** TalkBox watch wraps bindRemote(live) inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round09.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-09/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk linesFor guards clipLine call inside pcall

- **Fault / gap:** NpcTalk.linesFor called clipLine(chosen[index]) raw per line, so a failed clip could error line selection.
- **Fix:** NpcTalk.linesFor wraps clipLine inside pcall and skips a failed line.
- **Test:** `scripts/test/test_npc_pass30_round10.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-10/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - DeepWell load guards push(player) call inside pcall

- **Fault / gap:** DeepWell load called push(player) raw, so a failed push could error the player load.
- **Fix:** DeepWell load wraps push(player) inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round11.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-11/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - DeepWell load guards player.Name warn read inside pcall

- **Fault / gap:** DeepWell load read player.Name raw in the failed-load warn, so a failed name read could error the warn path.
- **Fix:** DeepWell load wraps the player.Name read inside pcall and warns with a safe fallback name.
- **Test:** `scripts/test/test_npc_pass30_round12.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-12/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - DeepWell periodic save guards saveProfile(player) inside pcall

- **Fault / gap:** DeepWell periodic save called saveProfile(player) raw per player, so a failed save could error the save loop.
- **Fix:** DeepWell periodic save wraps each saveProfile(player) call inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round13.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-13/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - DeepWell start guards onReady assignment inside pcall

- **Fault / gap:** DeepWell.start assigned DeepWell.onReady raw, so a failed assignment could error start.
- **Fix:** DeepWell.start wraps the onReady function assignment inside pcall.
- **Test:** `scripts/test/test_npc_pass30_round14.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-14/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - DeepWell start guards buildPortal call inside pcall

- **Fault / gap:** DeepWell.start called buildPortal() raw, so a failed portal build could error start before prompt setup.
- **Fix:** DeepWell.start wraps buildPortal() inside pcall and keeps portal nil on failure.
- **Test:** `scripts/test/test_npc_pass30_round15.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-15/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - DeepWell control State guards DeepWell.state read inside pcall

- **Fault / gap:** DeepWell control State action read DeepWell.state(who).dust raw, so a failed state read could error the control invoke.
- **Fix:** DeepWell control State action wraps the DeepWell.state read inside pcall and falls back to "0".
- **Test:** `scripts/test/test_npc_pass30_round16.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-16/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TownFolk findSpot guards floorAt call inside pcall

- **Fault / gap:** TownFolk findSpot called floorAt(cx, cz, 20) raw in the ring loop, so a failed floor check could error finding a spot.
- **Fix:** TownFolk findSpot wraps floorAt(cx, cz, 20) inside pcall and treats failure as no floor.
- **Test:** `scripts/test/test_npc_pass30_round17.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-17/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TownFolk pathClear guards floorAt call inside pcall

- **Fault / gap:** TownFolk pathClear called floorAt(sx, sz, 20) raw per sample, so a failed floor check could error path validation.
- **Fix:** TownFolk pathClear wraps floorAt(sx, sz, 20) inside pcall and rejects the path on failure.
- **Test:** `scripts/test/test_npc_pass30_round18.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-18/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TownFolk start guards floorY floorAt calls inside pcall

- **Fault / gap:** TownFolk.start called floorAt(x, z, 20) raw at three floorY points, so a failed floor check could error the placement loop.
- **Fix:** TownFolk.start wraps all three floorY floorAt calls inside pcall and treats failure as no floor.
- **Test:** `scripts/test/test_npc_pass30_round19.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-19/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TownFolk start guards CFrame.lookAt call inside pcall

- **Fault / gap:** TownFolk.start called CFrame.lookAt(spot, ...) raw, so a failed look CFrame could error the placement loop.
- **Fix:** TownFolk.start wraps the look CFrame call inside pcall and falls back to CFrame.new(spot).
- **Test:** `scripts/test/test_npc_pass30_round20.py` failed first, then passed; proof in `captures/npc-audit-pass30/round-20/`. Fix/tests commit `b38ed27ff`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks and limits

- Failing first: `Ran 20 tests in 0.014s`, `FAILED (failures=20)` (all 20 round tests failed before fixes).
- Focused pass 30: `Ran 20 tests in 0.011s`, `OK`.
- All NPC suite: `python3 -m unittest discover -s scripts/test -t . -p 'test_npc*.py'` -> `Ran 612 tests in 0.475s`, `OK (skipped=172)`. All pass 1-29 tests and the Play fault tests pass.
- Byte-identical BETA/map copies verified with `cmp`: People, TalkBox, NpcTalk, DeepWell, TownFolk. Guidance, CastRigs, TownDresser untouched this pass.
- `python3 scripts/proof_ledger.py --check` and `python3 scripts/queue_check.py` pass after close-out.
- No Luau binary on this cloud VM, so headless Luau specs skip; these rounds are Python source-check tests, not Studio Play proof.
- TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched.

## TahaLaptop Studio Play owed

- Pass 27 checklist in `docs/NPC-AUDIT-PASS27.md`, pass 28 checklist and the five Play fault checks in `docs/NPC-PLAY-FAULT-FIXES.md` still need one real Play proof.
- Confirm no Output errors from the new guards during a fresh Play (talk open/close and click, People build, DeepWell load/save/portal, TownFolk placement).
- No NPC pass 31 started. No pass 31 unless briefed.
