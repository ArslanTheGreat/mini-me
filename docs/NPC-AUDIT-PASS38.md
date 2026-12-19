# NPC audit - pass 38 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 38 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 37 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. Origin NPC pass 37 (`ec4db2531`, doc `docs/NPC-AUDIT-PASS37.md`) was closed while this cycle ran; it stays untouched. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 37 was free on newest main `c5e69d42d` when claimed at 2026-12-18 17:14 CST. While this cycle ran, origin closed NPC audit pass 37. To never overwrite a closed pass, this cycle renumbered to pass 38 in `19b85044b` and merged origin main keeping both sides. Pass 38 was free on newest main `9ded509aa` (no NPC pass 38 doc, test or board claim). Claimed 2026-12-18 17:28 CST. Fix and test commit `bb489eb91`; renumber commit `19b85044b`.

## What pass 38 adds

| Round | File | New guard |
|---|---|---|
| 1 | DeepWell | rollOnce duplicate refund warn pcall |
| 2 | DeepWell | paidPull pull failed warn pcall |
| 3 | DeepWell | paidPull endPaidPull call pcall |
| 4 | TownFolk | start no floor under loop start print pcall |
| 5 | TownFolk | start no floor prints pcall |
| 6 | NpcTalk | trigger previous press read pcall |
| 7 | NpcTalk | trigger now clock read pcall |
| 8 | NpcTalk | trigger second press last clear pcall |
| 9 | NpcTalk | nameFor attr trim pcall |
| 10 | NpcTalk | nameFor displayName trim pcall |
| 11 | NpcTalk | nameFor final label trim pcall |
| 12 | People | walkLoop zero-length segment warn pcall |
| 13 | People | build first malformed cfg warn pcall |
| 14 | People | build second malformed cfg warn pcall |
| 15 | People | walkLoop waypoint reached print pcall |
| 16 | TalkBox | say empty lines hide call pcall |
| 17 | TalkBox | say empty shown hide call pcall |
| 18 | TalkBox | startup PlayerGui wait pcall |
| 19 | TalkBox | stopWalk humanoid call pcall |
| 20 | TalkBox | giveWalkBack humanoid call pcall |

## Rounds

## Round 01 - DeepWell.rollOnce guards duplicate refund warn inside pcall

- **Fault / gap:** DeepWell.rollOnce warned about a duplicate refund failure raw, so a warn error could error the pull.
- **Fix:** DeepWell.rollOnce wraps the duplicate refund failed warn inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round01.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-01/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - DeepWell.paidPull guards pull failed warn inside pcall

- **Fault / gap:** DeepWell.paidPull warned about a failed pull raw, so a warn error could error the failed-pull path.
- **Fix:** DeepWell.paidPull wraps the pull failed warn inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round02.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-02/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - DeepWell.paidPull guards endPaidPull call inside pcall

- **Fault / gap:** DeepWell.paidPull called endPaidPull raw after a pull, so an end-call error could error the paid pull.
- **Fix:** DeepWell.paidPull wraps the endPaidPull call inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round03.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-03/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TownFolk.start guards no floor under loop start print inside pcall

- **Fault / gap:** TownFolk.start printed the no floor under loop start skip raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps that skip print inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round04.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-04/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - TownFolk.start guards no floor prints inside pcall

- **Fault / gap:** TownFolk.start printed both no floor skip messages raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps both no floor prints inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round05.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-05/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk trigger guards previous press read inside pcall

- **Fault / gap:** NpcTalk prompt trigger read last[player] raw, so a bad stored press entry could error the talk press.
- **Fix:** NpcTalk trigger wraps the previous press read inside pcall and falls back to nil.
- **Test:** `scripts/test/test_npc_pass38_round06.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-06/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk trigger guards now clock read inside pcall

- **Fault / gap:** NpcTalk prompt trigger read os.clock() raw, so a clock error could error the talk press.
- **Fix:** NpcTalk trigger wraps the now clock read inside pcall and falls back to 0.
- **Test:** `scripts/test/test_npc_pass38_round07.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-07/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk trigger guards second press last clear inside pcall

- **Fault / gap:** NpcTalk prompt trigger cleared last[player] raw on the second press, so a table write error could error the close.
- **Fix:** NpcTalk trigger wraps the last clear inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round08.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-08/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - NpcTalk nameFor guards attr trim call inside pcall

- **Fault / gap:** NpcTalk.nameFor called trim(attr) raw for the PersonName label, so a bad attr could error the name lookup.
- **Fix:** NpcTalk.nameFor wraps the attr trim call inside pcall and skips an empty result.
- **Test:** `scripts/test/test_npc_pass38_round09.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-09/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk nameFor guards displayName trim call inside pcall

- **Fault / gap:** NpcTalk.nameFor called trim(displayName) raw for the Humanoid label, so a bad display name could error the name lookup.
- **Fix:** NpcTalk.nameFor wraps the displayName trim call inside pcall and falls back to an empty string.
- **Test:** `scripts/test/test_npc_pass38_round10.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-10/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - NpcTalk nameFor guards final label trim call inside pcall

- **Fault / gap:** NpcTalk.nameFor called trim(label) raw before the prompt fallback, so a trim error could error the name lookup.
- **Fix:** NpcTalk.nameFor wraps the final label trim call inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round11.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-11/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.walkLoop guards zero-length segment warn inside pcall

- **Fault / gap:** People.walkLoop warned about a zero-length waypoint segment raw, so a warn error could error the walker setup.
- **Fix:** People.walkLoop wraps that warn inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round12.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-12/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People.build guards first malformed cfg warn inside pcall

- **Fault / gap:** People.build warned about a non-table cfg or non-string id raw, so a warn error could error the build.
- **Fix:** People.build wraps the first malformed cfg warn inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round13.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-13/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - People.build guards second malformed cfg warn inside pcall

- **Fault / gap:** People.build warned about an empty trimmed id raw, so a warn error could error the build.
- **Fix:** People.build wraps the second malformed cfg warn inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round14.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-14/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People.walkLoop guards waypoint reached print inside pcall

- **Fault / gap:** People.walkLoop printed each waypoint reached message raw, so a print error could error the walk watch.
- **Fix:** People.walkLoop wraps the waypoint reached print inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round15.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-15/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TalkBox.say guards empty lines hide call inside pcall

- **Fault / gap:** TalkBox.say called TalkBox.hide() raw when lines were empty, so a hide error could error the talk display.
- **Fix:** TalkBox.say wraps the empty lines hide call inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round16.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-16/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TalkBox.say guards empty shown hide call inside pcall

- **Fault / gap:** TalkBox.say called TalkBox.hide() raw when no line was shown, so a hide error could error the talk display.
- **Fix:** TalkBox.say wraps the empty shown hide call inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round17.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-17/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TalkBox startup guards PlayerGui wait inside pcall

- **Fault / gap:** TalkBox startup called player:WaitForChild for PlayerGui raw, so a GUI wait error could stop the client module.
- **Fix:** TalkBox startup wraps the PlayerGui wait inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round18.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-18/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox.stopWalk guards humanoid call inside pcall

- **Fault / gap:** TalkBox.stopWalk called humanoid() raw, so a humanoid lookup error could error the say setup.
- **Fix:** TalkBox.stopWalk wraps the humanoid call inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round19.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-19/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TalkBox.giveWalkBack guards humanoid call inside pcall

- **Fault / gap:** TalkBox.giveWalkBack called humanoid() raw, so a humanoid lookup error could error the hide restore.
- **Fix:** TalkBox.giveWalkBack wraps the humanoid call inside pcall.
- **Test:** `scripts/test/test_npc_pass38_round20.py` failed first, then passed; proof in `captures/npc-audit-pass38/round-20/`. Fix/tests commit `bb489eb91`; renumbered to pass 38 in `19b85044b`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.015s FAILED (failures=20)` (all 20 tests failed before the fix).
- Focused pass 38: `Ran 20 tests in 0.014s OK`.
- All NPC suite: `Ran 772 tests in 0.580s OK (skipped=172)`.
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for DeepWell, TownFolk, NpcTalk, People and TalkBox.
- No Luau binary on this VM, so headless Luau specs skip; proof is Python source checks.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.
- No NPC pass 39 started.
