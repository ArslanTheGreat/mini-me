# NPC audit - pass 6 on the v794 baseline (2026-12-17, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 6 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - area tag lowercased

- **Fault / gap:** People.build trimmed the area tag but kept its case, so "  Forge  " stored PersonArea "Forge" and missed the forge face and colour defaults. Fix: areaName is lowercased before the town fallback.
- **Test:** `scripts/test/test_npc_pass6_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - area skin palette

- **Fault / gap:** People.build used one default skin everywhere, so forge, shop, well, plaza and street folk shared the same tone unless each config named a skin. Fix: AREA_SKIN gives each area its own default while explicit skin still wins and town keeps 232,196,168.
- **Test:** `scripts/test/test_npc_pass6_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - area face accent colour

- **Fault / gap:** People.build fell back to the shirt colour for mouth and brow when cfg.accent and cfg.hair were absent, so area faces had no palette of their own. Fix: AREA_ACCENT supplies the default face colour; explicit accent or hair still wins.
- **Test:** `scripts/test/test_npc_pass6_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - idle breathing scale by role

- **Fault / gap:** Every idle person breathed with the same shoulder swing, so seated folk and walkers had identical chest motion. Fix: People.stand stores a breathScale from PersonRole and animateIdle scales the breath wave by it.
- **Test:** `scripts/test/test_npc_pass6_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - paused walker stops bob and roll

- **Fault / gap:** A paused or slow walker still used the idle walk phase, so legs, shoulders and head kept swinging and bobbing while almost stationary. Fix: animateWalk derives stride from moving and applies it to leg amp, shoulder roll and neck bob.
- **Test:** `scripts/test/test_npc_pass6_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - walk root C0 roll

- **Fault / gap:** The walk gait rolled shoulders and hips but the RootJoint never leaned with the stride, so the whole body stayed stiff. Fix: animateWalk adds a small RootJoint C0 roll scaled by swing and stride; no joint Transform is written.
- **Test:** `scripts/test/test_npc_pass6_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - shoulder roll scales with speed

- **Fault / gap:** The walk shoulder roll used one fixed 1.2 degrees at every speed, so slow walkers and fast walkers rolled the same. Fix: shoulder roll multiplies by a speed clamp while keeping the pinned math.rad(1.2) * swing base.
- **Test:** `scripts/test/test_npc_pass6_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - idle sway scale by area

- **Fault / gap:** Every idle person swayed the same 1.4 degrees regardless of area, so a forge smith and a plaza sitter looked equally loose. Fix: People.stand stores swayScale by area and animateIdle scales the sway wave by it while attentive people still hold still.
- **Test:** `scripts/test/test_npc_pass6_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - door cache matches any door case

- **Fault / gap:** cacheDoors matched only "Door" or lowercase "doorway", so "DOOR", "door" and "Doorway" parts were missed and folk could block those doorways. Fix: cacheDoors lowercases each part name and matches "door" as plain text.
- **Test:** `scripts/test/test_npc_pass6_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - walker stuck timer uses dt

- **Fault / gap:** A stalled walker added a fixed 0.1 to stuckFor each heartbeat, so a long frame wait never reached the nudge window. Fix: stuckFor adds the real heartbeat dt.
- **Test:** `scripts/test/test_npc_pass6_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - fallback ring adds 12.5 spots

- **Fault / gap:** findSpot stopped at a 10 stud ring, so a crowded doorway or corner had no farther clear fallback. Fix: the ring adds eight 12.5 stud axis and diagonal spots after the 10 stud spots.
- **Test:** `scripts/test/test_npc_pass6_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - NpcTalk clipped line punctuation cleanup

- **Fault / gap:** clipLine cut a long line and always appended a full stop, so a cut ending in a comma produced ",." and a cut ending in a stop produced "..". Fix: trailing comma, semicolon and colon are stripped, and a final stop, bang or question mark is not doubled.
- **Test:** `scripts/test/test_npc_pass6_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - NpcTalk fallback speaker name title case

- **Fault / gap:** nameFor turned Person_well_keeper into the lowercase label "well keeper" when model name and display name were blank. Fix: titleName capitalises each word of the fallback label while keeping Villager for empty models.
- **Test:** `scripts/test/test_npc_pass6_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TalkBox hide clears visible text

- **Fault / gap:** TalkBox.hide set Visible false and reset attributes but left the old speaker and line text on the hidden labels. Fix: hide clears who.Text and every row Text as well as the attributes.
- **Test:** `scripts/test/test_npc_pass6_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TalkBox finds unique lines past the first three

- **Fault / gap:** TalkBox.say scanned only the first MAX_LINES input entries, so {"Hello.", "Hello.", "Hello.", "Second."} showed one line and dropped Second. Fix: scan all input lines, dedupe, and stop when three unique lines are shown.
- **Test:** `scripts/test/test_npc_pass6_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - Guidance setPrompts prunes destroyed prompts

- **Fault / gap:** setPrompts walked a forward list and skipped prompts without a parent, so destroyed quest prompts stayed in the list forever. Fix: walk backward and remove parentless prompts while updating the rest.
- **Test:** `scripts/test/test_npc_pass6_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - People invalid colour values fall back

- **Fault / gap:** People.build trusted cfg.skin, cfg.shirt and cfg.trousers even when they were strings or numbers, so descriptions got non-colour values. Fix: validColour checks the R channel and invalid values fall back to the area palette or old default, keeping the pinned fallback lines.
- **Test:** `scripts/test/test_npc_pass6_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - People invalid face colours fall back

- **Fault / gap:** People.build passed invalid cfg.accent or cfg.hair straight into faceOn, so a string accent or numeric hair became a bad frame colour. Fix: validColour clears bad accent and hair values before the AREA_ACCENT fallback; the pinned faceOn call is unchanged.
- **Test:** `scripts/test/test_npc_pass6_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - Guidance attach avoids duplicate prompt entries

- **Fault / gap:** Every attach call inserted its prompt again, even when an existing prompt was reused or already listed, so prompts doubled on repeated refreshes. Fix: guard both insert sites with table.find(prompts, prompt) == nil. Quest prompt wiring stays single.
- **Test:** `scripts/test/test_npc_pass6_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - People id whitespace trimmed and rejected

- **Fault / gap:** People.build accepted whitespace-only ids and built Person_  mica   names from padded ids. Fix: trim cfg.id, refuse blank text, and store the trimmed id before model.Name and attributes use it.
- **Test:** `scripts/test/test_npc_pass6_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
