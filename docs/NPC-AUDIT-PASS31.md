# NPC audit - pass 31 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 31 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27, 28, 29 and 30 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson
outfit was changed to uniform black; that decision stays with the owner.

Pass 31 was free on newest main `87b38147d` (no NPC pass 31 doc, test or board claim). Claimed at
2026-12-18 16:40 CST. Pass 30 closed and untouched. Fix and test commit `a7890987f`.

## What pass 31 adds

| Round | File | New guard |
|---|---|---|
| 1 | TalkBox | tooLong utf8.len pcall |
| 2 | TalkBox | clipChars utf8.len pcall |
| 3 | NpcTalk | start wiredPrompts write pcall and disconnect on failure |
| 4 | People | HumanoidDescription creation pcall |
| 5 | People | description colour writes pcall |
| 6 | People | description scale writes pcall |
| 7 | People | description shirt and pants writes pcall |
| 8 | People | face lookup string.lower pcall |
| 9 | People | blinkEyes eyes table check |
| 10 | TownFolk | floorAt raycast params create and field writes pcall |
| 11 | TownFolk | clearAt overlap params create and field write pcall |
| 12 | DeepWell | addDust walletShards fallback reads pcall |
| 13 | DeepWell | addDust push and saveProfile pcalls |
| 14 | DeepWell | paidPull not-allowed walletShards read pcall |
| 15 | DeepWell | paidPull failed walletShards read pcall |
| 16 | DeepWell | pull balance walletShards read pcall |
| 17 | DeepWell | pull p.dust walletShards read pcall |
| 18 | DeepWell | pull push and saveProfile pcalls |
| 19 | DeepWell | control Seed walletShards read pcall |
| 20 | DeepWell | control Pull DeepWell.pull call pcall |

## Rounds

## Round 01 - TalkBox tooLong guards utf8.len inside pcall

- **Fault / gap:** TalkBox.tooLong called utf8.len(raw text) raw, so a malformed text value could error the length check.
- **Fix:** TalkBox.tooLong wraps utf8.len inside pcall and falls back to the byte length check.
- **Test:** `scripts/test/test_npc_pass31_round01.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-01/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox clipChars guards utf8.len inside pcall

- **Fault / gap:** TalkBox.clipChars called utf8.len(raw text) raw, so a malformed text value could error clipping.
- **Fix:** TalkBox.clipChars wraps utf8.len inside pcall and returns the text unchanged when counting fails.
- **Test:** `scripts/test/test_npc_pass31_round02.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-02/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - NpcTalk start guards wiredPrompts write and disconnects on failure

- **Fault / gap:** NpcTalk.start wrote wiredPrompts[prompt] = true raw after a connect, so a bad prompt key could error start or leave a live connection.
- **Fix:** NpcTalk.start wraps the wiredPrompts write inside pcall and disconnects the connection when the write fails.
- **Test:** `scripts/test/test_npc_pass31_round03.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-03/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - People.build guards HumanoidDescription creation inside pcall

- **Fault / gap:** People.build created Instance.new("HumanoidDescription") raw, so a failed description could error the build.
- **Fix:** People.build wraps HumanoidDescription creation inside pcall, warns on failure and returns nil.
- **Test:** `scripts/test/test_npc_pass31_round04.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-04/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - People.build guards desc colour writes inside pcall

- **Fault / gap:** People.build wrote the six HumanoidDescription colour fields raw, so a failed write could error the build.
- **Fix:** People.build wraps the six description colour writes inside pcall.
- **Test:** `scripts/test/test_npc_pass31_round05.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-05/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - People.build guards desc scale writes inside pcall

- **Fault / gap:** People.build wrote the description height, width, depth, head, body type, proportion and shirt graphic fields raw, so a failed write could error the build.
- **Fix:** People.build wraps the seven description scale writes inside pcall.
- **Test:** `scripts/test/test_npc_pass31_round06.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-06/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - People.build guards desc shirt and pants writes inside pcall

- **Fault / gap:** People.build wrote desc.Shirt and desc.Pants raw, so a failed write could error the build.
- **Fix:** People.build wraps the description shirt and pants writes inside pcall.
- **Test:** `scripts/test/test_npc_pass31_round07.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-07/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - People.build guards face lookup string.lower call inside pcall

- **Fault / gap:** People.build called string.lower(trimmed(cfg.face)) raw, so a failed face lookup could error the build.
- **Fix:** People.build wraps the face lookup inside pcall and falls back to an empty style.
- **Test:** `scripts/test/test_npc_pass31_round08.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-08/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - People.blinkEyes guards eyes table check

- **Fault / gap:** People.blinkEyes used #eyes raw after a nil check, so a non-table eyes value could error the blink path.
- **Fix:** People.blinkEyes checks type(eyes) == "table" before the length check.
- **Test:** `scripts/test/test_npc_pass31_round09.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-09/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - TownFolk.floorAt guards raycast params create and field writes inside pcall

- **Fault / gap:** TownFolk.floorAt created RaycastParams and wrote its fields raw, so a failed params setup could error the floor lookup.
- **Fix:** TownFolk.floorAt wraps params creation inside pcall, returns nil on failure and wraps the field writes inside pcall.
- **Test:** `scripts/test/test_npc_pass31_round10.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-10/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - TownFolk.clearAt guards overlap params create and field write inside pcall

- **Fault / gap:** TownFolk.clearAt created OverlapParams and wrote FilterDescendantsInstances raw, so a failed params setup could error clearance.
- **Fix:** TownFolk.clearAt wraps params creation and the field write inside pcall and fails closed.
- **Test:** `scripts/test/test_npc_pass31_round11.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-11/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - DeepWell.addDust guards walletShards fallback calls inside pcall

- **Fault / gap:** DeepWell.addDust returned walletShards(player) raw on invalid and non-positive amounts, so a wallet read error could error addDust.
- **Fix:** DeepWell.addDust wraps both walletShards fallback reads inside pcall and falls back to 0.
- **Test:** `scripts/test/test_npc_pass31_round12.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-12/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - DeepWell.addDust guards push and saveProfile calls inside pcall

- **Fault / gap:** DeepWell.addDust called push(player) and saveProfile(player) raw after balance, so a failed call could error addDust.
- **Fix:** DeepWell.addDust wraps push and saveProfile inside pcall.
- **Test:** `scripts/test/test_npc_pass31_round13.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-13/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - DeepWell.paidPull guards not-allowed walletShards call inside pcall

- **Fault / gap:** DeepWell.paidPull read walletShards(player) raw in the not-allowed result, so a wallet read error could error paidPull.
- **Fix:** DeepWell.paidPull wraps the walletShards read inside pcall and falls back to 0.
- **Test:** `scripts/test/test_npc_pass31_round14.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-14/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - DeepWell.paidPull guards failed walletShards call inside pcall

- **Fault / gap:** DeepWell.paidPull read walletShards(player) raw in the failed-pull result, so a wallet read error could mask the failure.
- **Fix:** DeepWell.paidPull wraps the walletShards read inside pcall and falls back to 0.
- **Test:** `scripts/test/test_npc_pass31_round15.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-15/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - DeepWell.pull guards balance walletShards read inside pcall

- **Fault / gap:** DeepWell.pull read walletShards(player) raw for the balance check, so a wallet read error could abort the pull.
- **Fix:** DeepWell.pull wraps the balance walletShards read inside pcall and falls back to 0.
- **Test:** `scripts/test/test_npc_pass31_round16.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-16/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.pull guards p.dust walletShards write inside pcall

- **Fault / gap:** DeepWell.pull wrote p.dust = walletShards(player) raw after the spend, so a wallet read error could error a paid pull.
- **Fix:** DeepWell.pull wraps the walletShards read inside pcall and keeps p.dust when the read fails.
- **Test:** `scripts/test/test_npc_pass31_round17.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-17/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.pull guards push and saveProfile calls inside pcall

- **Fault / gap:** DeepWell.pull called push(player) and saveProfile(player) raw after the roll, so a failed call could error a paid pull.
- **Fix:** DeepWell.pull wraps push and saveProfile inside pcall.
- **Test:** `scripts/test/test_npc_pass31_round18.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-18/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell control Seed guards walletShards return inside pcall

- **Fault / gap:** DeepWell control Seed returned tostring(walletShards(seedWho)) raw, so a wallet read error could error the control invoke.
- **Fix:** DeepWell control Seed wraps walletShards inside pcall and returns "0" on failure.
- **Test:** `scripts/test/test_npc_pass31_round19.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-19/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell control Pull guards DeepWell.pull call inside pcall

- **Fault / gap:** DeepWell control Pull called DeepWell.pull(who) raw, so a pull error could error the control invoke.
- **Fix:** DeepWell control Pull wraps DeepWell.pull inside pcall and returns a failed result table on error.
- **Test:** `scripts/test/test_npc_pass31_round20.py` failed first, then passed; proof in `captures/npc-audit-pass31/round-20/`. Fix/tests commit `a7890987f`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks and limits

- Failing first: `Ran 20 tests in 0.044s`, `FAILED (failures=20)` (all 20 round tests failed before fixes).
- Focused pass 31: `Ran 20 tests in 0.012s`, `OK`.
- All NPC suite: `python3 -m unittest discover -s scripts/test -t . -p 'test_npc*.py'` -> `Ran 632 tests in 0.636s`, `OK (skipped=172)`. All pass 1-30 tests and the Play fault tests pass.
- Byte-identical BETA/map copies verified with `cmp`: TalkBox, NpcTalk, People, TownFolk, DeepWell. Guidance, CastRigs, TownDresser untouched this pass.
- `python3 scripts/proof_ledger.py --check` and `python3 scripts/queue_check.py` pass after close-out.
- No Luau binary on this cloud VM, so headless Luau specs skip; these rounds are Python source-check tests, not Studio Play proof.
- TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched.

## TahaLaptop Studio Play owed

- Pass 27 checklist in `docs/NPC-AUDIT-PASS27.md`, pass 28 checklist and the five Play fault checks in `docs/NPC-PLAY-FAULT-FIXES.md` still need one real Play proof.
- Confirm no Output errors from the new guards during a fresh Play (talk open/close and click, People build, DeepWell load/save/pull/portal, TownFolk placement).
- No NPC pass 32 started. No pass 32 unless briefed.
