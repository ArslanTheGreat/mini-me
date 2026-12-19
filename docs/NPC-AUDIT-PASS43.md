# NPC audit - pass 43 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 43 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 42 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 42 was closed on main at `428377bb5`. No NPC pass 43 artifacts existed on origin/main `1617c0d9d`. origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`. Count mirror synced to 8619. Fix and test commit `d1109b73d`.

## What pass 43 adds

| Round | File | New guard |
|---|---|---|
| 1 | TalkBox | the period suffix append inside pcall |
| 2 | TalkBox | the old connection clear inside pcall |
| 3 | TalkBox | the bound remote record inside pcall |
| 4 | TalkBox | the live remote store inside pcall |
| 5 | NpcTalk | the direct part host store inside pcall |
| 6 | NpcTalk | the descendant part host store inside pcall |
| 7 | NpcTalk | the remote wired fallback clear inside pcall |
| 8 | NpcTalk | the prompt descendant fallback inside pcall |
| 9 | People | the moving walk phase step inside pcall |
| 10 | People | the home look target inside pcall |
| 11 | People | the pause countdown inside pcall |
| 12 | People | the rest countdown inside pcall |
| 13 | TownFolk | the raycast fallback clear inside pcall |
| 14 | TownFolk | the overlap fallback clear inside pcall |
| 15 | TownFolk | the spot delta math inside pcall |
| 16 | TownFolk | the path sample point math inside pcall |
| 17 | DeepWell | the miner bonus increment inside pcall |
| 18 | DeepWell | the portal face fallback clear inside pcall |
| 19 | DeepWell | the portal beam fallback clear inside pcall |
| 20 | DeepWell | the portal light fallback clear inside pcall |

## Rounds

## Round 01 - TalkBox.short guards the period suffix append inside pcall

- **Fault / gap:** TalkBox.short appended a period to a short line raw, so a failed append could error formatting a talk line.
- **Fix:** TalkBox.short wraps the period suffix append inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round01.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-01/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox.bindRemote guards the old connection clear inside pcall

- **Fault / gap:** TalkBox.bindRemote cleared the old bound connection raw, so a failed clear could error binding the talk remote.
- **Fix:** TalkBox.bindRemote wraps the old connection clear inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round02.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-02/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox.bindRemote guards the bound remote record inside pcall

- **Fault / gap:** TalkBox.bindRemote stored the bound remote event raw, so a failed store could error binding the talk remote.
- **Fix:** TalkBox.bindRemote wraps the bound remote record inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round03.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-03/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox.bindRemote guards the live remote store inside pcall

- **Fault / gap:** TalkBox.bindRemote stored the live talk remote raw, so a failed store could error binding the talk remote.
- **Fix:** TalkBox.bindRemote wraps the live remote store inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round04.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-04/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - NpcTalk.attachClick guards the direct part host store inside pcall

- **Fault / gap:** NpcTalk.attachClick stored a direct child BasePart as the prompt host raw, so a failed store could error click setup.
- **Fix:** NpcTalk.attachClick wraps the direct part host store inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round05.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-05/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk.attachClick guards the descendant part host store inside pcall

- **Fault / gap:** NpcTalk.attachClick stored a descendant BasePart as the prompt host raw, so a failed store could error click setup.
- **Fix:** NpcTalk.attachClick wraps the descendant part host store inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round06.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-06/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk.start guards the remote wired fallback clear inside pcall

- **Fault / gap:** NpcTalk.start cleared the remote wired flag raw after a failed connect, so a failed clear could error talk remote setup.
- **Fix:** NpcTalk.start wraps the remote wired fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round07.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-07/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk.start guards the prompt descendant fallback inside pcall

- **Fault / gap:** NpcTalk.start reset a bad descendant list to an empty table raw, so a failed reset could error prompt setup.
- **Fix:** NpcTalk.start wraps the prompt descendant fallback inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round08.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-08/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - People.animateWalk guards the moving walk phase step inside pcall

- **Fault / gap:** People.animateWalk stepped the moving walk phase raw, so a failed phase update could error walk animation.
- **Fix:** People.animateWalk wraps the moving walk phase step inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round09.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-09/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.turnBody guards the home look target inside pcall

- **Fault / gap:** People.turnBody built the home look target raw, so a failed CFrame build could error body turning.
- **Fix:** People.turnBody wraps the home look target inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round10.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-10/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People walker guards the pause countdown inside pcall

- **Fault / gap:** People walker loop subtracted the pause timer raw, so a failed countdown could error walker movement.
- **Fix:** People walker wraps the pause countdown inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round11.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-11/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People walker guards the rest countdown inside pcall

- **Fault / gap:** People walker loop subtracted the rest timer raw, so a failed countdown could error walker movement.
- **Fix:** People walker wraps the rest countdown inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round12.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-12/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.floorAt guards the raycast fallback clear inside pcall

- **Fault / gap:** TownFolk.floorAt cleared the raycast hit raw after a failed raycast, so a failed clear could error floor placement.
- **Fix:** TownFolk.floorAt wraps the raycast fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round13.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-13/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.clearAt guards the overlap fallback clear inside pcall

- **Fault / gap:** TownFolk.clearAt cleared the overlap parts raw after a failed query, so a failed clear could error clearance checks.
- **Fix:** TownFolk.clearAt wraps the overlap fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round14.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-14/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.farFromOccupied guards the spot delta math inside pcall

- **Fault / gap:** TownFolk.farFromOccupied computed the spot delta with raw subtraction, so a failed math call could error clearance checks.
- **Fix:** TownFolk.farFromOccupied wraps the spot delta math inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round15.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-15/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.pathClear guards the path sample point math inside pcall

- **Fault / gap:** TownFolk.pathClear computed each path sample point with raw math, so a failed math call could error walk path clearance.
- **Fix:** TownFolk.pathClear wraps the path sample point math inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round16.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-16/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.addDust guards the miner bonus increment inside pcall

- **Fault / gap:** DeepWell.addDust incremented the reward amount raw for the Miner girl, so a failed increment could error dust payout.
- **Fix:** DeepWell.addDust wraps the miner bonus increment inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round17.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-17/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.pulse guards the portal face fallback clear inside pcall

- **Fault / gap:** DeepWell.pulse cleared the portal face handle raw after a failed lookup, so a failed clear could error the portal pulse.
- **Fix:** DeepWell.pulse wraps the portal face fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round18.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-18/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.pulse guards the portal beam fallback clear inside pcall

- **Fault / gap:** DeepWell.pulse cleared the portal beam handle raw after a failed lookup, so a failed clear could error the portal pulse.
- **Fix:** DeepWell.pulse wraps the portal beam fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round19.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-19/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.pulse guards the portal light fallback clear inside pcall

- **Fault / gap:** DeepWell.pulse cleared the portal light handle raw after a failed lookup, so a failed clear could error the portal pulse.
- **Fix:** DeepWell.pulse wraps the portal light fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass43_round20.py` failed first, then passed; proof in `captures/npc-audit-pass43/round-20/`. Fix/tests commit `d1109b73d`; origin/main `1617c0d9d` was merged keeping both sides in `72bc50f8b`; origin then moved to `ab6f59b0e` (pickaxe feel pass 72 Play captures) and was merged keeping both sides in `4c5e02988`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.333s FAILED (failures=20)` (all 20 tests failed before the fix).
- Focused pass 43: `Ran 20 tests in 0.272s OK`.
- All NPC suite: `Ran 872 tests in 10.060s OK (skipped=12)`.
- Count mirror synced to 8619 tests (2 OK).
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for TalkBox, NpcTalk, People, TownFolk and DeepWell.
- Proof is Python source checks, not Studio Play.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28, pass 40, pass 41, pass 42 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 44 started.
