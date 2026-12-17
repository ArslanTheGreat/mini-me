# NPC audit - pass 2 on the v794 baseline (2026-12-17, BUCK)

**Status: COMPLETE on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 2 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
All 20 rounds are fixed, tested and pushed; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - varied height and width scale

- **Fault / gap:** People.build ignored cfg.height and cfg.width, so all R6 people had the same height and width. Fix: safeScale clamps finite cfg.height/cfg.width to 0.90-1.15 and sets HeightScale, WidthScale and DepthScale; NaN falls back to 1.
- **Test:** `scripts/test/test_npc_pass2_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - named mouth and brows from hair and accent

- **Fault / gap:** Faces had one unnamed mouth and no brows, so every person looked the same. Fix: faceOn takes accent and browColour, names the mouth, eyes and two brows, and People.build passes cfg.accent or cfg.hair for the mouth with cfg.hair or cfg.accent for the brows.
- **Test:** `scripts/test/test_npc_pass2_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - head look-at uses offset and Y yaw

- **Fault / gap:** Idle head look-at turned the neck around Z (roll) and fed a world position into VectorToObjectSpace. Fix: subtract entry.root.Position from nearest, clamp yaw to 0.9, and write Neck C0 with CFrame.Angles(0, headYaw, 0).
- **Test:** `scripts/test/test_npc_pass2_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - walk gait swings around X

- **Fault / gap:** Walk hips and shoulders used Z roll, so legs swung sideways instead of forward. Fix: animateWalk writes CFrame.Angles(swing * amp, 0, 0) on hips and opposite values on shoulders, C0 only.
- **Test:** `scripts/test/test_npc_pass2_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - walkers pause for nearby players

- **Fault / gap:** Walkers ignored players and could walk through them. Fix: when the nearest player is inside 4 studs, set entry.pause = 1.2, stop with MoveTo(root.Position), and play idle gait until the timer runs out.
- **Test:** `scripts/test/test_npc_pass2_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - safe stuck walker recovery

- **Fault / gap:** A walker stuck for 8 nudges was teleported 4 studs ahead at target.Y + 2.6, possibly through walls or off the floor. Fix: nudge recovery now calls place(model, CFrame.lookAt(step, target)) with a 2-stud step at the current Y so the floor raycast keeps the walker grounded.
- **Test:** `scripts/test/test_npc_pass2_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - occupied spot spacing

- **Fault / gap:** TownFolk.findSpot ignored already placed people because clearAt excluded the whole TownFolk folder, so fallback rings could stack someone near an existing person. Fix: MIN_SPOT = 10 and farFromOccupied reject any candidate within 10 studs of a recorded spot; start records each non-walker spot.
- **Test:** `scripts/test/test_npc_pass2_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - larger R6 clearance box

- **Fault / gap:** clearAt tested only a 2.4 x 4.2 x 2.4 box, smaller than an R6 body with arms, so people could clip stalls and walls. Fix: the overlap box is now 4.2 x 4.8 x 4.2 with the same solid/visible filter.
- **Test:** `scripts/test/test_npc_pass2_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - walker path sampling

- **Fault / gap:** TownFolk checked only walker loop corners, so a blocked or too-close segment still started walking through props or people. Fix: pathClear samples every 4 studs along each loop segment and checks floorAt, clearAt and farFromOccupied before starting a walker.
- **Test:** `scripts/test/test_npc_pass2_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - anchored standers non-colliding

- **Fault / gap:** Anchored standers kept CanCollide true on every body part and could block narrow paths. Fix: People.stand sets CanCollide = false on every BasePart after anchoring the root, so standers never block players.
- **Test:** `scripts/test/test_npc_pass2_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - client creature idle skips people and girls

- **Fault / gap:** WorldMotionClient collect() added every anchored Humanoid model not named Person_ to creature idle, so hidden Girl_ models bobbed and turned on the client against the server stander. Fix: collect() skips PersonId and GirlId attributes and Girl_ names before adding a creature.
- **Test:** `scripts/test/test_npc_pass2_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - talk only prompts real people

- **Fault / gap:** NpcTalk.isPerson accepted any Humanoid model that was not a player or hidden girl, so a humanoid creature could get a Villager Talk prompt. Fix: inTownFolk helper and PersonName attribute check skip models that are not real people.
- **Test:** `scripts/test/test_npc_pass2_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - fresh lines at trigger time

- **Fault / gap:** NpcTalk read PersonLine once at start, so later line changes sent stale text. Fix: move linesFor into the Triggered handler so each talk sends the current PersonLine or role lines.
- **Test:** `scripts/test/test_npc_pass2_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - single talk prompt per person

- **Fault / gap:** NpcTalk only checked the first HG_TalkPrompt child, leaving duplicate prompts or wrong-class duplicates on the model. Fix: loop all model children, keep the first valid ProximityPrompt and destroy other HG_TalkPrompt children before normalizing.
- **Test:** `scripts/test/test_npc_pass2_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - per-model talk memory

- **Fault / gap:** NpcTalk remembered the last talk by model name, so a different model with the same name within 12 seconds closed instead of opening. Fix: store the model instance in last[player].who and compare previous.who == model.
- **Test:** `scripts/test/test_npc_pass2_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - empty talk speaker falls back to Villager

- **Fault / gap:** TalkBox showed ITEM when an empty or whitespace name arrived because HudLayout.displayName fallback is Item. Fix: trim the speaker through short(name), use Villager when empty, then upper-case for the title.
- **Test:** `scripts/test/test_npc_pass2_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - word-safe talk line trim

- **Fault / gap:** TalkBox.short cut long lines at letter 45 and could split a word in half. Fix: cut at the last space within the limit and append a full stop, falling back to a hard cut only when there is no space.
- **Test:** `scripts/test/test_npc_pass2_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - quest prompt uses G key

- **Fault / gap:** Guidance QuestPrompt and NpcTalk Talk prompt both used E on Marlow, Sedge and Bram, so the two prompts competed. Fix: Guidance attach sets KeyboardKeyCode = Enum.KeyCode.G in BETA and map copies; E stays Talk.
- **Test:** `scripts/test/test_npc_pass2_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - hidden girls clear of portal ring

- **Fault / gap:** Hidden Deep Well girls stood at portal +-9, 7 (18 apart, about 11.4 from the portal centre) near the ring stones. Fix: move their spots to portal +-13, 11, 26 studs apart and about 17 from the centre, in BETA and map copies.
- **Test:** `scripts/test/test_npc_pass2_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - walker_two clear of spawn and loop start

- **Fault / gap:** Walker_two began at 4000,800 while its loop started at 4000,806, and the loop passed 6 studs from the player spawn at 4000,812. Fix: start and loop now use 4012..4060 x 778..800, at least 16 studs from spawn and still over 10 from every stander.
- **Test:** `scripts/test/test_npc_pass2_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.


## Close-out

- **20 fresh rounds:** `scripts/test/test_npc_pass2_round01.py` .. `test_npc_pass2_round20.py` each failed first on the old v794 source, then passed after its fix; combined run `Ran 20 tests OK`. The pass 1 20-file NPC suite also passes (`Ran 40 tests OK` together with pass 2).
- **What pass 2 changed:** varied R6 heights/widths (0.90-1.15) and named mouth/brows from hair/accent; idle head look on Y yaw from the nearest offset; walk gait swinging around X; walkers pause 1.2 s inside 4 studs of a player; safe stuck recovery with `CFrame.lookAt`; TownFolk 10-stud occupied spacing; 4.2 x 4.8 x 4.2 R6 clearance box; walker paths sampled every 4 studs; anchored standers set non-colliding; client creature idle skips people and hidden girls; talk prompts only for real people, fresh lines at trigger, one valid prompt per person, per-model talk memory; TalkBox empty-name `VILLAGER` fallback and word-safe line trim; Guidance quest prompt key `G` while NpcTalk keeps `E`; hidden Deep Well girls moved to portal +-13, 11 (26 apart, about 17 from the centre); walker_two starts at its first loop point (4012, 800) and keeps 16+ studs from player spawn and 10+ from standers.
- **Scope / safety:** R6 only, joint C0 only, never `Right Shoulder.Transform`, no R15, no `LoadAnimation`; `SAVE-LOCK.md` never edited; Boofy's 13 read-only files and other lanes untouched. Shared BETA files match their map copies byte for byte (People, TownFolk, NpcTalk, WorldMotionClient, TalkBox, DeepWell; Guidance key set in both layouts).
- **Proof rows:** 20 `npc pass 2 v794` rows in `docs/PROOF-LEDGER.md`, all `TEST ONLY`, each updated from pending to its fix commit. Round 14 source landed together with round 15 in `ef83d11d`; round 14's test and proof landed in `e58c998f` after a script import error.
- **Merges:** merged current `origin/main` before each push without force or reset; final merge `2832f0fa` kept card/world pass work on both sides. Final mirror count is 4002 tests.
- **Checks run:** proof ledger clean, 45 focused NPC/claim tests OK, map parity and forbidden-pattern grep clean. Full suite after merging card/world/pickaxe lane work (4058 tests): Ran 4058 tests in 71.424s, FAILED (failures=2, skipped=1783); both failures are outside the NPC lane and were left untouched: test_map_pass9_round12 (world lane DeepWell finiteNumber pin) and test_pickaxe_feel_pass2_round07 (pickaxe lane feelPose weight pin). Maintain mirror stayed consistent at each merged count.
- **Studio Play still owed on TahaLaptop:** open a real Studio Play session and check, with frames: varied R6 heights/outfits and faces; head turn and walk cycle with C0 only; walkers pausing for the player and stepping cleanly when stuck; town spacing and walker path clearance; standers not blocking narrow paths; hidden girls not bobbing and spaced away from the portal; talk prompts (E talk, G quest) on real villagers only; one prompt per person; fresh lines and per-model memory; `VILLAGER` fallback and word trim; walker_two clear of spawn; zero Output errors. Studio was not driven by this lane (0 Play frames).
