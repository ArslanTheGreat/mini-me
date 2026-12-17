# NPC audit - pass 4 on the v794 baseline (2026-12-17, BUCK)

**Status: CLOSED ON THE REPO SIDE - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 4 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - face expressions and PersonFace attribute

- **Fault / gap:** faceOn placed every face's eyes and brows at the same height and People.build had no PersonFace attribute. Fix: faceOn offsets eye and mouth height per style (round, narrow, bright) and People.build stores PersonFace.
- **Test:** `scripts/test/test_npc_pass4_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - idle eye blink

- **Fault / gap:** idle NPCs never blinked because nobody stored or animated the eye frames. Fix: eyesOf reads PersonFace eye sizes, stand stores the eye frames and animateIdle calls blinkEyes on a short 4.2 second cycle.
- **Test:** `scripts/test/test_npc_pass4_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - idle weight shift

- **Fault / gap:** idle NPCs kept both hip joints exactly at rest and looked stiff. Fix: animateIdle adds a small C0 hip roll sway that returns to center.
- **Test:** `scripts/test/test_npc_pass4_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - ambient idle look around

- **Fault / gap:** idle NPCs stared straight ahead when no player was near. Fix: animateIdle scans the head slowly left and right with neck C0 when no player is in range.
- **Test:** `scripts/test/test_npc_pass4_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - walk head bob

- **Fault / gap:** walking NPCs held their neck C0 flat through every step. Fix: animateWalk bobs the neck with C0 by the step swing.
- **Test:** `scripts/test/test_npc_pass4_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - trail speed variety

- **Fault / gap:** both town walkers moved at the same 4.5 speed because TownFolk passed a constant and configs had no speed. Fix: walker_one and walker_two get 4.2 and 4.9 speed values passed to People.walkLoop.
- **Test:** `scripts/test/test_npc_pass4_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - waypoint rest pause

- **Fault / gap:** walkers turned straight on at each waypoint without a beat. Fix: reaching a waypoint starts a short 0.35 second rest, holds position, then walks on to the next waypoint.
- **Test:** `scripts/test/test_npc_pass4_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - diagonal fallback ring

- **Fault / gap:** a blocked folk spot only tried axis offsets at 10 studs, so a tight corner could fail to place. Fix: findSpot tries the four diagonal 10 stud offsets too.
- **Test:** `scripts/test/test_npc_pass4_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - record sampled walker trail points

- **Fault / gap:** walker occupancy reserved only the corner waypoints, so later folk could be placed near the middle of a trail. Fix: pathSamples records interior trail points into occupied at 4 stud steps.
- **Test:** `scripts/test/test_npc_pass4_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - doorways stay clear of people and trails

- **Fault / gap:** folk could be placed or walked within 4.5 studs of a doorway and block it. Fix: clearOfDoors rejects doorway spots and path samples inside 4.5 studs.
- **Test:** `scripts/test/test_npc_pass4_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - Deep Well girl faces vary

- **Fault / gap:** both Deep Well girls had the default round face. Fix: GIRL_TRAITS gives miner a bright face and fighter a narrow face, and buildGirl passes it to People.build.
- **Test:** `scripts/test/test_npc_pass4_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - PersonOutfit attribute records clothing ids

- **Fault / gap:** built people had no attribute with their classic clothing ids for area outfit checks. Fix: People.build sets PersonOutfit to shirtId:pantsId, or 0:0 when unset.
- **Test:** `scripts/test/test_npc_pass4_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - standers turn only to same-level players

- **Fault / gap:** turnBody only checked flat distance, so a stander could swing around to face a player on a roof or ledge above. Fix: turnBody only turns to a player within 3.5 studs in height, otherwise it looks home.
- **Test:** `scripts/test/test_npc_pass4_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - idle head look ignores players on another level

- **Fault / gap:** animateIdle tracked any player within flat distance, so a stander looked up at someone on another level. Fix: idle head tracking only follows a player within 4 studs in height, otherwise it uses the ambient scan.
- **Test:** `scripts/test/test_npc_pass4_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - walkers blink while walking

- **Fault / gap:** walkers stored no eye frames and animateWalk never blinked. Fix: walkLoop stores eyes and a clock, and animateWalk calls blinkEyes.
- **Test:** `scripts/test/test_npc_pass4_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - talk close clears the stored last line

- **Fault / gap:** closing a talk left the old HG_LastLine value on the model. Fix: the second-press close branch clears HG_LastLine before sending the empty close.
- **Test:** `scripts/test/test_npc_pass4_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TalkBox removes repeated lines in one talk

- **Fault / gap:** TalkBox showed the same line twice when a talk list repeated it. Fix: TalkBox tracks seenLine and keeps only the first copy of each line.
- **Test:** `scripts/test/test_npc_pass4_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TalkBox rejects a non-string speaker name

- **Fault / gap:** TalkBox passed any speaker name into short(), so a table name showed a table address. Fix: only short() a string name, otherwise use the Villager fallback.
- **Test:** `scripts/test/test_npc_pass4_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - reused quest prompts get the layout distance

- **Fault / gap:** attach() reused an existing QuestPrompt without setting MaxActivationDistance, while a fresh prompt got 20 beta or 9 map. Fix: the reuse branch sets the same distance.
- **Test:** `scripts/test/test_npc_pass4_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - reused quest prompts are wired once

- **Fault / gap:** attach() returned an existing QuestPrompt without connecting Triggered, so a reused quest prompt did nothing. Fix: a wired table connects Triggered once for reused prompts and marks fresh prompts wired.
- **Test:** `scripts/test/test_npc_pass4_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **20 fresh rounds:** `scripts/test/test_npc_pass4_round01.py` .. `test_npc_pass4_round20.py` each failed first on the old source, then passed after its fix; combined pass 4 run `Ran 20 tests OK`. Pass 1 + pass 2 + pass 3 + pass 4 NPC regression `Ran 80 tests OK`.
- **What pass 4 changed:** face expressions and `PersonFace` (`round/narrow/bright` eye/mouth heights); idle eye blink (`eyesOf`/`blinkEyes`, 4.2 s cycle); idle hip C0 weight shift; ambient idle head scan; walk neck C0 head bob; town walker speeds 4.2 and 4.9 passed to `People.walkLoop`; 0.35 s waypoint rest pause; four diagonal 10-stud fallback ring spots; `pathSamples` reserves interior trail points at 4-stud steps; `clearOfDoors` keeps spots and paths 4.5 studs from doorways; Deep Well miner bright and fighter narrow faces; `PersonOutfit` shirtId:pantsId attribute (`0:0` default); stander turn vertical gate `<= 3.5`; idle head look vertical gate `<= 4`; walker blink via stored eyes/clock; NpcTalk close clears `HG_LastLine`; TalkBox duplicate-line removal; TalkBox string-only speaker name with Villager fallback; reused Guidance `QuestPrompt` gets BETA 20 / map 9 `MaxActivationDistance`; reused prompt `Triggered` wired once through `wired`.
- **Scope / safety:** R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no `LoadAnimation`; `SAVE-LOCK.md` never edited; Boofy's 13 read-only files and other lanes untouched. Shared BETA files match their map copies byte for byte where shared; Guidance keeps its BETA 20 / map 9 activation distances.
- **Proof rows:** 20 `npc pass 4 v794` rows in `docs/PROOF-LEDGER.md`, all `TEST ONLY`, each updated from pending to its fix commit. Fix hashes: 01 `509bb53e`, 02 `35c149d3`, 03 `59572ec4`, 04 `46ad0c1b`, 05 `92bcbf73`, 06 `ae224d6e`, 07 `b4fcfc97`, 08 `cdbea419`, 09 `27cc5540`, 10 `7c5e4641`, 11 `6ea6b027`, 12 `ac4a5570`, 13 `fc447791`, 14 `dcba561b`, 15 `1188f63d`, 16 `68d2790f`, 17 `03706fff`, 18 `696c10e0`, 19 `274be00c`, 20 `b9e240d0`.
- **Merges:** merged current `origin/main` before each push without force or reset; per-round merges kept other lanes' board and ledger rows.
- **Checks run:** pass 4 focused tests 20 OK, pass 1 + pass 2 + pass 3 + pass 4 NPC regression 80 OK, proof ledger clean, map copies byte-identical, maintain mirror synced. Final merged-tree full suite on the 4322-test tree: `Ran 4322 tests in 72.486s`, `FAILED (failures=3, errors=3, skipped=1783)`; two failures were stale count mirrors (fixed by syncing) and the remaining failure `test_map_pass5_round19` (world/DeepWell client pin) plus the three errors `test_map_pass3_round5` (map layout filter pin) are outside the NPC lane and left untouched; 0 NPC failures. After merging card pass 8 rounds 2-4 (3 more card tests) the mirror was synced to 4327 and the 80-test NPC regression stayed green.
- **Studio Play still owed on TahaLaptop:** open a real Studio Play session and check, with frames: area outfits and `PersonOutfit` ids on town and Deep Well people; face expression heights and miner bright/fighter narrow looks; idle blink, soft hip weight shift and ambient head scan with C0 only; walker head bob, blink, 0.35 s waypoint rest, 4.2/4.9 trail speeds and no bunching; standers and walkers staying 4.5 studs clear of doorways and not blocking paths; standers only turning to and looking at players on the same level; talk close clearing the last line, repeated lines shown once and non-string speaker names falling back to Villager; reused `QuestPrompt` with BETA 20 / map 9 distance and a working Triggered action; zero Output errors. Studio was not driven by this lane (0 Play frames).
