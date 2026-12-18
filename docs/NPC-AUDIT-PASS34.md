# NPC audit - pass 34 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 34 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 33 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 34 was free on newest main `aec4d9168` (no NPC pass 34 doc, test or board claim). Claimed 2026-12-18 17:03 CST. Pass 33 closed and untouched. Fix and test commit `d91df526d`.

## What pass 34 adds

| Round | File | New guard |
|---|---|---|
| 1 | DeepWell | buildGirl People.build call pcall |
| 2 | DeepWell | spawnGirls spot offset add pcall |
| 3 | DeepWell | spawnGirls girls table write pcall |
| 4 | DeepWell | pulse log print pcall |
| 5 | TownFolk | clearOfDoors delta subtraction pcall |
| 6 | TownFolk | cacheDoors log prints pcall |
| 7 | TownFolk | cacheDoors door insert pcall |
| 8 | NpcTalk | trigger nameFor call pcall |
| 9 | NpcTalk | trigger lastLineFor call pcall |
| 10 | NpcTalk | start log print pcall |
| 11 | NpcTalk | nameFor titleName call pcall |
| 12 | People | build descendant scan pcall |
| 13 | People | eyesOf descendant scan pcall |
| 14 | People | walkLoop root lookup pcall |
| 15 | People | walkLoop descendant scan pcall |
| 16 | People | walkLoop place call pcall |
| 17 | People | build part lookups pcall |
| 18 | TalkBox | watch humanoid call pcall |
| 19 | TalkBox | watch place call pcall |
| 20 | TalkBox | ready log print pcall |

## Rounds

## Round 01 - DeepWell buildGirl guards People.build call inside pcall

- **Fault / gap:** DeepWell buildGirl called People.build raw, so a build error could error the girl build.
- **Fix:** DeepWell buildGirl wraps the People.build call inside pcall and returns nil when it fails.
- **Test:** `scripts/test/test_npc_pass34_round01.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-01/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - DeepWell spawnGirls guards spot offset add inside pcall

- **Fault / gap:** DeepWell spawnGirls added the spot offset to the portal point raw, so a bad portal value or offset could stop girl spawning.
- **Fix:** DeepWell spawnGirls wraps the portal plus offset add inside pcall and skips a failed spot.
- **Test:** `scripts/test/test_npc_pass34_round02.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-02/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - DeepWell spawnGirls guards girls table write inside pcall

- **Fault / gap:** DeepWell spawnGirls wrote DeepWell.girls[girl.id] raw, so a table write error could stop girl spawning.
- **Fix:** DeepWell spawnGirls wraps the girls table write inside pcall.
- **Test:** `scripts/test/test_npc_pass34_round03.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-03/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - DeepWell.pulse guards pulse log print inside pcall

- **Fault / gap:** DeepWell.pulse printed its log line raw, so a print error could error the pulse.
- **Fix:** DeepWell.pulse wraps the pulse log print inside pcall.
- **Test:** `scripts/test/test_npc_pass34_round04.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-04/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - TownFolk.clearOfDoors guards delta subtraction inside pcall

- **Fault / gap:** TownFolk.clearOfDoors subtracted door position fields before the type check, so a malformed value could error the scan.
- **Fix:** TownFolk.clearOfDoors wraps the delta subtraction inside pcall and drops bad values.
- **Test:** `scripts/test/test_npc_pass34_round05.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-05/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - TownFolk.cacheDoors guards log prints inside pcall

- **Fault / gap:** TownFolk.cacheDoors printed door count logs raw, so a print error could error the door scan.
- **Fix:** TownFolk.cacheDoors wraps both door log prints inside pcall.
- **Test:** `scripts/test/test_npc_pass34_round06.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-06/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - TownFolk.cacheDoors guards door insert inside pcall

- **Fault / gap:** TownFolk.cacheDoors inserted a found door raw, so an insert error could error the door scan.
- **Fix:** TownFolk.cacheDoors wraps the door table insert inside pcall.
- **Test:** `scripts/test/test_npc_pass34_round07.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-07/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk trigger guards nameFor call inside pcall

- **Fault / gap:** NpcTalk prompt trigger called nameFor(model) raw, so a name lookup error could error the talk press.
- **Fix:** NpcTalk trigger wraps the nameFor call inside pcall and falls back to the prompt label.
- **Test:** `scripts/test/test_npc_pass34_round08.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-08/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - NpcTalk trigger guards lastLineFor call inside pcall

- **Fault / gap:** NpcTalk prompt trigger called lastLineFor(model) raw, so a last line lookup error could error the talk press.
- **Fix:** NpcTalk trigger wraps the lastLineFor call inside pcall and falls back to nil.
- **Test:** `scripts/test/test_npc_pass34_round09.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-09/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk.start guards start log print inside pcall

- **Fault / gap:** NpcTalk.start printed its summary log raw, so a print error could error startup after the work.
- **Fix:** NpcTalk.start wraps the summary log print inside pcall.
- **Test:** `scripts/test/test_npc_pass34_round10.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-10/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - NpcTalk.nameFor guards titleName call inside pcall

- **Fault / gap:** NpcTalk.nameFor called titleName(label) raw, so a title casing error could error the name fallback.
- **Fix:** NpcTalk.nameFor wraps the titleName call inside pcall and falls back to the plain label.
- **Test:** `scripts/test/test_npc_pass34_round11.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-11/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.build guards descendant scan inside pcall

- **Fault / gap:** People.build called model:GetDescendants() raw, so a scan error could error the build after the body is made.
- **Fix:** People.build wraps the build descendant scan inside pcall and keeps the inner IsA and query guards.
- **Test:** `scripts/test/test_npc_pass34_round12.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-12/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People.eyesOf guards descendant scan inside pcall

- **Fault / gap:** People.eyesOf called model:GetDescendants() raw, so a scan error could error the eye lookup.
- **Fix:** People.eyesOf wraps the eye descendant scan inside pcall and keeps the inner IsA guard.
- **Test:** `scripts/test/test_npc_pass34_round13.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-13/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - People.walkLoop guards root lookup inside pcall

- **Fault / gap:** People.walkLoop looked up HumanoidRootPart raw, so a lookup error could error the walker setup.
- **Fix:** People.walkLoop wraps the walker root lookup inside pcall and keeps the root IsA guard.
- **Test:** `scripts/test/test_npc_pass34_round14.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-14/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People.walkLoop guards descendant scan inside pcall

- **Fault / gap:** People.walkLoop called model:GetDescendants() raw, so a scan error could error the walker setup.
- **Fix:** People.walkLoop wraps the walker descendant scan inside pcall and keeps the inner collision guard.
- **Test:** `scripts/test/test_npc_pass34_round15.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-15/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - People.walkLoop guards place call inside pcall

- **Fault / gap:** People.walkLoop called place with the first lookAt frame raw, so a place error could error the walker setup.
- **Fix:** People.walkLoop wraps the walker place call inside pcall.
- **Test:** `scripts/test/test_npc_pass34_round16.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-16/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - People.build guards part lookups inside pcall

- **Fault / gap:** People.build looked up head, arm and leg parts raw before guarded writes, so a lookup error could error the build.
- **Fix:** People.build wraps the head, arm and leg part lookups inside pcall and clears a missing part.
- **Test:** `scripts/test/test_npc_pass34_round17.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-17/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TalkBox.watch guards humanoid call inside pcall

- **Fault / gap:** TalkBox.watch called humanoid() raw each tick, so a humanoid lookup error could error the watch loop.
- **Fix:** TalkBox.watch wraps the humanoid call inside pcall and treats failure as no humanoid.
- **Test:** `scripts/test/test_npc_pass34_round18.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-18/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox.watch guards place call inside pcall

- **Fault / gap:** TalkBox.watch called place() raw each tick, so a layout error could error the watch loop.
- **Fix:** TalkBox.watch wraps the place call inside pcall.
- **Test:** `scripts/test/test_npc_pass34_round19.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-19/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TalkBox ready guards ready log print inside pcall

- **Fault / gap:** TalkBox printed its ready log raw at startup, so a print error could stop the script return.
- **Fix:** TalkBox wraps the ready log print inside pcall.
- **Test:** `scripts/test/test_npc_pass34_round20.py` failed first, then passed; proof in `captures/npc-audit-pass34/round-20/`. Fix/tests commit `d91df526d`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.024s FAILED (failures=20)`.
- Focused pass 34: `Ran 20 tests in 0.024s OK`.
- All NPC suite: `Ran 692 tests in 0.753s OK (skipped=172)`.
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for DeepWell, TownFolk, NpcTalk, People and TalkBox.
- No Luau binary on this VM, so headless Luau specs skip; proof is Python source checks.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 35 started.
