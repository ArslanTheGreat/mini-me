# NPC audit - pass 3 on the v794 baseline (2026-12-17, BUCK)

**Status: CLOSED ON THE REPO SIDE - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 3 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - area tags and PersonArea attribute

- **Fault / gap:** TownFolk configs had no area tag and People.build wrote no PersonArea attribute, so NPCs could not be dressed or placed by area. Fix: all nine folk carry shop/plaza/well/forge/street area tags and People.build sets PersonArea, defaulting to town.
- **Test:** `scripts/test/test_npc_pass3_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - unique classic outfits across town and Deep Well

- **Fault / gap:** TownFolk walker_two reused fighter's shirt 6714776044 and pants 4128128295, so two people shared one classic outfit. Fix: walker_two now wears pants 5346881935, giving all eleven people unique shirt+pants pairs inside the allowed classic ids.
- **Test:** `scripts/test/test_npc_pass3_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - Deep Well girl looks vary by skin and build

- **Fault / gap:** DeepWell buildGirl used one skin colour for both hidden girls and only changed height, so miner and fighter looked too alike. Fix: GIRL_TRAITS gives each girl a distinct skin, height and width, and buildGirl reads those traits with the old values as fallback.
- **Test:** `scripts/test/test_npc_pass3_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - face styles vary eyes and mouth

- **Fault / gap:** People.faceOn always drew the same eye and mouth sizes, so faces did not vary by area. Fix: faceOn takes round/narrow/bright style sizing, all nine TownFolk configs carry a face style, and People.build passes cfg.face.
- **Test:** `scripts/test/test_npc_pass3_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - walkers resume the path when a pause ends

- **Fault / gap:** After a player pause expired, the heartbeat fell through without telling the Humanoid to move to the current waypoint, so walkers could stall. Fix: entry.paused is set with the pause and cleared on resume with MoveTo(entry.waypoints[entry.index]) and stuckFor reset.
- **Test:** `scripts/test/test_npc_pass3_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - walkers pause only for players on their level

- **Fault / gap:** Walker pauses used only the 3D distance under 4, so a player on a roof or balcony could freeze a street walker below. Fix: pause requires flat distance under 4 and vertical difference at most 3.5, keeping nearby same-level players working.
- **Test:** `scripts/test/test_npc_pass3_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - walk stride grows with speed

- **Fault / gap:** Walk swing amplitude was fixed at 0.62, so slow and fast walkers looked identical. Fix: moving amplitude is math.clamp(0.42 + speed * 0.045, 0.42, 0.75) from the root velocity.
- **Test:** `scripts/test/test_npc_pass3_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - waypoint arrival radius stops corner cutting

- **Fault / gap:** Walkers advanced to a new waypoint at under 4 studs, cutting corners too early. Fix: WAYPOINT_RADIUS = 2.5 is used for waypoint arrival.
- **Test:** `scripts/test/test_npc_pass3_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - walk loops reject zero-length segments

- **Fault / gap:** People.walkLoop checked only the first two waypoints, so a repeated middle or wrap waypoint could create a zero-length segment. Fix: every adjacent pair including the wrap is checked and refused with a warning.
- **Test:** `scripts/test/test_npc_pass3_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - TownFolk fallback ring can clear 10 studs

- **Fault / gap:** The TownFolk fallback ring stopped at offsets of 5, so it could never find a spot farFromOccupied with MIN_SPOT 10 when the main point was crowded. Fix: ring adds 10-stud offsets on both axes.
- **Test:** `scripts/test/test_npc_pass3_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - walker loops reserve their points against later people

- **Fault / gap:** TownFolk recorded only standing people in occupied, so a later stander could be placed on a walker route. Fix: a started loop records every loop waypoint in occupied; standers still record their own spot.
- **Test:** `scripts/test/test_npc_pass3_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - player spawn is reserved against town placement

- **Fault / gap:** TownFolk occupied started empty, so fallback placement could put a stander on the player spawn at 4000,812. Fix: occupied starts with the spawn point.
- **Test:** `scripts/test/test_npc_pass3_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - classic clothing ids are range guarded

- **Fault / gap:** People.build accepted any positive finite shirtId or pantsId, so a huge or malformed id could be written to the HumanoidDescription. Fix: clothingId requires finite positive ids up to 1e15 and floors them; invalid ids are ignored.
- **Test:** `scripts/test/test_npc_pass3_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - NpcTalk server clips lines at word boundaries

- **Fault / gap:** NpcTalk.clipLine cut long lines at the 45th character in the middle of a word. Fix: it trims to the last space before MAX_LINE - 1 and then adds the full stop.
- **Test:** `scripts/test/test_npc_pass3_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - NpcTalk sends the current name at trigger time

- **Fault / gap:** NpcTalk captured displayName before the Triggered handler was connected, so a late PersonName change sent the stale name. Fix: nameFor(model) runs inside the Triggered handler.
- **Test:** `scripts/test/test_npc_pass3_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - existing quest prompts are normalized and reused

- **Fault / gap:** Guidance.attach returned nil when a QuestPrompt child already existed, so a stale or disabled prompt stayed unnormalized. Fix: attach destroys a wrong-class QuestPrompt, reuses a valid one with normalized text, distance, key and enabled state, and keeps the BETA 20 and map 9 activation distances.
- **Test:** `scripts/test/test_npc_pass3_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - duplicate quest prompts are cleaned up

- **Fault / gap:** A second or wrong-class QuestPrompt child could remain beside the valid prompt. Fix: attach snapshots children, keeps the first valid ProximityPrompt named QuestPrompt, and destroys wrong-class or extra duplicates.
- **Test:** `scripts/test/test_npc_pass3_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - active starter quest prompts say Quest active

- **Fault / gap:** Quest prompts always kept ActionText Accept quest even after the player accepted the active starter step. Fix: setPrompts tracks whether an offer is open and uses Quest active when the starter step is already active, else Accept quest.
- **Test:** `scripts/test/test_npc_pass3_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - walkers turn collision off so they cannot block paths

- **Fault / gap:** People.walkLoop left default CanCollide on body parts, so walkers could block narrow paths. Fix: walkLoop sets CanCollide false on every BasePart before it starts moving.
- **Test:** `scripts/test/test_npc_pass3_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TalkBox ignores non-string lines

- **Fault / gap:** TalkBox.say passed every line entry to short(), so a table or boolean entry could show as table: 0x... or text. Fix: only string entries are shortened and shown; all-non-string input hides the box.
- **Test:** `scripts/test/test_npc_pass3_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **20 fresh rounds:** `scripts/test/test_npc_pass3_round01.py` .. `test_npc_pass3_round20.py` each failed first on the old source, then passed after its fix; combined pass 3 run `Ran 20 tests OK`. Pass 1 + pass 2 + pass 3 NPC regression `Ran 60 tests OK`.
- **What pass 3 changed:** area tags `shop/plaza/well/forge/street` with `PersonArea` (default `town`); all 11 town + Deep Well outfits unique inside the classic shirt/pants ids; Deep Well miner/fighter distinct skin, height and width; `round/narrow/bright` face sizing; walker resume (`entry.paused` + `MoveTo`); walker pause only on the walker's level (flat under 4, vertical within 3.5); stride amplitude `0.42 + speed * 0.045` clamped to 0.42-0.75; waypoint arrival radius 2.5; zero-length segment refusal including the wrap; fallback ring reaches 10 studs; walker loop points recorded in `occupied`; player spawn 4000,812 reserved; classic clothing ids range guarded to 1e15 and floored; NpcTalk word-safe clipping; current name read inside the Triggered handler; Guidance reuses and normalizes an existing `QuestPrompt`, keeps one valid prompt and removes wrong-class/extra duplicates, BETA 20 / map 9 distances kept; `ActionText` becomes `Quest active` for an already-active starter step, else `Accept quest`; walkers non-colliding; TalkBox skips non-string lines and hides when none are strings.
- **Scope / safety:** R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no `LoadAnimation`; `SAVE-LOCK.md` never edited; Boofy's 13 read-only files and other lanes untouched. Shared BETA files match their map copies byte for byte where shared; Guidance keeps its BETA 20 / map 9 activation distances.
- **Proof rows:** 20 `npc pass 3 v794` rows in `docs/PROOF-LEDGER.md`, all `TEST ONLY`, each updated from pending to its fix commit. Fix hashes: round 01 `4edad6b1`, 02 `d2f471ce`, 03 `80d7fc79`, 04 `6b63a970`, 05 `8a219624`, 06 `9e2cbc75`, 07 `57fadff0`, 08 `5d093a06`, 09 `38dca7e3`, 10 `2975f600`, 11 `ed0c0fdf`, 12 `e7ed43a7`, 13 `054530f3`, 14 `2d0dc426`, 15 `89090ba9`, 16 `7e7b1a54`, 17 `20e6d7eb`, 18 `e7876fee`, 19 `f2850877`, 20 `5e54db34`.
- **Merges:** merged current `origin/main` before each push without force or reset. Repaired shared board/ledger merge damage from earlier pass 3 merges: restored missing board blocks and removed duplicate ledger rows; movement pass 10, pickaxe pass 335 and pickaxe feel pass 3 close-out checks pass again. Final mirror count synced with `maintain.py`.
- **Checks run:** pass 3 focused tests 20 OK, pass 1 + pass 2 + pass 3 NPC regression 60 OK, proof ledger clean, map parity byte-identical, maintain mirror synced. Full suite on the merged tree before closeout: `Ran 4143 tests in 74.563s`, `FAILED (failures=6, skipped=1783)`; two were stale count mirrors (fixed by syncing), three were the shared board/ledger merge damage (fixed above), and the one remaining failure is outside the NPC lane and left untouched: `test_world_pass1_round13` (world lane forge light source pin). The two earlier outside-lane pins `test_map_pass9_round12` and `test_pickaxe_feel_pass2_round07` both pass on the current merged tree. Final merged-tree full suite after merging card pass 5/world pass 3 work: `Ran 4179 tests in 71.930s`, `FAILED (failures=2, errors=4, skipped=1783)`; the two failures were stale count mirrors (fixed by syncing the feed/README mirror to 4179) and all four errors are outside the NPC lane (`test_card_pass5_round16` layout filter error and three `test_map_pass3_round5` filter errors), left untouched; 0 NPC failures and 0 old-lane pin failures (`test_map_pass9_round12` and `test_pickaxe_feel_pass2_round07` both pass).
- **Studio Play still owed on TahaLaptop:** open a real Studio Play session and check, with frames: area clothing/outfit/face variety and the two Deep Well girl looks; natural idle and walk with C0 only; walkers pausing only on the player's level and resuming cleanly; stride changing with speed; waypoint turns at 2.5 studs; no walker corner cuts or stalled loops; town spacing, spawn reserved and walker loops clear of standers; walkers and standers not blocking paths; talk lines trimmed at word boundaries and late name changes shown; quest prompts normalized, single, and showing `Quest active` when active or `Accept quest` otherwise; non-string talk lines ignored; zero Output errors. Studio was not driven by this lane (0 Play frames).

