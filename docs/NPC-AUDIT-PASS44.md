# NPC audit - pass 44 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 44 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 43 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 43 was closed on main at `546711b88`. No NPC pass 44 artifacts existed on origin/main `29bb826c5`. origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`. Count mirror synced to 8714. Fix and test commit `7639ff21e`.

## What pass 44 adds

| Round | File | New guard |
|---|---|---|
| 1 | TalkBox | the cut period suffix inside pcall |
| 2 | TalkBox | the clipped name word boundary inside pcall |
| 3 | TalkBox | the restored walk speed store inside pcall |
| 4 | TalkBox | the bound connection store inside pcall |
| 5 | NpcTalk | the clip period suffix inside pcall |
| 6 | NpcTalk | the made marker adoption inside pcall |
| 7 | NpcTalk | the detector fallback clear inside pcall |
| 8 | NpcTalk | the cast baked prompt adoption inside pcall |
| 9 | People | the attentive idle sway zero inside pcall |
| 10 | People | the local look vector fallback clear inside pcall |
| 11 | People | the idle walk phase step inside pcall |
| 12 | People | the waypoint index advance inside pcall |
| 13 | TownFolk | the ring offset position math inside pcall |
| 14 | TownFolk | the path sample fraction math inside pcall |
| 15 | TownFolk | the path segment delta and length math inside pcall |
| 16 | TownFolk | the look delta math inside pcall |
| 17 | DeepWell | the last dust total store inside pcall |
| 18 | DeepWell | the running weight addition inside pcall |
| 19 | DeepWell | the pull and pity counter increments inside pcall |
| 20 | DeepWell | finalizing the pull result inside pcall |

## Rounds

## Round 01 - TalkBox.short guards the cut period suffix inside pcall

- **Fault / gap:** TalkBox.short appended a period to a clipped word raw, so a failed concatenation could error formatting a talk line.
- **Fix:** TalkBox.short wraps the cut period suffix inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round01.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-01/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox.shortName guards the clipped name word boundary inside pcall

- **Fault / gap:** TalkBox.shortName applied the clipped name word boundary raw, so a failed clip trim could error formatting a name.
- **Fix:** TalkBox.shortName wraps the clipped name word boundary inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round02.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-02/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox.giveWalkBack guards the restored walk speed store inside pcall

- **Fault / gap:** TalkBox.giveWalkBack stored the restored WalkSpeed raw, so a failed store could error restoring player walk speed.
- **Fix:** TalkBox.giveWalkBack wraps the restored walk speed store inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round03.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-03/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox.bindRemote guards the bound connection store inside pcall

- **Fault / gap:** TalkBox.bindRemote stored the new bound connection raw, so a failed store could error binding the talk remote.
- **Fix:** TalkBox.bindRemote wraps the bound connection store inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round04.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-04/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - NpcTalk.clipLine guards the clip period suffix inside pcall

- **Fault / gap:** NpcTalk.clipLine appended a period to a clipped line raw, so a failed concatenation could error clipping a talk line.
- **Fix:** NpcTalk.clipLine wraps the clip period suffix inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round05.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-05/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk.lastLineFor guards the made marker adoption inside pcall

- **Fault / gap:** NpcTalk.lastLineFor adopted the made last-line StringValue raw, so a failed store could error reading the last line.
- **Fix:** NpcTalk.lastLineFor wraps the made marker adoption inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round06.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-06/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk.attachClick guards the detector fallback clear inside pcall

- **Fault / gap:** NpcTalk.attachClick cleared the failed click detector raw, so a failed clear could error click setup.
- **Fix:** NpcTalk.attachClick wraps the detector fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round07.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-07/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk.start guards the cast baked prompt adoption inside pcall

- **Fault / gap:** NpcTalk.start adopted the cast model baked prompt raw, so a failed store could error prompt setup.
- **Fix:** NpcTalk.start wraps the cast baked prompt adoption inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round08.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-08/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - People.animateIdle guards the attentive idle sway zero inside pcall

- **Fault / gap:** People.animateIdle zeroed the attentive idle sway raw, so a failed store could error idle animation.
- **Fix:** People.animateIdle wraps the attentive idle sway zero inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round09.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-09/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.animateIdle guards the local look vector fallback clear inside pcall

- **Fault / gap:** People.animateIdle cleared the failed local look vector raw, so a failed clear could error idle animation.
- **Fix:** People.animateIdle wraps the local look vector fallback clear inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round10.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-10/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.animateWalk guards the idle walk phase step inside pcall

- **Fault / gap:** People.animateWalk stepped the idle walk phase raw, so a failed phase update could error walk animation.
- **Fix:** People.animateWalk wraps the idle walk phase step inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round11.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-11/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People walker guards the waypoint index advance inside pcall

- **Fault / gap:** People walker loop advanced the waypoint index raw with modulo math, so a failed update could error walker movement.
- **Fix:** People walker wraps the waypoint index advance inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round12.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-12/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.findSpot guards the ring offset position math inside pcall

- **Fault / gap:** TownFolk.findSpot computed each ring offset position with raw addition, so a failed math call could error spot selection.
- **Fix:** TownFolk.findSpot wraps the ring offset position math inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round13.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-13/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.pathSamples guards the path sample fraction math inside pcall

- **Fault / gap:** TownFolk.pathSamples divided each path sample fraction raw, so a failed math call could error walk path sampling.
- **Fix:** TownFolk.pathSamples wraps the path sample fraction math inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round14.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-14/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.pathSamples guards the path segment delta and length math inside pcall

- **Fault / gap:** TownFolk.pathSamples computed each path segment delta and length with raw math, so a failed math call could error walk path sampling.
- **Fix:** TownFolk.pathSamples wraps the path segment delta and length math inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round15.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-15/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the look delta math inside pcall

- **Fault / gap:** TownFolk.start computed the look delta from the spot with raw subtraction, so a failed math call could error TownFolk placement.
- **Fix:** TownFolk.start wraps the look delta math inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round16.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-16/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.push guards the last dust total store inside pcall

- **Fault / gap:** DeepWell.push stored the current last dust total raw, so a failed store could error well progress updates.
- **Fix:** DeepWell.push wraps the last dust total store inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round17.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-17/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.rollRank guards the running weight addition inside pcall

- **Fault / gap:** DeepWell.rollRank added each rank weight to the running total raw, so a failed addition could error rank selection.
- **Fix:** DeepWell.rollRank wraps the running weight addition inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round18.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-18/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.rollOnce guards the pull and pity counter increments inside pcall

- **Fault / gap:** DeepWell.rollOnce incremented the pull and pity counters raw, so a failed increment could error the well roll.
- **Fix:** DeepWell.rollOnce wraps the pull and pity counter increments inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round19.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-19/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.pull guards finalizing the pull result inside pcall

- **Fault / gap:** DeepWell.pull set the result ok flag and dust total raw, so a failed store could error the pull response.
- **Fix:** DeepWell.pull wraps finalizing the pull result inside pcall.
- **Test:** `scripts/test/test_npc_pass44_round20.py` failed first, then passed; proof in `captures/npc-audit-pass44/round-20/`. Fix/tests commit `7639ff21e`; origin/main `29bb826c5` was merged keeping both sides in `6f3027065`, then origin/main `2b9f3a063` (card audit pass 42 close-out) was merged keeping both sides in `d361c9a02`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.282s FAILED (failures=20)` (all 20 tests failed before the fix).
- Focused pass 44: `Ran 20 tests in 0.272s OK`.
- All NPC suite: `Ran 892 tests in 10.020s OK (skipped=12)`.
- Count mirror synced to 8714 tests (2 OK).
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for TalkBox, NpcTalk, People, TownFolk and DeepWell.
- Proof is Python source checks, not Studio Play.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28, pass 40, pass 41, pass 42, pass 43 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 45 started.
