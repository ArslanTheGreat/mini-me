# NPC audit - pass 5 on the v794 baseline (2026-12-17, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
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

<!-- NEXT-ROUND -->
