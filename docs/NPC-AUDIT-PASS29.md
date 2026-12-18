# NPC audit - pass 29 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 29 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 and 28 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson
outfit was changed to uniform black; that decision stays with the owner.

Pass 29 was free on newest main `f0be058de` (no NPC pass 29 doc, test or board claim). Claimed at
2026-12-18 16:20 CST. Pass 28 closed and untouched. Fix and test commit `6cce3f1a6`.

## What pass 29 adds

| Round | File | New guard |
|---|---|---|
| 1 | TalkBox | talk ScreenGui create/name/style wrapped in pcall |
| 2 | TalkBox | talk box Frame create/name/style wrapped in pcall |
| 3 | TalkBox | CloseButton.make and close ZIndex wrapped in pcall |
| 4 | TalkBox | per-line short(lines[index]) wrapped in pcall |
| 5 | TalkBox | shortName(name) wrapped in pcall |
| 6 | TalkBox | panelOpen() check in watch wrapped in pcall |
| 7 | People | arm and head colour writes wrapped in pcall |
| 8 | People | torso colour writes wrapped in pcall |
| 9 | People | leg colour writes wrapped in pcall |
| 10 | People | faceOn call wrapped in pcall |
| 11 | People | humanoid MaxHealth/Health/BreakJointsOnDeath writes wrapped in pcall |
| 12 | People | humanoid DisplayName and display distances wrapped in pcall |
| 13 | People | five humanoid SetStateEnabled calls wrapped in pcall |
| 14 | NpcTalk | nameFor raw model.Name compare wrapped in pcall |
| 15 | NpcTalk | lastLineFor detached StringValue fallback wrapped in pcall |
| 16 | DeepWell | getState.OnServerInvoke assignment wrapped in pcall |
| 17 | DeepWell | pull.OnServerInvoke assignment wrapped in pcall |
| 18 | DeepWell | task.spawn(load, player) inside pcall |
| 19 | DeepWell | PlayerAdded open:FireClient send wrapped in pcall |
| 20 | DeepWell | spawnGirls() call wrapped in pcall |

## Rounds

## Round 01 - TalkBox build guards talk screen creation inside pcall

- **Fault / gap:** TalkBox.build created and styled the ScreenGui raw, so a failed screen build could error the talk box build.
- **Fix:** TalkBox.build wraps ScreenGui creation, name and style inside pcall and clears screen on failure.
- **Test:** `scripts/test/test_npc_pass29_round01.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-01/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox build guards talk box creation inside pcall

- **Fault / gap:** TalkBox.build created and styled the talk Frame raw, so a failed box build could error the talk box build.
- **Fix:** TalkBox.build wraps Frame creation, name and style inside pcall and clears box on failure.
- **Test:** `scripts/test/test_npc_pass29_round02.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-02/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox build guards CloseButton.make inside pcall

- **Fault / gap:** TalkBox.build called CloseButton.make(box) and wrote close.ZIndex raw, so a failed close-button build could error the talk box build.
- **Fix:** TalkBox.build wraps CloseButton.make and the close ZIndex write inside pcall and clears close on failure.
- **Test:** `scripts/test/test_npc_pass29_round03.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-03/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox say guards short line call inside pcall

- **Fault / gap:** TalkBox.say called short(lines[index]) raw per line, so a failed short call could error the talk box display.
- **Fix:** TalkBox.say wraps short(lines[index]) inside pcall and skips a failed line.
- **Test:** `scripts/test/test_npc_pass29_round04.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-04/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - TalkBox say guards shortName call inside pcall

- **Fault / gap:** TalkBox.say called shortName(name) raw, so a failed short-name call could error the talk box display.
- **Fix:** TalkBox.say wraps shortName(name) inside pcall and falls back to an empty shown name.
- **Test:** `scripts/test/test_npc_pass29_round05.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-05/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - TalkBox watch guards panelOpen call inside pcall

- **Fault / gap:** TalkBox.watch called panelOpen() raw, so a failed panel check could error the watch loop.
- **Fix:** TalkBox.watch wraps panelOpen() inside pcall and only hides when the guarded result is true.
- **Test:** `scripts/test/test_npc_pass29_round06.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-06/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - People build guards arm and head colour writes inside pcall

- **Fault / gap:** People.build wrote arm and head Color and Material raw, so a failed part write could error the build.
- **Fix:** People.build wraps arm and head colour writes inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round07.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-07/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - People build guards torso colour writes inside pcall

- **Fault / gap:** People.build wrote torso Color and Material raw, so a failed part write could error the build.
- **Fix:** People.build wraps torso colour writes inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round08.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-08/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - People build guards leg colour writes inside pcall

- **Fault / gap:** People.build wrote leg Color and Material raw, so a failed part write could error the build.
- **Fix:** People.build wraps leg colour writes inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round09.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-09/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People build guards faceOn call inside pcall

- **Fault / gap:** People.build called faceOn raw, so a failed face build could error the build.
- **Fix:** People.build wraps the faceOn call inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round10.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-10/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People build guards humanoid health writes inside pcall

- **Fault / gap:** People.build wrote humanoid MaxHealth, Health and BreakJointsOnDeath raw, so a failed write could error the build.
- **Fix:** People.build wraps the three humanoid health setup writes inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round11.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-11/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People build guards humanoid display writes inside pcall

- **Fault / gap:** People.build wrote humanoid DisplayName and display distances raw, so a failed write could error the build.
- **Fix:** People.build wraps the humanoid display setup writes inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round12.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-12/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People build guards humanoid state enables inside pcall

- **Fault / gap:** People.build called five humanoid SetStateEnabled calls raw, so a failed call could error the build.
- **Fix:** People.build wraps the five humanoid SetStateEnabled calls inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round13.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-13/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - NpcTalk nameFor guards raw model Name compare inside pcall

- **Fault / gap:** NpcTalk.nameFor compared DisplayName with model.Name raw, so a failed Name read could error the name lookup.
- **Fix:** NpcTalk.nameFor wraps the model.Name read inside pcall and keeps the shown display name when the read fails.
- **Test:** `scripts/test/test_npc_pass29_round14.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-14/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - NpcTalk lastLineFor guards detached fallback inside pcall

- **Fault / gap:** NpcTalk.lastLineFor created the detached fallback StringValue raw, so a failed fallback could error the talk setup.
- **Fix:** NpcTalk.lastLineFor wraps the detached fallback StringValue creation inside pcall and returns nil on failure.
- **Test:** `scripts/test/test_npc_pass29_round15.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-15/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - DeepWell start guards GetState invoker assignment inside pcall

- **Fault / gap:** DeepWell.start assigned getState.OnServerInvoke raw, so a missing GetState remote could error start.
- **Fix:** DeepWell.start wraps the GetState invoker assignment inside pcall and warns on failure.
- **Test:** `scripts/test/test_npc_pass29_round16.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-16/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell start guards Pull invoker assignment inside pcall

- **Fault / gap:** DeepWell.start assigned pull.OnServerInvoke raw, so a missing Pull remote could error start.
- **Fix:** DeepWell.start wraps the Pull invoker assignment inside pcall and warns on failure.
- **Test:** `scripts/test/test_npc_pass29_round17.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-17/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell start guards task.spawn load inside pcall

- **Fault / gap:** DeepWell.start called task.spawn(load, player) raw for each existing player, so a failed spawn could error start.
- **Fix:** DeepWell.start wraps task.spawn(load, player) inside pcall for each player.
- **Test:** `scripts/test/test_npc_pass29_round18.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-18/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell start guards PlayerAdded open send inside pcall

- **Fault / gap:** DeepWell PlayerAdded callback called open:FireClient raw, so a failed open send could error the join callback.
- **Fix:** DeepWell PlayerAdded callback keeps load(player) and wraps open:FireClient inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round19.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-19/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell start guards spawnGirls call inside pcall

- **Fault / gap:** DeepWell.start called spawnGirls() raw, so a failed girl spawn could error start after remotes and players were wired.
- **Fix:** DeepWell.start wraps spawnGirls() inside pcall.
- **Test:** `scripts/test/test_npc_pass29_round20.py` failed first, then passed; proof in `captures/npc-audit-pass29/round-20/`. Fix/tests commit `6cce3f1a6`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks and limits

- Failing first: `Ran 20 tests in 0.026s`, `FAILED (failures=20)` (all 20 round tests failed before fixes).
- Focused pass 29: `Ran 20 tests in 0.030s`, `OK`.
- All NPC suite: `python3 -m unittest discover -s scripts/test -t . -p 'test_npc*.py'` -> `Ran 592 tests in 0.617s`, `OK (skipped=172)`. All pass 1-28 tests and the 5 play-fault tests pass.
- Byte-identical BETA/map copies verified with `cmp`: TalkBox, People, NpcTalk, DeepWell. Guidance, TownFolk, CastRigs, TownDresser untouched this pass.
- `python3 scripts/proof_ledger.py --check` and `python3 scripts/queue_check.py` pass after close-out.
- No Luau binary on this cloud VM, so headless Luau specs skip; these rounds are Python source-check tests, not Studio Play proof.
- TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched.

## TahaLaptop Studio Play owed

- Pass 27 checklist in `docs/NPC-AUDIT-PASS27.md`, pass 28 checklist and the five Play fault checks in `docs/NPC-PLAY-FAULT-FIXES.md` still need one real Play proof.
- Confirm no Output errors from the new guards during a fresh Play (TalkBox open/close, talk click and prompt, People build, DeepWell portal/remotes/spawn).
- No NPC pass 30 started. No pass 30 unless briefed.
