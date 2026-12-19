# NPC audit - pass 40 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 40 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 39 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 39 was closed on main at `e95035b16`. Origin/main had moved to `42d37a232` (pickaxe feel pass 72 and Lost Meridian round 18) with no NPC pass 40 artifacts, so pass 40 was free. Origin/main `42d37a232` was merged keeping both sides in `cd8d46946`; count mirror synced to 8523. Fix and test commit `0c5bb4f5f`. Origin/main moved again to `582196af9` (SAVE-LOCK take by Buffy round 19) during close-out and was merged keeping both sides in `524e5e95b`; origin round 19 lock entries stay intact. Origin/main moved again to `e60d7cbd1` (card redesign pass 41 close-out) during close-out and was merged keeping both sides in `5b5219003`; origin card pass 41 entries stay intact.

## What pass 40 adds

| Round | File | New guard |
|---|---|---|
| 1 | TalkBox | the clip offset read inside pcall |
| 2 | TalkBox | the text collapse inside pcall |
| 3 | TalkBox | the punctuation cleanup inside pcall |
| 4 | TalkBox | the clipped name trim inside pcall |
| 5 | NpcTalk | the whitespace trims inside pcall |
| 6 | NpcTalk | the cut punctuation cleanup inside pcall |
| 7 | NpcTalk | the label cleanup inside pcall |
| 8 | NpcTalk | the seen line mark inside pcall |
| 9 | People | the line slash cleanup inside pcall |
| 10 | People | the seen line mark inside pcall |
| 11 | People | the idle tracked insert inside pcall |
| 12 | People | the walker tracked insert inside pcall |
| 13 | TownFolk | the sample count floor inside pcall |
| 14 | TownFolk | the sample count floor inside pcall |
| 15 | TownFolk | the loop path table init inside pcall |
| 16 | TownFolk | the built folk counter increment inside pcall |
| 17 | DeepWell | the collection part insert inside pcall |
| 18 | DeepWell | the owned count store inside pcall |
| 19 | DeepWell | the busy lock set inside pcall |
| 20 | DeepWell | the profile store inside pcall |

## Rounds

## Round 01 - TalkBox.clipChars guards the clip offset read inside pcall

- **Fault / gap:** TalkBox.clipChars read utf8.offset raw to clip long text, so a failed offset read could error clipping a talk line.
- **Fix:** TalkBox.clipChars wraps the clip offset read inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round01.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-01/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox.short guards the text collapse inside pcall

- **Fault / gap:** TalkBox.short collapsed whitespace with a raw string.gsub, so a failed text cleanup could error formatting a talk line.
- **Fix:** TalkBox.short wraps the text collapse inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round02.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-02/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox.short guards the punctuation cleanup inside pcall

- **Fault / gap:** TalkBox.short stripped trailing punctuation with a raw string.gsub, so a failed cleanup could error formatting a talk line.
- **Fix:** TalkBox.short wraps the punctuation cleanup inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round03.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-03/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox.shortName guards the clipped name trim inside pcall

- **Fault / gap:** TalkBox.shortName trimmed clipped names with a raw string.gsub, so a failed trim could error formatting a speaker name.
- **Fix:** TalkBox.shortName wraps the clipped name trim inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round04.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-04/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - NpcTalk.trim guards the whitespace trims inside pcall

- **Fault / gap:** NpcTalk.trim trimmed leading and trailing spaces with raw string.gsub calls, so a failed trim could error normalizing talk text.
- **Fix:** NpcTalk.trim wraps the whitespace trims inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round05.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-05/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk.clipLine guards the cut punctuation cleanup inside pcall

- **Fault / gap:** NpcTalk.clipLine stripped trailing punctuation from clipped lines with a raw string.gsub, so a failed cleanup could error line clipping.
- **Fix:** NpcTalk.clipLine wraps the cut punctuation cleanup inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round06.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-06/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk.nameFor guards the label cleanup inside pcall

- **Fault / gap:** NpcTalk.nameFor cleaned speaker labels with raw string.gsub calls, so a failed cleanup could error naming a person.
- **Fix:** NpcTalk.nameFor wraps the label cleanup inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round07.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-07/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk.customLinesFor guards the seen line mark inside pcall

- **Fault / gap:** NpcTalk.customLinesFor marked each seen custom line raw, so a failed table write could error parsing person lines.
- **Fix:** NpcTalk.customLinesFor wraps the seen line mark inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round08.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-08/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - People.build guards the line slash cleanup inside pcall

- **Fault / gap:** People.build replaced slashes in person lines with a raw string.gsub, so a failed cleanup could error building a person.
- **Fix:** People.build wraps the line slash cleanup inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round09.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-09/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People.build guards the seen line mark inside pcall

- **Fault / gap:** People.build marked each seen person line raw, so a failed table write could error building a person.
- **Fix:** People.build wraps the seen line mark inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round10.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-10/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People.stand guards the idle tracked insert inside pcall

- **Fault / gap:** People.stand inserted each idle person into tracked raw, so a failed table insert could error standing a person.
- **Fix:** People.stand wraps the idle tracked insert inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round11.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-11/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.walkLoop guards the walker tracked insert inside pcall

- **Fault / gap:** People.walkLoop inserted each walker into tracked raw, so a failed table insert could error starting a walk loop.
- **Fix:** People.walkLoop wraps the walker tracked insert inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round12.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-12/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.pathSamples guards the sample count floor inside pcall

- **Fault / gap:** TownFolk.pathSamples floored the sample count with a raw math.max call, so a failed count cleanup could error sampling a path.
- **Fix:** TownFolk.pathSamples wraps the sample count floor inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round13.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-13/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.pathClear guards the sample count floor inside pcall

- **Fault / gap:** TownFolk.pathClear floored the sample count with a raw math.max call, so a failed count cleanup could error checking path clearance.
- **Fix:** TownFolk.pathClear wraps the sample count floor inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round14.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-14/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.start guards the loop path table init inside pcall

- **Fault / gap:** TownFolk.start created the loop path table raw, so a failed table init could error building a walker loop.
- **Fix:** TownFolk.start wraps the loop path table init inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round15.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-15/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.start guards the built folk counter increment inside pcall

- **Fault / gap:** TownFolk.start incremented the built folk counter raw, so a failed counter update could error building the town folk.
- **Fix:** TownFolk.start wraps the built folk counter increment inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round16.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-16/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.push guards the collection part insert inside pcall

- **Fault / gap:** DeepWell.push inserted each collection part into parts raw, so a failed table insert could error pushing well state.
- **Fix:** DeepWell.push wraps the collection part insert inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round17.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-17/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.rollOnce guards the owned count store inside pcall

- **Fault / gap:** DeepWell.rollOnce stored the new owned count raw, so a failed collection write could error resolving a pull.
- **Fix:** DeepWell.rollOnce wraps the owned count store inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round18.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-18/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell.beginPaidPull guards the busy lock set inside pcall

- **Fault / gap:** DeepWell.beginPaidPull set the per-player busy lock raw, so a failed lock write could error starting a paid pull.
- **Fix:** DeepWell.beginPaidPull wraps the busy lock set inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round19.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-19/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.load guards the profile store inside pcall

- **Fault / gap:** DeepWell.load stored the loaded profile raw, so a failed profile write could error loading a player.
- **Fix:** DeepWell.load wraps the profile store inside pcall.
- **Test:** `scripts/test/test_npc_pass40_round20.py` failed first, then passed; proof in `captures/npc-audit-pass40/round-20/`. Fix/tests commit `0c5bb4f5f`; merged origin/main `42d37a232` keeping both sides in `cd8d46946`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.354s FAILED (failures=20)` (all 20 tests failed before the fix).
- Focused pass 40: `Ran 20 tests in 0.351s OK`.
- All NPC suite after merge: `Ran 812 tests in 10.402s OK (skipped=12)`.
- Count mirror synced to 8523 tests (2 OK).
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for TalkBox, NpcTalk, People, TownFolk and DeepWell.
- Proof is Python source checks, not Studio Play.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28, pass 39 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 41 started.
