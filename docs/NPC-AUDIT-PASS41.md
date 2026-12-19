# NPC audit - pass 41 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 41 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 40 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 40 was closed on main at `8016e6f4e`. No NPC pass 41 artifacts existed on origin/main `8016e6f4e`. origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed). Count mirror synced to 8543. Fix and test commit `d87a06748`.

## What pass 41 adds

| Round | File | New guard |
|---|---|---|
| 1 | TalkBox | the edge trims inside pcall |
| 2 | TalkBox | the clean trim inside pcall |
| 3 | TalkBox | the cut punctuation cleanup inside pcall |
| 4 | TalkBox | the seen line and shown insert inside pcall |
| 5 | NpcTalk | the tail trim inside pcall |
| 6 | NpcTalk | the wired click mark inside pcall |
| 7 | NpcTalk | the remote wired mark inside pcall |
| 8 | NpcTalk | the players wired mark inside pcall |
| 9 | People | the rig joint store inside pcall |
| 10 | People | the foot offset inside pcall |
| 11 | People | the fallback look vector inside pcall |
| 12 | People | the idle clock step inside pcall |
| 13 | TownFolk | the door distance store inside pcall |
| 14 | TownFolk | the span max inside pcall |
| 15 | TownFolk | the door position copy inside pcall |
| 16 | TownFolk | the human counter increment inside pcall |
| 17 | DeepWell | the ring stone part call inside pcall |
| 18 | DeepWell | the stored profile fields inside pcall |
| 19 | DeepWell | the clean collection store inside pcall |
| 20 | DeepWell | the unsafe clear inside pcall |

## Rounds

## Round 01 - TalkBox.short guards the edge trims inside pcall

- **Fault / gap:** TalkBox.short trimmed edge spaces with raw string.gsub calls, so a failed trim could error formatting a talk line.
- **Fix:** TalkBox.short wraps the edge trims inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round01.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-01/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox.short guards the clean trim inside pcall

- **Fault / gap:** TalkBox.short trimmed spaces after punctuation with a raw string.gsub, so a failed trim could error formatting a talk line.
- **Fix:** TalkBox.short wraps the clean trim inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round02.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-02/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox.short guards the cut punctuation cleanup inside pcall

- **Fault / gap:** TalkBox.short stripped trailing punctuation from a clipped line with a raw string.gsub, so a failed cleanup could error formatting a talk line.
- **Fix:** TalkBox.short wraps the cut punctuation cleanup inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round03.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-03/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox.say guards the seen line and shown insert inside pcall

- **Fault / gap:** TalkBox.say marked seen lines and appended shown lines raw, so a failed table write could error showing the talk box.
- **Fix:** TalkBox.say wraps the seen line and shown insert inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round04.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-04/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - NpcTalk.clipLine guards the tail trim inside pcall

- **Fault / gap:** NpcTalk.clipLine trimmed trailing spaces from a clipped tail with a raw string.gsub, so a failed trim could error line clipping.
- **Fix:** NpcTalk.clipLine wraps the tail trim inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round05.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-05/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk.attachClick guards the wired click mark inside pcall

- **Fault / gap:** NpcTalk.attachClick marked a wired click detector raw, so a failed table write could error click setup.
- **Fix:** NpcTalk.attachClick wraps the wired click mark inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round06.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-06/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk.start guards the remote wired mark inside pcall

- **Fault / gap:** NpcTalk.start set the remote wired flag raw, so a failed flag write could error talk remote setup.
- **Fix:** NpcTalk.start wraps the remote wired mark inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round07.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-07/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk.start guards the players wired mark inside pcall

- **Fault / gap:** NpcTalk.start set the players wired flag raw, so a failed flag write could error talk cleanup setup.
- **Fix:** NpcTalk.start wraps the players wired mark inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round08.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-08/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - People.rigOf guards the rig joint store inside pcall

- **Fault / gap:** People.rigOf stored each R6 joint in rig raw, so a failed table write could error the rig scan.
- **Fix:** People.rigOf wraps the rig joint store inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round09.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-09/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.place guards the foot offset inside pcall

- **Fault / gap:** People.place computed the foot offset raw, so a failed offset write could error placing a person.
- **Fix:** People.place wraps the foot offset inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round10.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-10/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.place guards the fallback look vector inside pcall

- **Fault / gap:** People.place built the fallback look vector raw, so a failed vector build could error placing a person.
- **Fix:** People.place wraps the fallback look vector inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round11.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-11/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.animateIdle guards the idle clock step inside pcall

- **Fault / gap:** People.animateIdle stepped the idle clock raw, so a failed clock write could error idle animation.
- **Fix:** People.animateIdle wraps the idle clock step inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round12.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-12/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.nearestDoorway guards the door distance store inside pcall

- **Fault / gap:** TownFolk.nearestDoorway stored the best door distance raw, so a failed distance write could error doorway lookup.
- **Fix:** TownFolk.nearestDoorway wraps the door distance store inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round13.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-13/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.clearOfDoors guards the span max inside pcall

- **Fault / gap:** TownFolk.clearOfDoors computed the spot span with a raw math.max, so a failed span cleanup could error clearance checks.
- **Fix:** TownFolk.clearOfDoors wraps the span max inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round14.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-14/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.nearestDoorway guards the door position copy inside pcall

- **Fault / gap:** TownFolk.nearestDoorway copied the door position raw, so a failed copy could error doorway lookup.
- **Fix:** TownFolk.nearestDoorway wraps the door position copy inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round15.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-15/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the human counter increment inside pcall

- **Fault / gap:** TownFolk.start incremented the Humanoid counter raw, so a failed counter update could error building the town folk.
- **Fix:** TownFolk.start wraps the human counter increment inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round16.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-16/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.buildPortal guards the ring stone part call inside pcall

- **Fault / gap:** DeepWell.buildPortal built each ring stone part raw, so a failed part build could error the portal ring.
- **Fix:** DeepWell.buildPortal wraps the ring stone part call inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round17.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-17/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.load guards the stored profile fields inside pcall

- **Fault / gap:** DeepWell.load copied the stored profile fields raw, so a failed storedNumber cleanup could error loading a player.
- **Fix:** DeepWell.load wraps the stored profile fields inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round18.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-18/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.load guards the clean collection store inside pcall

- **Fault / gap:** DeepWell.load stored the clean collection raw, so a failed collection write could error loading a player.
- **Fix:** DeepWell.load wraps the clean collection store inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round19.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-19/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.load guards the unsafe clear inside pcall

- **Fault / gap:** DeepWell.load cleared the unsafe player flag raw, so a failed clear could error loading a player.
- **Fix:** DeepWell.load wraps the unsafe clear inside pcall.
- **Test:** `scripts/test/test_npc_pass41_round20.py` failed first, then passed; proof in `captures/npc-audit-pass41/round-20/`. Fix/tests commit `d87a06748`; origin/main `8016e6f4e` was unchanged during pass 41 edits (no origin merge needed).
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.275s FAILED (failures=20)` (all 20 tests failed before the fix).
- Focused pass 41: `Ran 20 tests in 0.256s OK`.
- All NPC suite: `Ran 832 tests in 9.625s OK (skipped=12)`.
- Count mirror synced to 8543 tests (2 OK).
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for TalkBox, NpcTalk, People, TownFolk and DeepWell.
- Proof is Python source checks, not Studio Play.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28, pass 40 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 42 started.
