# NPC audit - pass 8 on the v794 baseline (2026-12-17, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 8 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - People.build dedupes stored talk lines

- **Fault / gap:** People.build stored every non-empty cfg.lines entry even when the same trimmed line repeated, so PersonLine carried duplicate talk text. Fix: keep a seenLine set in build and insert each trimmed line once.
- **Test:** `scripts/test/test_npc_pass8_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - unknown area tag falls back to town

- **Fault / gap:** People.build used the town colour fallbacks for an unknown area but still stored the unknown name in PersonArea, so area scans and talk read a place that does not exist. Fix: resolve any area not present in AREA_SKIN to town.
- **Test:** `scripts/test/test_npc_pass8_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - People.build keeps at most three talk lines

- **Fault / gap:** People.build stored all configured lines in PersonLine even though NpcTalk shows at most three, so extra lines leaked into the stored speaker text. Fix: stop inserting after three unique lines.
- **Test:** `scripts/test/test_npc_pass8_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - walker reaching a waypoint resets its nudge count

- **Fault / gap:** A walker that had stalled once kept its nudge count after it reached a waypoint, so the next stall could teleport it early. Fix: clear entry.nudges when a walker reaches a waypoint and starts its rest.
- **Test:** `scripts/test/test_npc_pass8_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - resting walker turns toward nearby player

- **Fault / gap:** A walker resting at a waypoint stopped moving but did not turn toward a nearby player, unlike a paused walker. Fix: call turnBody inside the rest branch while the walker holds on its waypoint.
- **Test:** `scripts/test/test_npc_pass8_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - non-finite talk hold does not freeze a walker

- **Fault / gap:** People treated any numeric HG_TalkHold greater than os.clock() as active, so math.huge held a walker forever. Fix: require a finite hold timestamp before pausing.
- **Test:** `scripts/test/test_npc_pass8_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - equal-name walkers still keep apart

- **Fault / gap:** The walker separation tie-break compared only model names, so two walkers with the same model name both skipped the pause and walked together. Fix: give each walker a creation sequence and compare sequence when names match.
- **Test:** `scripts/test/test_npc_pass8_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - player leaving talk clears line and hold

- **Fault / gap:** The PlayerRemoving handler dropped the pending last table entry but left the speaker's HG_LastLine and HG_TalkHold behind, so a walker stayed paused after its player left. Fix: clear both on the previous speaker when a player leaves.
- **Test:** `scripts/test/test_npc_pass8_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - switching speaker clears the old speaker hold and line

- **Fault / gap:** Talking to a second NPC cleared the talk box but left the first NPC's HG_TalkHold and HG_LastLine set, so the first walker stayed paused for 25 seconds. Fix: when the pending speaker differs, clear the old speaker line and hold before opening the new one.
- **Test:** `scripts/test/test_npc_pass8_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - replaced talk remote is rewired and used by prompts

- **Fault / gap:** After a RemoteEvent replacement, remoteWired stayed true so the new remote was never connected, and existing prompts kept their captured old remote. Fix: track wiredRemote and activeRemote, rewire OnServerEvent on a changed remote, and resolve the active remote on trigger.
- **Test:** `scripts/test/test_npc_pass8_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - talk recreates a destroyed last line on trigger

- **Fault / gap:** A prompt closure kept the HG_LastLine instance found at start, so after that value was destroyed a press wrote to the old detached object and the model had no last line. Fix: lastLineFor finds, validates or creates the StringValue and the trigger calls it fresh.
- **Test:** `scripts/test/test_npc_pass8_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - NpcTalk punctuation-only lines are dropped

- **Fault / gap:** clipLine turned a line made only of comma, semicolon or colon into a lone full stop, so punctuation-only custom pieces showed as talk lines. Fix: leave an empty cut or tail empty instead of adding a stop.
- **Test:** `scripts/test/test_npc_pass8_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
