# NPC audit - pass 36 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 36 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 35 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 36 was free on newest main `b39e6ced9` (no NPC pass 36 doc, test or board claim). Claimed 2026-12-18 17:13 CST. Pass 35 closed and untouched. Fix and test commit `80abd4384`.

## What pass 36 adds

| Round | File | New guard |
|---|---|---|
| 1 | DeepWell | start remote setup warn pcall |
| 2 | DeepWell | pulse bump calls pcall |
| 3 | DeepWell | pulse bumpLight calls pcall |
| 4 | DeepWell | load collection scan pcall |
| 5 | TownFolk | start no solid ground loop print pcall |
| 6 | TownFolk | start walk path blocked print pcall |
| 7 | TownFolk | start no clear spot prints pcall |
| 8 | TownFolk | start loop summary print pcall |
| 9 | NpcTalk | clickSpeak previousAt read pcall |
| 10 | NpcTalk | clickSpeak second press last clear pcall |
| 11 | NpcTalk | clickSpeak now clock read pcall |
| 12 | NpcTalk | clickSpeak previous press read pcall |
| 13 | People | build skin colour check pcall |
| 14 | People | build shirt and trousers colour checks pcall |
| 15 | People | walkLoop path point creation pcall |
| 16 | People | walkLoop identical first-gap warn pcall |
| 17 | TalkBox | say stopWalk call pcall |
| 18 | TalkBox | watch panel open hide call pcall |
| 19 | TalkBox | startup bindRemote call pcall |
| 20 | TalkBox | startup HG_TalkAt attribute write pcall |

## Rounds

## Round 01 - DeepWell.start guards remote setup warn inside pcall

- **Fault / gap:** DeepWell.start warned about failed remote setup raw, so a warn error could stop the start path.
- **Fix:** DeepWell.start wraps the remote setup failed warn inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round01.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-01/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - DeepWell.pulse guards bump calls inside pcall

- **Fault / gap:** DeepWell.pulse called bump for the portal face and beam raw, so a bump error could error the pulse.
- **Fix:** DeepWell.pulse wraps the face and beam bump calls inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round02.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-02/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - DeepWell.pulse guards bumpLight calls inside pcall

- **Fault / gap:** DeepWell.pulse called bumpLight for the face and beam raw, so a light pulse error could error the pulse.
- **Fix:** DeepWell.pulse wraps the face and beam bumpLight calls inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round03.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-03/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - DeepWell load guards collection scan inside pcall

- **Fault / gap:** DeepWell load scanned DeepWell.GIRLS in the collection cleanup raw, so a bad entry could error the load.
- **Fix:** DeepWell load wraps the collection cleanup scan inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round04.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-04/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - TownFolk.start guards no solid ground loop print inside pcall

- **Fault / gap:** TownFolk.start printed the no solid ground loop skip raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps that skip print inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round05.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-05/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - TownFolk.start guards walk path blocked print inside pcall

- **Fault / gap:** TownFolk.start printed the walk path blocked skip raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps the walk path blocked print inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round06.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-06/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - TownFolk.start guards no clear spot prints inside pcall

- **Fault / gap:** TownFolk.start printed the no clear spot skip raw in both branches, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps both no clear spot prints inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round07.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-07/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - TownFolk.start guards loop summary print inside pcall

- **Fault / gap:** TownFolk.start printed the loop summary raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps the loop summary print inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round08.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-08/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - NpcTalk clickSpeak guards previousAt read inside pcall

- **Fault / gap:** NpcTalk clickSpeak read previous.at raw, so a bad stored press table could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps the previous press time read inside pcall and falls back to nil.
- **Test:** `scripts/test/test_npc_pass36_round09.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-09/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk clickSpeak guards second press last clear inside pcall

- **Fault / gap:** NpcTalk clickSpeak cleared last[player] raw on the second press, so a table write error could error the close.
- **Fix:** NpcTalk clickSpeak wraps the last clear inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round10.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-10/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - NpcTalk clickSpeak guards now clock read inside pcall

- **Fault / gap:** NpcTalk clickSpeak read os.clock() raw, so a clock error could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps the now clock read inside pcall and falls back to 0.
- **Test:** `scripts/test/test_npc_pass36_round11.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-11/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - NpcTalk clickSpeak guards previous press read inside pcall

- **Fault / gap:** NpcTalk clickSpeak read last[player] raw, so a bad stored press entry could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps the previous press read inside pcall and falls back to nil.
- **Test:** `scripts/test/test_npc_pass36_round12.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-12/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People.build guards skin colour check inside pcall

- **Fault / gap:** People.build called validColour(skin) raw, so a bad colour value could error the build.
- **Fix:** People.build wraps the skin colour check inside pcall and uses the area fallback on error.
- **Test:** `scripts/test/test_npc_pass36_round13.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-13/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - People.build guards shirt and trousers colour checks inside pcall

- **Fault / gap:** People.build called validColour on shirt and trousers raw, so a bad colour value could error the build.
- **Fix:** People.build wraps the shirt and trousers colour checks inside pcall and uses the area fallbacks on error.
- **Test:** `scripts/test/test_npc_pass36_round14.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-14/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People.walkLoop guards path point creation inside pcall

- **Fault / gap:** People.walkLoop built each Vector3 path point raw, so a bad waypoint value could error the walker setup.
- **Fix:** People.walkLoop wraps each path point creation inside pcall and inserts only a valid point.
- **Test:** `scripts/test/test_npc_pass36_round15.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-15/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - People.walkLoop guards identical first-gap warn inside pcall

- **Fault / gap:** People.walkLoop warned about identical first two waypoints raw, so a warn error could error the walker setup.
- **Fix:** People.walkLoop wraps that warn inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round16.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-16/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TalkBox.say guards stopWalk call inside pcall

- **Fault / gap:** TalkBox.say called stopWalk() raw, so a stop error could error the talk display.
- **Fix:** TalkBox.say wraps the stopWalk call inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round17.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-17/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TalkBox.watch guards panel open hide call inside pcall

- **Fault / gap:** TalkBox.watch called TalkBox.hide() raw when the panel was open, so a hide error could error the watch loop.
- **Fix:** TalkBox.watch wraps the panel open hide call inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round18.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-18/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox startup guards bindRemote call inside pcall

- **Fault / gap:** TalkBox startup called bindRemote(remote) raw, so a bind error could error the client start.
- **Fix:** TalkBox startup wraps the bindRemote call inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round19.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-19/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TalkBox startup guards HG_TalkAt attribute write inside pcall

- **Fault / gap:** TalkBox startup wrote the HG_TalkAt attribute raw, so an attribute error could error the client start.
- **Fix:** TalkBox startup wraps the HG_TalkAt attribute write inside pcall.
- **Test:** `scripts/test/test_npc_pass36_round20.py` failed first, then passed; proof in `captures/npc-audit-pass36/round-20/`. Fix/tests commit `80abd4384`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.011s FAILED (failures=20)` (all 20 tests failed before the fix).
- Focused pass 36: `Ran 20 tests OK`.
- All NPC suite: `Ran 732 tests OK (skipped=172)`.
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for DeepWell, TownFolk, NpcTalk, People and TalkBox.
- No Luau binary on this VM, so headless Luau specs skip; proof is Python source checks.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 37 started.
