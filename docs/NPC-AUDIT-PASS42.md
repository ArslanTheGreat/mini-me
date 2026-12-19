# NPC audit - pass 42 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 42 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 40 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 41 was closed on main at `6a1a74258`. No NPC pass 42 artifacts existed on origin/main `f50503dff`. origin/main `f50503dff` was merged keeping both sides in `70f074538`. Count mirror synced to 8578. Fix and test commit `a1fa1931d`.

## What pass 42 adds

| Round | File | New guard |
|---|---|---|
| 1 | TalkBox | the edge trims inside pcall |
| 2 | TalkBox | the clipped name punctuation cleanup inside pcall |
| 3 | TalkBox | the short name punctuation cleanup inside pcall |
| 4 | TalkBox | the fallback close button call inside pcall |
| 5 | NpcTalk | the period suffix append inside pcall |
| 6 | NpcTalk | the click detector store inside pcall |
| 7 | NpcTalk | the old remote connection clear inside pcall |
| 8 | NpcTalk | the total prompt counter increment inside pcall |
| 9 | People | the idle scan yaw calculation inside pcall |
| 10 | People | the head yaw blend inside pcall |
| 11 | People | the walk speed clamp inside pcall |
| 12 | People | the nearest door look target inside pcall |
| 13 | TownFolk | the doorway cache reset inside pcall |
| 14 | TownFolk | the walker loop spot copy inside pcall |
| 15 | TownFolk | the doorway delta and distance math inside pcall |
| 16 | TownFolk | the fallback look target copy inside pcall |
| 17 | DeepWell | the ring foot part call inside pcall |
| 18 | DeepWell | the portal step part call inside pcall |
| 19 | DeepWell | the rune part call inside pcall |
| 20 | DeepWell | the portal prompt fallback clear inside pcall |

## Rounds

## Round 01 - TalkBox.shortName guards the edge trims inside pcall

- **Fault / gap:** TalkBox.shortName trimmed edge spaces with raw string.gsub calls, so a failed trim could error formatting a short name.
- **Fix:** TalkBox.shortName wraps the edge trims inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round01.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-01/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox.shortName guards the clipped name punctuation cleanup inside pcall

- **Fault / gap:** TalkBox.shortName stripped trailing punctuation from a clipped name with a raw string.gsub, so a failed cleanup could error formatting a short name.
- **Fix:** TalkBox.shortName wraps the clipped name punctuation cleanup inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round02.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-02/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox.shortName guards the short name punctuation cleanup inside pcall

- **Fault / gap:** TalkBox.shortName stripped trailing punctuation from a short name with a raw string.gsub, so a failed cleanup could error formatting a short name.
- **Fix:** TalkBox.shortName wraps the short name punctuation cleanup inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round03.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-03/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox.build guards the fallback close button call inside pcall

- **Fault / gap:** TalkBox.build called fallbackClose raw, so a failed close button build could error showing the talk box.
- **Fix:** TalkBox.build wraps the fallback close button call inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round04.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-04/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - NpcTalk.clipLine guards the period suffix append inside pcall

- **Fault / gap:** NpcTalk.clipLine appended a period to a clipped line raw, so a failed append could error line clipping.
- **Fix:** NpcTalk.clipLine wraps the period suffix append inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round05.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-05/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk.attachClick guards the click detector store inside pcall

- **Fault / gap:** NpcTalk.attachClick stored an existing click detector raw, so a failed store could error click setup.
- **Fix:** NpcTalk.attachClick wraps the click detector store inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round06.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-06/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk.start guards the old remote connection clear inside pcall

- **Fault / gap:** NpcTalk.start cleared the old remote connection and wired flag raw, so a failed clear could error talk remote setup.
- **Fix:** NpcTalk.start wraps the old remote connection clear inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round07.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-07/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk.start guards the total prompt counter increment inside pcall

- **Fault / gap:** NpcTalk.start incremented the total prompt counter raw, so a failed counter update could error prompt setup.
- **Fix:** NpcTalk.start wraps the total prompt counter increment inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round08.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-08/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - People.animateIdle guards the idle scan yaw calculation inside pcall

- **Fault / gap:** People.animateIdle computed the idle scan yaw raw, so a failed math call could error idle animation.
- **Fix:** People.animateIdle wraps the idle scan yaw calculation inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round09.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-09/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.animateIdle guards the head yaw blend inside pcall

- **Fault / gap:** People.animateIdle blended the head yaw raw, so a failed blend could error idle animation.
- **Fix:** People.animateIdle wraps the head yaw blend inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round10.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-10/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.animateWalk guards the walk speed clamp inside pcall

- **Fault / gap:** People.animateWalk clamped the walk speed raw, so a failed speed read could error walk animation.
- **Fix:** People.animateWalk wraps the walk speed clamp inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round11.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-11/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.turnBody guards the nearest door look target inside pcall

- **Fault / gap:** People.turnBody built the nearest door look target raw, so a failed CFrame build could error body turning.
- **Fix:** People.turnBody wraps the nearest door look target inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round12.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-12/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.cacheDoors guards the doorway cache reset inside pcall

- **Fault / gap:** TownFolk.cacheDoors reset the doorway cache raw, so a failed table reset could error doorway caching.
- **Fix:** TownFolk.cacheDoors wraps the doorway cache reset inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round13.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-13/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.start guards the walker loop spot copy inside pcall

- **Fault / gap:** TownFolk.start copied the walker loop fallback spot raw, so a failed copy could error town folk start.
- **Fix:** TownFolk.start wraps the walker loop spot copy inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round14.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-14/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.nearestDoorway guards the doorway delta and distance math inside pcall

- **Fault / gap:** TownFolk.nearestDoorway computed each door delta and distance with raw math, so a failed math call could error doorway lookup.
- **Fix:** TownFolk.nearestDoorway wraps the doorway delta and distance math inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round15.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-15/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the fallback look target copy inside pcall

- **Fault / gap:** TownFolk.start copied a fallback look target raw, so a failed copy could error town folk start.
- **Fix:** TownFolk.start wraps the fallback look target copy inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round16.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-16/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.buildPortal guards the ring foot part call inside pcall

- **Fault / gap:** DeepWell.buildPortal built each ring foot part raw, so a failed part build could error the portal ring.
- **Fix:** DeepWell.buildPortal wraps the ring foot part call inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round17.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-17/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.buildPortal guards the portal step part call inside pcall

- **Fault / gap:** DeepWell.buildPortal built the portal step part raw, so a failed part build could error the portal.
- **Fix:** DeepWell.buildPortal wraps the portal step part call inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round18.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-18/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.buildPortal guards the rune part call inside pcall

- **Fault / gap:** DeepWell.buildPortal built each rune stone part raw, so a failed part build could error the portal runes.
- **Fix:** DeepWell.buildPortal wraps the rune part call inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round19.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-19/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.buildPortal guards the portal prompt fallback clear inside pcall

- **Fault / gap:** DeepWell.buildPortal cleared the portal prompt handle raw after a failed build, so a failed clear could error the portal prompt setup.
- **Fix:** DeepWell.buildPortal wraps the portal prompt fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass42_round20.py` failed first, then passed; proof in `captures/npc-audit-pass42/round-20/`. Fix/tests commit `a1fa1931d`; origin/main `f50503dff` was merged keeping both sides in `70f074538`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.267s FAILED (failures=20)` (all 20 tests failed before the fix).
- Focused pass 42: `Ran 20 tests in 0.269s OK`.
- All NPC suite: `Ran 852 tests in 9.955s OK (skipped=12)`.
- Count mirror synced to 8578 tests (2 OK).
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for TalkBox, NpcTalk, People, TownFolk and DeepWell.
- Proof is Python source checks, not Studio Play.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28, pass 40, pass 41 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 43 started.
