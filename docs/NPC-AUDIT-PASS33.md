# NPC audit - pass 33 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 33 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27, 28, 29, 30, 31 and 32 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson
outfit was changed to uniform black; that decision stays with the owner.

Pass 33 was free on newest main `09a0525f8` (no NPC pass 33 doc, test or board claim). Claimed at
2026-12-18 16:57 CST. Pass 32 closed and untouched. Fix and test commit `c7025ce9c`.

## What pass 33 adds

| Round | File | New guard |
|---|---|---|
| 1 | DeepWell | buildPortal model creation and Name pcall |
| 2 | DeepWell | buildPortal rim Highlight pcall |
| 3 | DeepWell | buildPortal summon ProximityPrompt pcall |
| 4 | DeepWell | buildPortal pulse task.spawn pcall |
| 5 | DeepWell | buildPortal pulse colour writes pcall |
| 6 | DeepWell | buildGirl model Name write pcall |
| 7 | DeepWell | buildGirl attribute writes pcall |
| 8 | DeepWell | spawnGirls buildGirl call pcall |
| 9 | DeepWell | spawnGirls People.stand call pcall |
| 10 | TownFolk | findSpot farFromOccupied call pcall |
| 11 | TownFolk | pathClear farFromOccupied call pcall |
| 12 | TownFolk | cacheDoors name string.lower pcall |
| 13 | NpcTalk | linesFor name lower pcall |
| 14 | NpcTalk | trigger linesFor call pcall |
| 15 | People | stand untrack call pcall |
| 16 | People | sit People.stand call pcall |
| 17 | People | stand descendant scan pcall |
| 18 | People | stand place call pcall |
| 19 | TalkBox | build row cleanup branch pcall |
| 20 | DeepWell | cheer model Parent read pcall |

## Rounds

## Round 01 - DeepWell buildPortal guards portal model creation and name writes inside pcall

- **Fault / gap:** DeepWell buildPortal created and named the portal model raw, so a model or name error could error the portal build.
- **Fix:** DeepWell buildPortal wraps model creation and the model Name write inside pcall and returns nil when the model fails.
- **Test:** `scripts/test/test_npc_pass33_round01.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-01/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - DeepWell buildPortal guards rim Highlight inside pcall

- **Fault / gap:** DeepWell buildPortal created, styled and parented the rim Highlight raw, so a Highlight failure could error the portal build.
- **Fix:** DeepWell buildPortal wraps the rim Highlight create, style and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round02.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-02/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - DeepWell buildPortal guards summon ProximityPrompt inside pcall

- **Fault / gap:** DeepWell buildPortal created and styled the summon ProximityPrompt raw, so a prompt failure could error the portal build.
- **Fix:** DeepWell buildPortal wraps the summon prompt create and style inside pcall and keeps the prompt parent pcall.
- **Test:** `scripts/test/test_npc_pass33_round03.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-03/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - DeepWell buildPortal guards pulse task.spawn call inside pcall

- **Fault / gap:** DeepWell buildPortal called task.spawn for the pulse loop raw, so a spawn error could error the portal build.
- **Fix:** DeepWell buildPortal wraps the pulse task.spawn call inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round04.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-04/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - DeepWell buildPortal guards pulse colour writes inside pcall

- **Fault / gap:** DeepWell buildPortal wrote face, faceLight and beam Color raw in the pulse loop, so one failed write could stop the pulse.
- **Fix:** DeepWell buildPortal wraps the three pulse colour writes inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round05.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-05/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - DeepWell buildGirl guards model Name write inside pcall

- **Fault / gap:** DeepWell buildGirl wrote model.Name raw, so a name write error could error the girl build.
- **Fix:** DeepWell buildGirl wraps the Girl model Name write inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round06.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-06/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - DeepWell buildGirl guards girl attribute writes inside pcall

- **Fault / gap:** DeepWell buildGirl wrote four girl SetAttribute calls raw, so a write error could error the girl build.
- **Fix:** DeepWell buildGirl wraps the four girl attribute writes inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round07.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-07/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - DeepWell spawnGirls guards buildGirl call inside pcall

- **Fault / gap:** DeepWell spawnGirls called buildGirl(girl) raw, so a build error could stop the rest of the girls from spawning.
- **Fix:** DeepWell spawnGirls wraps the buildGirl call inside pcall and skips a failed girl.
- **Test:** `scripts/test/test_npc_pass33_round08.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-08/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - DeepWell spawnGirls guards People.stand call inside pcall

- **Fault / gap:** DeepWell spawnGirls called People.stand raw for each girl, so a stand error could stop the rest of the girls from spawning.
- **Fix:** DeepWell spawnGirls wraps the People.stand call inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round09.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-09/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - TownFolk.findSpot guards farFromOccupied call inside pcall

- **Fault / gap:** TownFolk.findSpot called farFromOccupied raw in the spot condition, so a distance check error could error findSpot.
- **Fix:** TownFolk.findSpot wraps the farFromOccupied call inside pcall and checks okFar and farOk.
- **Test:** `scripts/test/test_npc_pass33_round10.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-10/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - TownFolk.pathClear guards farFromOccupied call inside pcall

- **Fault / gap:** TownFolk.pathClear called farFromOccupied raw in the clear condition, so a distance check error could error pathClear.
- **Fix:** TownFolk.pathClear wraps the farFromOccupied call inside pcall and checks okFar and farOk.
- **Test:** `scripts/test/test_npc_pass33_round11.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-11/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - TownFolk.cacheDoors guards string.lower call inside pcall

- **Fault / gap:** TownFolk.cacheDoors lowered a door name raw after the string type check, so a lower error could stop the door scan.
- **Fix:** TownFolk.cacheDoors wraps string.lower(rawName) inside pcall and keeps the string type guard.
- **Test:** `scripts/test/test_npc_pass33_round12.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-12/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - NpcTalk.linesFor guards name lower conversion inside pcall

- **Fault / gap:** NpcTalk.linesFor lowered and stringified the name raw, so a bad name value could error line selection.
- **Fix:** NpcTalk.linesFor wraps the name lower conversion inside pcall and falls back to an empty string.
- **Test:** `scripts/test/test_npc_pass33_round13.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-13/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - NpcTalk trigger guards linesFor call inside pcall

- **Fault / gap:** NpcTalk prompt trigger called NpcTalk.linesFor(model.Name, model) raw, so a line lookup error could error the talk press.
- **Fix:** NpcTalk trigger wraps the linesFor call inside pcall and falls back to NpcTalk.DEFAULT lines.
- **Test:** `scripts/test/test_npc_pass33_round14.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-14/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - People.stand guards untrack call inside pcall

- **Fault / gap:** People.stand called untrack(model) raw before inserting the new stand entry, so an untrack error could error stand.
- **Fix:** People.stand wraps the untrack call inside pcall.
- **Test:** `scripts/test/test_npc_pass33_round15.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-15/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - People.sit guards People.stand call inside pcall

- **Fault / gap:** People.sit called People.stand(model, seat) raw, so a stand error could error sit.
- **Fix:** People.sit wraps the People.stand call inside pcall and returns nil on failure.
- **Test:** `scripts/test/test_npc_pass33_round16.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-16/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - People.stand guards descendant scan inside pcall

- **Fault / gap:** People.stand called model:GetDescendants() raw, so a scan error could error stand before the entry is tracked.
- **Fix:** People.stand wraps the descendant scan in pcall while keeping each inner IsA and CanCollide guard.
- **Test:** `scripts/test/test_npc_pass33_round17.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-17/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - People.stand guards place call inside pcall

- **Fault / gap:** People.stand called place(model, safeHome) raw, so a place error could error stand before tracking.
- **Fix:** People.stand wraps the place call inside pcall and keeps the line.
- **Test:** `scripts/test/test_npc_pass33_round18.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-18/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox.build guards row cleanup branch inside pcall

- **Fault / gap:** TalkBox.build cleared a failed row with rows[index] = nil raw, so a cleanup write error could error the build.
- **Fix:** TalkBox.build wraps the whole row cleanup branch inside pcall and keeps the legacy line.
- **Test:** `scripts/test/test_npc_pass33_round19.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-19/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell.cheer guards model Parent read inside pcall

- **Fault / gap:** DeepWell.cheer read model.Parent raw before the cheer attribute write, so a Parent read error could error cheer.
- **Fix:** DeepWell.cheer wraps the model Parent read inside pcall and returns early on failure, keeping the legacy parent check.
- **Test:** `scripts/test/test_npc_pass33_round20.py` failed first, then passed; proof in `captures/npc-audit-pass33/round-20/`. Fix/tests commit `c7025ce9c`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first: `Ran 20 tests in 0.053s FAILED (failures=20)`.
- Focused pass 33: `Ran 20 tests in 0.019s OK`.
- All NPC suite: `Ran 672 tests in 0.438s OK (skipped=172)`.
- `proof_ledger.py --check` and `queue_check.py` clean after close.
- BETA and map copies byte-identical with `cmp` for DeepWell, TownFolk, NpcTalk, People and TalkBox.
- No Luau binary on this VM, so headless Luau specs skip; proof is Python source checks.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched. TownFolk outfits untouched.

## Owed

- TahaLaptop Studio Play check for pass 27, pass 28 and the five play-fault checks in `docs/NPC-PLAY-FAULT-FIXES.md`.
- Owner decision on uniform black TownFolk outfits.

- No NPC pass 34 started.
