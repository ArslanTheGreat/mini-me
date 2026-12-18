# NPC audit - pass 28 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 28 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27's guards and the NPC Studio Play fault fixes (`0a85ff126`) remain intact. No townsperson
outfit was changed to uniform black; that decision stays with the owner.

Pass 28 was free on newest main `3972a373f` (no NPC pass 28 doc, test or board claim; card look
pass 28 is separate). Claimed at 2026-12-18 16:20 CST. Pass 27 is closed and untouched. Fix and
test commit `78e58e0d1`.

## What pass 28 adds

Fresh round on the play-fault code paths of `0a85ff126` (R6 rig check, click/tap talk, HG_Cast
lookup, stale click prune) plus previously raw DeepWell remote/OnInvoke setup and TalkBox rule
and More button build.

| Round | File | New guard |
|---|---|---|
| 1 | People | `r6RigOk` calls in build and retry wrapped in pcall |
| 2 | People | R6 enum lookup in `r6RigOk` wrapped in pcall |
| 3 | People | all three `desc:Destroy()` calls wrapped in pcall |
| 4 | NpcTalk | `clickSpeak` `nameFor` wrapped in pcall, fallback `NpcTalk.PROMPT` |
| 5 | NpcTalk | `clickSpeak` `lastLineFor` wrapped in pcall |
| 6 | NpcTalk | `clickSpeak` previous speaker Parent and `HG_LastLine` lookup wrapped in pcall |
| 7 | NpcTalk | `clickSpeak` `model.Name` read before `linesFor` wrapped in pcall |
| 8 | NpcTalk | `MouseClick` handler wraps `clickSpeak(player, model)` in pcall |
| 9 | NpcTalk | `isCastNpc` `GetPlayerFromCharacter` lookup wrapped in pcall |
| 10 | NpcTalk | `NpcTalk.start` wraps `attachClick(model)` in pcall |
| 11 | NpcTalk | `NpcTalk.start` wraps `lastLineFor(model)` in pcall |
| 12 | NpcTalk | `NpcTalk.start` prunes stale `wiredClicks` detectors with guarded Parent read |
| 13 | DeepWell | `control.OnInvoke` assignment wrapped in pcall, control cleared on failure |
| 14 | DeepWell | GetState RemoteFunction create/name/attach wrapped in pcall |
| 15 | DeepWell | Pull RemoteFunction create/name/attach wrapped in pcall |
| 16 | DeepWell | Open RemoteEvent create/name/attach wrapped in pcall |
| 17 | DeepWell | Reveal RemoteEvent create/name/attach wrapped in pcall |
| 18 | DeepWell | Ready RemoteEvent create/name/attach wrapped in pcall and early `return nil` when any remote missing |
| 19 | TalkBox | WhoRule Frame create/style/attach wrapped in pcall |
| 20 | TalkBox | More TextButton create/style/attach wrapped in pcall, `more` cleared on failure |

## Rounds

## Round 01 - People.build guards the R6 rig check inside pcall

- **Fault / gap:** People.build called r6RigOk raw in the initial build and in the one R6 retry, so a throwing rig check could error the build instead of rejecting the rig.
- **Fix:** People.build wraps both r6RigOk calls inside pcall and treats a failed check as a bad rig.
- **Test:** `scripts/test/test_npc_pass28_round01.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-01/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - People r6RigOk guards the R6 enum lookup inside pcall

- **Fault / gap:** People.r6RigOk compared RigType with Enum.HumanoidRigType.R6 raw, so a failed enum lookup could error the check.
- **Fix:** People.r6RigOk reads Enum.HumanoidRigType.R6 inside pcall and rejects a non-matching rig only after the guarded read.
- **Test:** `scripts/test/test_npc_pass28_round02.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-02/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - People.build guards desc:Destroy calls inside pcall

- **Fault / gap:** People.build called desc:Destroy() raw in the failure, retry-failure and success paths, so a failed destroy could error the build.
- **Fix:** People.build wraps all three desc:Destroy() calls inside pcall.
- **Test:** `scripts/test/test_npc_pass28_round03.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-03/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - NpcTalk clickSpeak guards nameFor inside pcall

- **Fault / gap:** NpcTalk clickSpeak called nameFor(model) raw, so a mouse or tap talk could error before sending the talk box.
- **Fix:** NpcTalk clickSpeak wraps nameFor inside pcall and uses NpcTalk.PROMPT when the name read fails.
- **Test:** `scripts/test/test_npc_pass28_round04.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-04/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - NpcTalk clickSpeak guards lastLineFor inside pcall

- **Fault / gap:** NpcTalk clickSpeak called lastLineFor(model) raw, so a failed last-line setup could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps lastLineFor inside pcall and leaves said nil on failure.
- **Test:** `scripts/test/test_npc_pass28_round05.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-05/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk clickSpeak guards previous speaker lookups inside pcall

- **Fault / gap:** NpcTalk clickSpeak read previous.who.Parent and FindFirstChild(HG_LastLine) raw, so a destroyed or hostile previous speaker could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps the previous speaker Parent and child lookup inside pcall and keeps the previous-speaker skip guarded.
- **Test:** `scripts/test/test_npc_pass28_round06.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-06/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk clickSpeak guards model Name read before linesFor

- **Fault / gap:** NpcTalk clickSpeak read model.Name raw when calling linesFor, so a bad Name read could error the click talk.
- **Fix:** NpcTalk clickSpeak wraps model.Name inside pcall and falls back to NpcTalk.PROMPT before linesFor.
- **Test:** `scripts/test/test_npc_pass28_round07.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-07/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk MouseClick handler guards clickSpeak inside pcall

- **Fault / gap:** NpcTalk MouseClick handler called clickSpeak raw, so a click talk error could throw into event dispatch.
- **Fix:** NpcTalk MouseClick handler wraps clickSpeak(player, model) inside pcall.
- **Test:** `scripts/test/test_npc_pass28_round08.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-08/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - NpcTalk isCastNpc guards GetPlayerFromCharacter inside pcall

- **Fault / gap:** NpcTalk isCastNpc called Players:GetPlayerFromCharacter raw, so a failed player lookup could error cast talk setup.
- **Fix:** NpcTalk isCastNpc wraps GetPlayerFromCharacter inside pcall and rejects the cast model on failure.
- **Test:** `scripts/test/test_npc_pass28_round09.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-09/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk start guards attachClick call inside pcall

- **Fault / gap:** NpcTalk.start called attachClick(model) raw, so a failed click detector setup could error the model loop.
- **Fix:** NpcTalk.start wraps attachClick(model) inside pcall.
- **Test:** `scripts/test/test_npc_pass28_round10.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-10/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - NpcTalk start guards lastLineFor call inside pcall

- **Fault / gap:** NpcTalk.start called lastLineFor(model) raw in the model loop, so a failed last-line setup could error the loop.
- **Fix:** NpcTalk.start wraps lastLineFor(model) inside pcall next to the guarded attachClick call.
- **Test:** `scripts/test/test_npc_pass28_round11.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-11/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - NpcTalk start prunes stale wiredClicks detectors inside pcall

- **Fault / gap:** NpcTalk.start kept destroyed ClickDetectors in wiredClicks forever, so the click table grew stale after models were removed.
- **Fix:** NpcTalk.start prunes stale wiredClicks entries with a guarded Parent read, matching the wiredPrompts prune.
- **Test:** `scripts/test/test_npc_pass28_round12.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-12/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - DeepWell.start guards control OnInvoke assignment inside pcall

- **Fault / gap:** DeepWell.start wrote control.OnInvoke raw after guarded control creation, so a missing or bad control could error start.
- **Fix:** DeepWell.start wraps the control.OnInvoke assignment inside pcall and clears control on failure.
- **Test:** `scripts/test/test_npc_pass28_round13.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-13/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - DeepWell.start guards GetState remote creation inside pcall

- **Fault / gap:** DeepWell.start created, named and attached the GetState RemoteFunction raw, so a failed remote create could error start.
- **Fix:** DeepWell.start wraps GetState creation, naming and attachment inside pcall and sets it nil on failure.
- **Test:** `scripts/test/test_npc_pass28_round14.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-14/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - DeepWell.start guards Pull remote creation inside pcall

- **Fault / gap:** DeepWell.start created, named and attached the Pull RemoteFunction raw, so a failed remote create could error start.
- **Fix:** DeepWell.start wraps Pull creation, naming and attachment inside pcall and sets it nil on failure.
- **Test:** `scripts/test/test_npc_pass28_round15.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-15/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - DeepWell.start guards Open remote creation inside pcall

- **Fault / gap:** DeepWell.start created, named and attached the Open RemoteEvent raw, so a failed remote create could error start.
- **Fix:** DeepWell.start wraps Open creation, naming and attachment inside pcall and sets it nil on failure.
- **Test:** `scripts/test/test_npc_pass28_round16.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-16/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - DeepWell.start guards Reveal remote creation inside pcall

- **Fault / gap:** DeepWell.start created, named and attached the Reveal RemoteEvent raw, so a failed remote create could error start.
- **Fix:** DeepWell.start wraps Reveal creation, naming and attachment inside pcall and sets it nil on failure.
- **Test:** `scripts/test/test_npc_pass28_round17.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-17/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell.start guards Ready remote creation and bails on missing remote

- **Fault / gap:** DeepWell.start created, named and attached the Ready RemoteEvent raw and kept going when a remote was missing, so later handlers could index nil.
- **Fix:** DeepWell.start wraps Ready creation, naming and attachment inside pcall and stops start early with return nil if remotes or any remote is missing.
- **Test:** `scripts/test/test_npc_pass28_round18.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-18/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox.build guards the divider rule creation inside pcall

- **Fault / gap:** TalkBox.build created and styled the WhoRule Frame raw, so a failed rule build could error the talk box build.
- **Fix:** TalkBox.build wraps the WhoRule creation, styling and attachment inside pcall.
- **Test:** `scripts/test/test_npc_pass28_round19.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-19/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TalkBox.build guards the More button creation inside pcall

- **Fault / gap:** TalkBox.build created and styled the More TextButton raw, so a failed More build could error the talk box build.
- **Fix:** TalkBox.build wraps the More button creation, styling and attachment inside pcall and clears more on failure.
- **Test:** `scripts/test/test_npc_pass28_round20.py` failed first, then passed; proof in `captures/npc-audit-pass28/round-20/`. Fix/tests commit `78e58e0d1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks and limits

- Failing first: `Ran 20 tests in 0.016s`, `FAILED (failures=20)` (all 20 round tests failed before the fixes).
- Focused pass 28: `Ran 20 tests in 0.018s`, `OK`.
- All NPC suite: `python3 -m unittest discover -s scripts/test -t . -p 'test_npc*.py'` -> `Ran 572 tests in 0.393s`, `OK (skipped=172)`. All pass 1-27 tests and the 5 play-fault tests pass.
- Byte-identical BETA/map copies verified with `cmp`: People, NpcTalk, DeepWell, TalkBox. Guidance, TownFolk, CastRigs, TownDresser untouched this pass.
- `python3 scripts/proof_ledger.py --check` and `python3 scripts/queue_check.py` pass after close-out.
- No Luau binary on this cloud VM, so headless Luau specs skip; these rounds are Python source-check tests, not Studio Play proof.
- TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched.

## TahaLaptop Studio Play owed

- Pass 27 checklist in `docs/NPC-AUDIT-PASS27.md` and the five Play fault checks in `docs/NPC-PLAY-FAULT-FIXES.md` still need one real Play proof.
- Confirm no Output errors from the new guards during a fresh Play (talk click, talk prompt, DeepWell portal/remotes, TalkBox open/close).
- No NPC pass 29 started. No pass 29 unless briefed.
