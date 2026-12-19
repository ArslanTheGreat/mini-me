# NPC audit - pass 39 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 39 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 38 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. Origin NPC pass 38 (`3cdd06bcf`, doc `docs/NPC-AUDIT-PASS38.md`) was closed while this cycle ran; it stays untouched. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 38 was free on newest main `a761ca6d9` when this cycle started. While this cycle ran, origin closed NPC audit pass 38 (`3cdd06bcf`). To never overwrite a closed pass, this cycle renumbered to pass 39, dropped duplicate rounds that origin pass 38 already closed, rebuilt all 20 fresh rounds from the origin pass 38 baseline so every test failed first, and merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`. Fix and test commit `c2e888415`. Origin DeepWell portal Rim `DepthMode` fix is kept and the pass 37 round 18 pin is refreshed to match. Origin/main moved again to `3cdb9d7d3` (pickaxe feel pass 68) during close-out and was merged keeping both sides; origin pass 68 entries stay intact. Origin/main moved again to `d32f11148` (card redesign and run 4 reconciliation) during close-out and was merged keeping both sides; origin card reconciliation entries stay intact. Origin/main later moved to `0c8dd95c3` (pickaxe feel pass 69 and round 17 BETA map audit) and was merged keeping both sides; origin pass 69 and round 17 entries stay intact.

## What pass 39 adds

| Round | File | New guard |
|---|---|---|
| 1 | TalkBox | the fallback viewport size build inside pcall |
| 2 | TalkBox | the speaker rule failure warn inside pcall |
| 3 | TalkBox | the viewport read inside pcall |
| 4 | TalkBox | the idle timer clock read inside pcall |
| 5 | NpcTalk | the PlayerFromCharacter check inside pcall |
| 6 | NpcTalk | the custom line insert inside pcall |
| 7 | NpcTalk | the default line insert inside pcall |
| 8 | NpcTalk | the nested prompt insert inside pcall |
| 9 | NpcTalk | the prompt Name check inside pcall |
| 10 | NpcTalk | the orphan prompt insert inside pcall |
| 11 | People | the joint FindFirstChild call inside pcall |
| 12 | People | the R6 foot lookup inside pcall |
| 13 | People | the line insert inside pcall |
| 14 | People | the tracked walker removal inside pcall |
| 15 | People | the other walker Name checks inside pcall |
| 16 | TownFolk | the loop path and parts inserts inside pcall |
| 17 | DeepWell | the clock read inside pcall |
| 18 | DeepWell | the optional dialog line inserts inside pcall |
| 19 | DeepWell | the ring stone Name check inside pcall |
| 20 | DeepWell | the GetState invoker failure warn inside pcall |

## Rounds

## Round 01 - TalkBox.viewport guards the fallback viewport size build inside pcall

- **Fault / gap:** TalkBox.viewport built the fallback 1280x720 size raw, so a failed fallback vector build could error viewport layout.
- **Fix:** TalkBox.viewport wraps the fallback viewport size build inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round01.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-01/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox.build guards the speaker rule failure warn inside pcall

- **Fault / gap:** TalkBox.build wrote the speaker rule failure warn raw, so a failed warn could error the talk box after the rule guard failed.
- **Fix:** TalkBox.build wraps the speaker rule failure warn inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round02.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-02/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox.place guards the viewport read inside pcall

- **Fault / gap:** TalkBox.place called viewport raw, so a failed viewport read could error placing the talk box.
- **Fix:** TalkBox.place wraps the viewport read inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round03.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-03/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox.say guards the idle timer clock read inside pcall

- **Fault / gap:** TalkBox.say read os.clock raw for the idle hide timer, so a failed clock read could error showing the talk box.
- **Fix:** TalkBox.say wraps the idle timer clock read inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round04.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-04/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - NpcTalk.isPerson guards the PlayerFromCharacter check inside pcall

- **Fault / gap:** NpcTalk.isPerson called Players:GetPlayerFromCharacter raw, so a malformed model lookup could error person detection.
- **Fix:** NpcTalk.isPerson wraps the PlayerFromCharacter check inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round05.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-05/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk.customLinesFor guards the custom line insert inside pcall

- **Fault / gap:** NpcTalk.customLinesFor inserted each custom line into out raw, so a failed table insert could error parsing person lines.
- **Fix:** NpcTalk.customLinesFor wraps the custom line insert inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round06.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-06/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk.linesFor guards the default line insert inside pcall

- **Fault / gap:** NpcTalk.linesFor inserted each default line into out raw, so a failed table insert could error choosing person lines.
- **Fix:** NpcTalk.linesFor wraps the default line insert inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round07.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-07/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk.start guards the nested prompt insert inside pcall

- **Fault / gap:** NpcTalk.start inserted each nested prompt into nestedPrompts raw, so a failed table insert could error prompt cleanup.
- **Fix:** NpcTalk.start wraps the nested prompt insert inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round08.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-08/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - NpcTalk.start guards the prompt Name check inside pcall

- **Fault / gap:** NpcTalk.start read prompt.Name raw to decide whether to keep the object text, so a failed prompt field read could error prompt setup.
- **Fix:** NpcTalk.start wraps the prompt Name check inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round09.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-09/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk.start guards the orphan prompt insert inside pcall

- **Fault / gap:** NpcTalk.start inserted each orphan prompt into orphans raw, so a failed table insert could error orphan prompt cleanup.
- **Fix:** NpcTalk.start wraps the orphan prompt insert inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round10.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-10/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.rigOf guards the joint FindFirstChild call inside pcall

- **Fault / gap:** People.rigOf called model:FindFirstChild raw for each R6 joint, so a failed joint lookup could error the rig scan.
- **Fix:** People.rigOf wraps the joint FindFirstChild call inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round11.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-11/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.place guards the R6 foot lookup inside pcall

- **Fault / gap:** People.place looked up the R6 foot parts with raw FindFirstChild calls, so a failed foot lookup could error placing the person.
- **Fix:** People.place wraps the R6 foot lookup inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round12.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-12/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People.build guards the line insert inside pcall

- **Fault / gap:** People.build inserted each person line into lines raw, so a failed table insert could error building a person.
- **Fix:** People.build wraps the line insert inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round13.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-13/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - People.untrack guards the tracked walker removal inside pcall

- **Fault / gap:** People.untrack removed a tracked walker with raw table.remove, so a failed removal could error untracking a person.
- **Fix:** People.untrack wraps the tracked walker removal inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round14.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-14/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People.nearWalker guards the other walker Name checks inside pcall

- **Fault / gap:** People.nearWalker compared other.model.Name raw for walker ordering, so a failed Name read could error proximity tracking.
- **Fix:** People.nearWalker wraps the other walker Name checks inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round15.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-15/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the loop path and parts inserts inside pcall

- **Fault / gap:** TownFolk.start inserted the walker loop path and parts text raw, so a failed insert could error building the loop route.
- **Fix:** TownFolk.start wraps the loop path and parts inserts inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round16.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-16/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.beginPaidPull guards the clock read inside pcall

- **Fault / gap:** DeepWell.beginPaidPull read os.clock raw before checking cooldown, so a failed clock read could error starting a paid pull.
- **Fix:** DeepWell.beginPaidPull wraps the clock read inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round17.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-17/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.buildGirl guards the optional dialog line inserts inside pcall

- **Fault / gap:** DeepWell.buildGirl inserted the optional dialog lines into girlLines raw, so a failed table insert could error building a girl model.
- **Fix:** DeepWell.buildGirl wraps the optional dialog line inserts inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round18.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-18/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.pulse guards the ring stone Name check inside pcall

- **Fault / gap:** DeepWell.pulse read child.Name raw while collecting ring stones, so a failed Name read could error the portal pulse update.
- **Fix:** DeepWell.pulse wraps the ring stone Name check inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round19.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-19/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.start guards the GetState invoker failure warn inside pcall

- **Fault / gap:** DeepWell.start wrote the GetState invoker failure warn raw, so a failed warn could error start after a failed invoker assignment.
- **Fix:** DeepWell.start wraps the GetState invoker failure warn inside pcall.
- **Test:** `scripts/test/test_npc_pass39_round20.py` failed first, then passed; proof in `captures/npc-audit-pass39/round-20/`. Fix/tests commit `c2e888415`; merged origin/main `299d74d7d` keeping both sides in `f1f46ce25`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.210s FAILED (failures=20)` (all 20 tests failed before the fix).
- Focused pass 39: `Ran 20 tests in 0.217s OK`.
- All NPC suite after merge: `Ran 792 tests in 9.652s OK (skipped=12)`.
- Count mirror synced to 8475 tests (2 OK) on the final merged tree (8410 at pass 39 close before origin pass 68 merged).
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for TalkBox, NpcTalk, People, TownFolk and DeepWell.
- Proof is Python source checks, not Studio Play.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28, origin pass 38 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 40 started.
