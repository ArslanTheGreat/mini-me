# NPC audit - pass 35 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 35 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 34 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 35 was free on newest main `30a0a22b3` (no NPC pass 35 doc, test or board claim). Claimed 2026-12-18 17:08 CST. Pass 34 closed and untouched. Fix and test commit `4737f3189`.

## What pass 35 adds

| Round | File | New guard |
|---|---|---|
| 1 | DeepWell | pulse delayed light task pcall |
| 2 | DeepWell | pulse delayed ring task pcall |
| 3 | DeepWell | start portal summary print pcall |
| 4 | DeepWell | load failed warn pcall |
| 5 | TownFolk | start spot report print pcall |
| 6 | TownFolk | start final summary print pcall |
| 7 | TownFolk | start spot Vector3 creation pcall |
| 8 | TownFolk | pathSamples sample point pcall |
| 9 | NpcTalk | clickSpeak last press write pcall |
| 10 | NpcTalk | clickSpeak linesFor call pcall |
| 11 | NpcTalk | trigger previous press time read pcall |
| 12 | NpcTalk | start dressed count write pcall |
| 13 | People | stand rigOf and eyesOf pcalls |
| 14 | People | walkLoop rigOf and eyesOf pcalls |
| 15 | People | build area trim call pcall |
| 16 | People | build accent and hair colour checks pcall |
| 17 | TalkBox | say place call pcall |
| 18 | TalkBox | watch timeout hide call pcall |
| 19 | TalkBox | watch humanoid change hide call pcall |
| 20 | People | walkLoop speed tonumber call pcall |

## Rounds

## Round 01 - DeepWell.pulse guards delayed light restore task inside pcall

- **Fault / gap:** DeepWell.pulse called task.delay for the light restore raw, so a delay error could error the pulse.
- **Fix:** DeepWell.pulse wraps the delayed light restore task.delay call inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round01.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-01/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - DeepWell.pulse guards delayed ring restore task inside pcall

- **Fault / gap:** DeepWell.pulse called task.delay for each ring restore raw, so a delay error could error the pulse.
- **Fix:** DeepWell.pulse wraps the delayed ring restore task.delay call inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round02.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-02/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - DeepWell.start guards portal summary print inside pcall

- **Fault / gap:** DeepWell.start printed its portal summary raw, so a print error could error startup after setup.
- **Fix:** DeepWell.start wraps the portal summary print inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round03.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-03/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - DeepWell.start guards load failed warn inside pcall

- **Fault / gap:** DeepWell load warned about a failed load raw, so a warn error could stop the load path.
- **Fix:** DeepWell load wraps the load failed warn inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round04.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-04/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - TownFolk.start guards spot report print inside pcall

- **Fault / gap:** TownFolk.start printed each spot report raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps the spot report print inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round05.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-05/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - TownFolk.start guards final summary print inside pcall

- **Fault / gap:** TownFolk.start printed the final build summary raw, so a print error could error startup after the work.
- **Fix:** TownFolk.start wraps the final summary print inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round06.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-06/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - TownFolk.start guards spot Vector3 creation inside pcall

- **Fault / gap:** TownFolk.start built the spot Vector3 with floorY addition raw, so a bad floor value could stop placing people.
- **Fix:** TownFolk.start wraps the spot Vector3 creation inside pcall and skips a failed spot.
- **Test:** `scripts/test/test_npc_pass35_round07.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-07/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - TownFolk.pathSamples guards sample point creation inside pcall

- **Fault / gap:** TownFolk.pathSamples built each sample Vector3 raw, so a bad arithmetic value could error path sampling.
- **Fix:** TownFolk.pathSamples wraps each sample Vector3 creation inside pcall and inserts only a valid sample.
- **Test:** `scripts/test/test_npc_pass35_round08.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-08/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - NpcTalk clickSpeak guards last press write inside pcall

- **Fault / gap:** NpcTalk clickSpeak wrote last[player] raw, so a table write error could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps the last press write inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round09.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-09/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk clickSpeak guards linesFor call inside pcall

- **Fault / gap:** NpcTalk clickSpeak called linesFor raw, so a line lookup error could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps the linesFor call inside pcall and falls back to NpcTalk.DEFAULT lines.
- **Test:** `scripts/test/test_npc_pass35_round10.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-10/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - NpcTalk trigger guards previous press time read inside pcall

- **Fault / gap:** NpcTalk prompt trigger read previous.at raw, so a bad stored press table could error the talk press.
- **Fix:** NpcTalk trigger wraps the previous press time read inside pcall and falls back to nil.
- **Test:** `scripts/test/test_npc_pass35_round11.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-11/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - NpcTalk.start guards dressed count write inside pcall

- **Fault / gap:** NpcTalk.start wrote NpcTalk.dressed raw, so a module write error could error startup after the work.
- **Fix:** NpcTalk.start wraps the dressed count write inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round12.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-12/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People.stand guards rigOf and eyesOf calls inside pcall

- **Fault / gap:** People.stand called rigOf(model) and eyesOf(model) raw when building the entry, so a lookup error could error stand.
- **Fix:** People.stand wraps rigOf and eyesOf inside pcall and uses nil on failure.
- **Test:** `scripts/test/test_npc_pass35_round13.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-13/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - People.walkLoop guards rigOf and eyesOf calls inside pcall

- **Fault / gap:** People.walkLoop called rigOf(model) and eyesOf(model) raw when building the entry, so a lookup error could error walkLoop.
- **Fix:** People.walkLoop wraps rigOf and eyesOf inside pcall and uses nil on failure.
- **Test:** `scripts/test/test_npc_pass35_round14.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-14/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People.build guards area trim call inside pcall

- **Fault / gap:** People.build called trimmed(cfg.area) raw after the string type check, so a trim error could error the build.
- **Fix:** People.build wraps the area trim call inside pcall and keeps the area fallback.
- **Test:** `scripts/test/test_npc_pass35_round15.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-15/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - People.build guards accent and hair colour checks inside pcall

- **Fault / gap:** People.build called validColour on accent and hair raw, so a bad colour value could error the build.
- **Fix:** People.build wraps the accent and hair colour checks and clears on error.
- **Test:** `scripts/test/test_npc_pass35_round16.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-16/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TalkBox.say guards place call inside pcall

- **Fault / gap:** TalkBox.say called place() raw after filling rows, so a layout error could error the talk display.
- **Fix:** TalkBox.say wraps the place call inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round17.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-17/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TalkBox.watch guards timeout hide call inside pcall

- **Fault / gap:** TalkBox.watch called TalkBox.hide() raw on the idle timeout, so a hide error could error the watch loop.
- **Fix:** TalkBox.watch wraps the timeout hide call inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round18.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-18/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox.watch guards humanoid change hide call inside pcall

- **Fault / gap:** TalkBox.watch called TalkBox.hide() raw when the humanoid changed, so a hide error could error the watch loop.
- **Fix:** TalkBox.watch wraps the humanoid change hide call inside pcall.
- **Test:** `scripts/test/test_npc_pass35_round19.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-19/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - People.walkLoop guards speed tonumber call inside pcall

- **Fault / gap:** People.walkLoop called tonumber(speed) raw, so a bad speed value could error the walker setup.
- **Fix:** People.walkLoop wraps the speed tonumber call inside pcall and falls back to the safe walk speed.
- **Test:** `scripts/test/test_npc_pass35_round20.py` failed first, then passed; proof in `captures/npc-audit-pass35/round-20/`. Fix/tests commit `4737f3189`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.015s FAILED (failures=17, errors=3)` (all 20 tests failed before the fix).
- Focused pass 35: `Ran 20 tests in 0.032s OK`.
- All NPC suite: `Ran 712 tests in 0.806s OK (skipped=172)`.
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for DeepWell, TownFolk, NpcTalk, People and TalkBox.
- No Luau binary on this VM, so headless Luau specs skip; proof is Python source checks.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 36 started.
