# NPC audit - pass 32 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 32 keeps R6 only, joint `C0` only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27, 28, 29, 30 and 31 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson
outfit was changed to uniform black; that decision stays with the owner.

Pass 32 was free on newest main `ded9d48aa` (no NPC pass 32 doc, test or board claim). Claimed at
2026-12-18 16:43 CST. Pass 31 closed and untouched. Fix and test commit `7088b1fd1`.

## What pass 32 adds

| Round | File | New guard |
|---|---|---|
| 1 | DeepWell | state walletShards read pcall |
| 2 | DeepWell | pullMany balance walletShards read pcall |
| 3 | DeepWell | pullMany p.dust walletShards read pcall |
| 4 | DeepWell | pullMany push call pcall |
| 5 | DeepWell | pullMany saveProfile call pcall |
| 6 | DeepWell | pullMany rollOnce loop call pcall |
| 7 | DeepWell | part helper Part creation pcall |
| 8 | DeepWell | part helper property writes and parent pcall |
| 9 | DeepWell | buildPortal face CastShadow and PointLight pcall |
| 10 | DeepWell | buildPortal beam CastShadow and PointLight pcall |
| 11 | DeepWell | buildPortal sign SurfaceGui pcall |
| 12 | DeepWell | buildPortal sign TextLabel pcall |
| 13 | TownFolk | findSpot clearAt call pcall |
| 14 | TownFolk | findSpot clearOfDoors call pcall |
| 15 | TownFolk | pathClear clearAt call pcall |
| 16 | TownFolk | pathClear clearOfDoors call pcall |
| 17 | NpcTalk | customLinesFor string.gmatch pcall |
| 18 | NpcTalk | clickSpeak last[player] write pcall |
| 19 | TalkBox | hide giveWalkBack call pcall |
| 20 | People | build idText trim pcall |

## Rounds

## Round 01 - DeepWell.state guards walletShards read inside pcall

- **Fault / gap:** DeepWell.state returned walletShards(player) raw, so a wallet read error could error state.
- **Fix:** DeepWell.state wraps the walletShards read inside pcall and keeps p.dust on failure.
- **Test:** `scripts/test/test_npc_pass32_round01.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-01/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - DeepWell.pullMany guards balance walletShards read inside pcall

- **Fault / gap:** DeepWell.pullMany read the balance with walletShards(player) raw, so a wallet read error could abort a bulk pull.
- **Fix:** DeepWell.pullMany wraps the balance read inside pcall and falls back to 0.
- **Test:** `scripts/test/test_npc_pass32_round02.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-02/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - DeepWell.pullMany guards p.dust walletShards write inside pcall

- **Fault / gap:** DeepWell.pullMany wrote p.dust = walletShards(player) raw, so a wallet read error could error a paid bulk pull.
- **Fix:** DeepWell.pullMany wraps the walletShards read inside pcall and keeps p.dust on failure.
- **Test:** `scripts/test/test_npc_pass32_round03.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-03/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - DeepWell.pullMany guards push call inside pcall

- **Fault / gap:** DeepWell.pullMany called push(player) raw after the rolls, so a failed push could error a bulk pull.
- **Fix:** DeepWell.pullMany wraps push(player) inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round04.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-04/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - DeepWell.pullMany guards saveProfile call inside pcall

- **Fault / gap:** DeepWell.pullMany called saveProfile(player) raw after the rolls, so a failed save could error a bulk pull.
- **Fix:** DeepWell.pullMany wraps saveProfile(player) inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round05.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-05/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - DeepWell.pullMany guards rollOnce loop call inside pcall

- **Fault / gap:** DeepWell.pullMany called rollOnce(player) raw inside the ten-roll loop, so one failed roll could error the bulk pull.
- **Fix:** DeepWell.pullMany wraps each rollOnce call in pcall and inserts only a table result.
- **Test:** `scripts/test/test_npc_pass32_round06.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-06/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - DeepWell part helper guards Part creation inside pcall

- **Fault / gap:** DeepWell part helper created Instance.new("Part") raw, so a failed part creation could error the portal build.
- **Fix:** DeepWell part helper wraps Part creation inside pcall and returns nil on failure.
- **Test:** `scripts/test/test_npc_pass32_round07.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-07/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - DeepWell part helper guards property writes and parent inside pcall

- **Fault / gap:** DeepWell part helper wrote all part properties, extras and parent raw, so a failed write could error the portal build.
- **Fix:** DeepWell part helper wraps its property writes, extras and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round08.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-08/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - DeepWell buildPortal guards face PointLight inside pcall

- **Fault / gap:** DeepWell buildPortal created and styled the face PointLight raw, so a failed light setup could error the portal build.
- **Fix:** DeepWell buildPortal wraps face CastShadow and face PointLight creation, style and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round09.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-09/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - DeepWell buildPortal guards beam PointLight inside pcall

- **Fault / gap:** DeepWell buildPortal created and styled the beam PointLight raw, so a failed light setup could error the portal build.
- **Fix:** DeepWell buildPortal wraps beam CastShadow and beam PointLight creation, style and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round10.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-10/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - DeepWell buildPortal guards sign SurfaceGui inside pcall

- **Fault / gap:** DeepWell buildPortal created and attached the sign SurfaceGui raw, so a failed GUI could error the portal build.
- **Fix:** DeepWell buildPortal wraps sign SurfaceGui creation, style and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round11.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-11/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - DeepWell buildPortal guards sign TextLabel inside pcall

- **Fault / gap:** DeepWell buildPortal created and styled the sign TextLabel raw, so a failed label could error the portal build.
- **Fix:** DeepWell buildPortal wraps sign TextLabel creation, style and parent inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round12.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-12/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - TownFolk.findSpot guards clearAt call inside pcall

- **Fault / gap:** TownFolk.findSpot called clearAt raw in the spot condition, so a clearance error could error finding a spot.
- **Fix:** TownFolk.findSpot wraps the clearAt call inside pcall and rejects the spot on failure.
- **Test:** `scripts/test/test_npc_pass32_round13.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-13/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk.findSpot guards clearOfDoors call inside pcall

- **Fault / gap:** TownFolk.findSpot called clearOfDoors raw in the spot condition, so a doorway error could error finding a spot.
- **Fix:** TownFolk.findSpot wraps the clearOfDoors call inside pcall and rejects the spot on failure.
- **Test:** `scripts/test/test_npc_pass32_round14.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-14/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk.pathClear guards clearAt call inside pcall

- **Fault / gap:** TownFolk.pathClear called clearAt raw per sample, so a clearance error could error path validation.
- **Fix:** TownFolk.pathClear wraps the clearAt call inside pcall and rejects the path on failure.
- **Test:** `scripts/test/test_npc_pass32_round15.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-15/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk.pathClear guards clearOfDoors call inside pcall

- **Fault / gap:** TownFolk.pathClear called clearOfDoors raw per sample, so a doorway error could error path validation.
- **Fix:** TownFolk.pathClear wraps the clearOfDoors call inside pcall and rejects the path on failure.
- **Test:** `scripts/test/test_npc_pass32_round16.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-16/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - NpcTalk.customLinesFor guards string.gmatch inside pcall

- **Fault / gap:** NpcTalk.customLinesFor called string.gmatch(raw) raw, so a malformed line string could error the custom line split.
- **Fix:** NpcTalk.customLinesFor wraps string.gmatch inside pcall and returns nil on failure.
- **Test:** `scripts/test/test_npc_pass32_round17.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-17/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - NpcTalk clickSpeak guards last[player] write inside pcall

- **Fault / gap:** NpcTalk clickSpeak wrote last[player] raw, so a failed last-press table write could error the talk path.
- **Fix:** NpcTalk clickSpeak wraps the last[player] write inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round18.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-18/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - TalkBox.hide guards giveWalkBack call inside pcall

- **Fault / gap:** TalkBox.hide called giveWalkBack raw, so a walk restore error could skip the rest of hide.
- **Fix:** TalkBox.hide wraps giveWalkBack inside pcall.
- **Test:** `scripts/test/test_npc_pass32_round19.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-19/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - People.build guards idText trim inside pcall

- **Fault / gap:** People.build called trimmed(cfg.id) raw, so a malformed id value could error the build before the id check.
- **Fix:** People.build wraps the id trim inside pcall and falls back to an empty id.
- **Test:** `scripts/test/test_npc_pass32_round20.py` failed first, then passed; proof in `captures/npc-audit-pass32/round-20/`. Fix/tests commit `7088b1fd1`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks and limits

- Failing first: `Ran 20 tests in 0.013s`, `FAILED (failures=20)` (all 20 round tests failed before fixes).
- Focused pass 32: `Ran 20 tests in 0.017s`, `OK`.
- All NPC suite: `python3 -m unittest discover -s scripts/test -t . -p 'test_npc*.py'` -> `Ran 652 tests in 0.418s`, `OK (skipped=172)`. All pass 1-31 tests and the Play fault tests pass.
- Byte-identical BETA/map copies verified with `cmp`: DeepWell, TownFolk, NpcTalk, TalkBox, People. Guidance, CastRigs, TownDresser untouched this pass.
- `python3 scripts/proof_ledger.py --check` and `python3 scripts/queue_check.py` pass after close-out.
- No Luau binary on this cloud VM, so headless Luau specs skip; these rounds are Python source-check tests, not Studio Play proof.
- TEST ONLY, 0 Studio Play frames; no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, movement and mine files untouched.

## TahaLaptop Studio Play owed

- Pass 27 checklist in `docs/NPC-AUDIT-PASS27.md`, pass 28 checklist and the five Play fault checks in `docs/NPC-PLAY-FAULT-FIXES.md` still need one real Play proof.
- Confirm no Output errors from the new guards during a fresh Play (talk open/close and click, People build, DeepWell load/save/pull/portal, TownFolk placement).
- No NPC pass 33 started. No pass 33 unless briefed.
