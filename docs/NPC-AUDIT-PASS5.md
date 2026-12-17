# NPC audit - pass 5 on the v794 baseline (2026-12-17, BUCK)

**Status: CLOSED ON THE REPO SIDE - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 5 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - area tag whitespace trimmed

- **Fault / gap:** People.build stored raw area whitespace, so "  forge  " became PersonArea "  forge  " and blank area stayed blank instead of town. Fix: trimmed helper and areaName fallback to town.
- **Test:** `scripts/test/test_npc_pass5_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - area default face style

- **Fault / gap:** People.build defaulted every missing face to round, so forge folk did not get narrow faces and street folk did not get bright faces. Fix: AREA_FACE picks the area default and faceOn receives the resolved style.
- **Test:** `scripts/test/test_npc_pass5_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - unknown face style falls back to area

- **Fault / gap:** People.build stored any non-empty face text, so an unknown or upper-case style became PersonFace and faceOn silently used round. Fix: FACE_STYLES validates lower-case styles and falls back to the area default.
- **Test:** `scripts/test/test_npc_pass5_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - Deep Well girl area tag

- **Fault / gap:** DeepWell.buildGirl never passed an area to People.build, so both Deep Well girls were tagged town. Fix: buildGirl passes area = deepwell.
- **Test:** `scripts/test/test_npc_pass5_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - area fallback outfit colours

- **Fault / gap:** People.build used the same blue shirt and grey trousers when cfg.shirt or cfg.trousers was missing, so area outfits did not vary. Fix: AREA_SHIRT and AREA_TROUSERS palettes fill missing colours while explicit colours still win.
- **Test:** `scripts/test/test_npc_pass5_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - double blink every other cycle

- **Fault / gap:** blinkEyes used a 4.2 second cycle with one blink, so NPCs blinked at one steady beat. Fix: an 8.8 second cycle keeps the 4.06 blink and adds a shorter second blink at 8.7.
- **Test:** `scripts/test/test_npc_pass5_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - idle sway goes still near a player

- **Fault / gap:** idle NPCs kept swaying their hips even when a same-level player stood close, so they looked distracted. Fix: animateIdle sets attentive and zeroes the sway within 12 studs on the same level.
- **Test:** `scripts/test/test_npc_pass5_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - walk head bob scales with speed

- **Fault / gap:** walkers had the same fixed head bob at every speed. Fix: the neck bob multiplies by a speed factor clamped from 0.8 to 1.2.
- **Test:** `scripts/test/test_npc_pass5_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - head scan range varies by area

- **Fault / gap:** every idle NPC scanned with the same 0.28 head turn. Fix: stand reads PersonArea into scanScale (street 1.3, plaza/town 1, shop/well/deepwell 0.8, forge 0.6) and animateIdle scales the scan.
- **Test:** `scripts/test/test_npc_pass5_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - walk shoulders roll with the stride

- **Fault / gap:** walkers swung arms only on X, with no shoulder roll. Fix: the shoulders add a small opposite Z roll around their C0 while walking.
- **Test:** `scripts/test/test_npc_pass5_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - door clearance scales with door size

- **Fault / gap:** clearOfDoors used a fixed 4.5 stud radius, so wide doorways could still be blocked by a person. Fix: the radius grows with the larger door size while keeping at least 4.5 studs.
- **Test:** `scripts/test/test_npc_pass5_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - fallback ring fills the 7.5 gap

- **Fault / gap:** findSpot jumped from 5 stud offsets to 10 stud offsets, so a blocked spot could jump far away or fail. Fix: the fallback ring adds axis and diagonal offsets at 7.5 studs before the 10 stud ring.
- **Test:** `scripts/test/test_npc_pass5_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - walk loops refuse tiny segments

- **Fault / gap:** People.walkLoop only refused segments under 0.01 studs, so two waypoints 0.2 studs apart could make a walker ping-pong and bunch. Fix: MIN_SEGMENT = 0.5 guards the first segment and every loop segment.
- **Test:** `scripts/test/test_npc_pass5_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TalkBox hide clears stale talk attributes

- **Fault / gap:** TalkBox.hide only cleared TalkOpen, leaving last TalkLines, TalkWho and TalkText on the box. Fix: hide resets those attributes to empty values.
- **Test:** `scripts/test/test_npc_pass5_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TalkBox hide only tells the server when open

- **Fault / gap:** TalkBox.hide always fired the closed remote, even when the box was already hidden, resetting the server second-press state for no reason. Fix: hide records wasOpen and sends closed only for an open box.
- **Test:** `scripts/test/test_npc_pass5_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - NpcTalk custom lines drop repeats

- **Fault / gap:** customLinesFor returned every PersonLine piece, so repeated lines were sent and shown before the client dedupe. Fix: customLinesFor tracks seenLine and keeps the first copy only.
- **Test:** `scripts/test/test_npc_pass5_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TalkBox short line drops trailing comma

- **Fault / gap:** a clipped TalkBox line kept a trailing comma, semicolon or colon and then added a full stop, showing ",.". Fix: short trims trailing punctuation and does not double up sentence marks.
- **Test:** `scripts/test/test_npc_pass5_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - People lines trim and skip blanks

- **Fault / gap:** People.build stored whitespace-only and padded lines in PersonLine, so talk lists started with blank pieces. Fix: trimmed skips blank lines and trims each kept line.
- **Test:** `scripts/test/test_npc_pass5_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - humanoid display name trimmed

- **Fault / gap:** People.build copied cfg.name into humanoid.DisplayName without trimming, so padded or blank names showed raw spaces. Fix: shownName trims cfg.name and falls back to id.
- **Test:** `scripts/test/test_npc_pass5_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - PersonName and PersonRole whitespace trimmed

- **Fault / gap:** People.build kept padding spaces in PersonName and PersonRole attributes. Fix: trimmed nameText and roleText values feed the attributes with the old fallbacks.
- **Test:** `scripts/test/test_npc_pass5_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **20 fresh rounds:** `scripts/test/test_npc_pass5_round01.py` .. `test_npc_pass5_round20.py` each failed first on the old source, then passed after its fix; combined pass 5 run `Ran 20 tests OK`. Pass 1 + pass 2 + pass 3 + pass 4 + pass 5 NPC regression `Ran 100 tests OK`.
- **What pass 5 changed:** trimmed area tags with a town fallback; area default faces (`AREA_FACE`) passed through `faceOn`, with unknown or upper-case styles sanitized by `FACE_STYLES` and falling back to the area default; Deep Well girls tagged `deepwell`; area fallback shirt and trouser colours (`AREA_SHIRT`, `AREA_TROUSERS`) with explicit colours still winning; double-blink 8.8 s cycle (4.06 blink plus short 8.7 blink); idle sway goes still near a same-level player within 12 studs; walk neck bob scaled by speed 0.8-1.2; idle head scan scale per area (street 1.3, plaza/town 1.0, shop/well/deepwell 0.8, forge 0.6); walk shoulder C0 roll on Z with the stride; door clearance grows with door width while keeping at least 4.5 studs; 7.5-stud axis and diagonal fallback ring spots before the 10-stud ring; `People.walkLoop` refuses segments under `MIN_SEGMENT = 0.5`; TalkBox hide clears `TalkLines`, `TalkWho` and `TalkText`; hide only notifies the server when the box was open; NpcTalk custom `PersonLine` pieces drop repeats; TalkBox clipped lines trim trailing comma/semicolon/colon and avoid doubled sentence marks; `People.build` trims and skips blank lines; trims `humanoid.DisplayName`, `PersonName` and `PersonRole` with the old fallbacks.
- **Scope / safety:** R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no `LoadAnimation`; `SAVE-LOCK.md` never edited; Boofy's 13 read-only files and other lanes untouched. Shared BETA files match their map copies byte for byte where shared; Guidance keeps its BETA 20 / map 9 activation distances.
- **Proof rows:** 20 `npc pass 5 v794` rows in `docs/PROOF-LEDGER.md`, all `TEST ONLY`, each updated from pending to its fix commit. Fix hashes: 01 `dbca52d3`, 02 `a61e5ab8`, 03 `e4ff4b1f`, 04 `baebab27`, 05 `c42196f2`, 06 `590707fb`, 07 `9f8ebadf`, 08 `07f08caa`, 09 `4fce691d`, 10 `cb696d9d`, 11 `4620fbed`, 12 `c668a03b`, 13 `db85feed`, 14 `4b83933a`, 15 `b90abeb7`, 16 `31f4a3eb`, 17 `b5d24eaf`, 18 `fc8554c4`, 19 `b3c26b41`, 20 `c987b71a`.
- **Merges:** merged current `origin/main` before each push without force or reset; per-round merges kept other lanes' board and ledger rows.
- **Checks run:** pass 5 focused tests 20 OK, pass 1-5 NPC regression 100 OK, proof ledger clean, map copies byte-identical, maintain mirror synced. Final merged-tree full suite: `Ran 4434 tests in 82.065s`, `FAILED (failures=10, errors=4, skipped=1783)`; two failures were stale count mirrors (fixed by maintain sync), the remaining 8 failures and 4 errors are outside the NPC lane (world pass1 rounds 8/9/17/20 map-copy pins, world pass2 rounds 10/11, world pass3 round17 card layout, map pass8 round10 width pin, map pass3 round5 errors x3, world pass2 round11 show-text error) and were left untouched; 0 NPC failures.
- **Studio Play still owed on TahaLaptop:** open a real Studio Play session and check, with frames: area tags, default faces and outfit colours on town/Deep Well people and explicit colours still winning; double blink, idle sway still near a same-level player, scan range per area; speed-scaled walk head bob and shoulder roll with C0 only; wider doorway clearance, 7.5-stud fallback spacing, and tiny walk loops refused so walkers never bunch or block; TalkBox hide clearing stale attributes without a stray server close, repeat custom lines dropped, clipped line punctuation cleaned; trimmed display/attribute names, roles and lines; zero Output errors. Studio was not driven by this lane (0 Play frames).

