# NPC audit - pass 7 on the v794 baseline (2026-12-17, BUCK)

**Status: CLOSED ON THE REPO SIDE - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 7 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - TownFolk face styles survive look targets

- **Fault / gap:** TownFolk FOLK gave each person a string face style and then a second field also called face holding the look target, so Lua kept only the Vector3 and Nell, Rowe and Pip lost their narrow/round face styles. Fix: rename the look target to look and read cfg.look in TownFolk.start.
- **Test:** `scripts/test/test_npc_pass7_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - Deep Well area palette

- **Fault / gap:** People.build had palettes for shop, plaza, well, forge and street but none for area deepwell, so a Deep Well person without explicit colours fell back to town tones. Fix: add deepwell entries to AREA_SKIN, AREA_ACCENT, AREA_SHIRT and AREA_TROUSERS while explicit colours still win.
- **Test:** `scripts/test/test_npc_pass7_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 3 - hair colour alone keeps area mouth accent

- **Fault / gap:** When a person had hair colour but no accent, faceOn used the hair colour for the mouth as well, so a forge brow and mouth shared one dark tone. Fix: when accent is absent but hair is valid, the mouth takes AREA_ACCENT while the brow keeps the hair colour.
- **Test:** `scripts/test/test_npc_pass7_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 4 - attentive stander breathing calms

- **Fault / gap:** An idle person near a player stopped swaying and turned to face the player, but kept the same full shoulder breath. Fix: compute attentive before the breath wave and scale the breath by 0.45 near a player.
- **Test:** `scripts/test/test_npc_pass7_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 5 - paused walker turns to nearby player

- **Fault / gap:** A walker paused for a nearby player stopped walking but kept facing along the path, so the player stood beside its back. Fix: call turnBody in the paused branch so the walker turns toward the nearby player.
- **Test:** `scripts/test/test_npc_pass7_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 6 - walkers keep apart instead of bunching

- **Fault / gap:** Two walkers on overlapping loops both kept walking through the same space and bunched up. Fix: a walker pauses when another walker is within 3 studs on the same level, with a model name tie-break so only one of the pair stops.
- **Test:** `scripts/test/test_npc_pass7_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 7 - walker nudge count resets after moving

- **Fault / gap:** A walker that stalled once kept its old nudge count after it started moving again, so the next few stalls could teleport it early. Fix: reset entry.nudges to 0 whenever the walker is moving.
- **Test:** `scripts/test/test_npc_pass7_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 8 - re-standing or walking a person keeps one tracked entry

- **Fault / gap:** People.stand and People.walkLoop always inserted a new tracked entry, so calling them twice on the same model left duplicate entries animating one person. Fix: untrack any existing entry for that model before inserting the new one.
- **Test:** `scripts/test/test_npc_pass7_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 9 - NpcTalk start dresses late models

- **Fault / gap:** NpcTalk.start returned early once started was true, so a person added after the first start never got a Talk prompt. Fix: let start run again and dress every person in workspace, including late arrivals.
- **Test:** `scripts/test/test_npc_pass7_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk start re-normalizes without double wiring

- **Fault / gap:** After start became repeatable, each call reconnected Triggered on every existing prompt and the remote handler, so one press sent duplicate lines. Fix: wire each prompt once in wiredPrompts and wire the remote once with remoteWired while still refreshing prompt text.
- **Test:** `scripts/test/test_npc_pass7_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - NpcTalk start keeps last press and close count

- **Fault / gap:** With start repeatable, it declared a fresh last table and closed counter each call, so a repeated start forgot a pending second-press close and reset the close count. Fix: keep last and closed at module level for the life of the module.
- **Test:** `scripts/test/test_npc_pass7_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - manual talk close clears stored last line

- **Fault / gap:** When the player closed the talk box by hand, the server dropped last[player] but left the old HG_LastLine text on the model. Fix: the closed remote handler clears that model's HG_LastLine before clearing the pending last entry.
- **Test:** `scripts/test/test_npc_pass7_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - talk sets and clears a walker hold

- **Fault / gap:** An open talk did not mark the speaker as busy, so a walking NPC could leave while the player read its lines. Fix: NpcTalk sets HG_TalkHold for 25 seconds on a talk, and clears it on second-press close or manual close.
- **Test:** `scripts/test/test_npc_pass7_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - People pauses a walker held in talk

- **Fault / gap:** People's heartbeat ignored the HG_TalkHold attribute, so a speaker being talked to could keep walking away. Fix: a walker pauses while HG_TalkHold is a future timestamp or true, and resumes when the hold expires or clears.
- **Test:** `scripts/test/test_npc_pass7_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TalkBox short lines clean trailing punctuation

- **Fault / gap:** TalkBox short() only cleaned trailing comma, semicolon and colon when a long line was clipped, so a short line ending in a comma was shown with the comma. Fix: clean trailing punctuation on every line and add a full stop when punctuation was removed.
- **Test:** `scripts/test/test_npc_pass7_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - NpcTalk short lines clean trailing punctuation

- **Fault / gap:** NpcTalk clipLine cleaned trailing punctuation only for lines longer than MAX_LINE, so a short custom line ending in a comma stayed that way on the talk box. Fix: clean short lines too, adding a full stop when punctuation was removed.
- **Test:** `scripts/test/test_npc_pass7_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TalkBox long speaker name is shortened cleanly

- **Fault / gap:** TalkBox used the line shortener for the speaker name, so a name up to 46 letters stayed long and a clipped name could end in a full stop. Fix: shortName limits the speaker label to 18 letters plus three dots.
- **Test:** `scripts/test/test_npc_pass7_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - TownFolk reserves walker loops before stander fallback spots

- **Fault / gap:** TownFolk built people in FOLK order, so standers ran findSpot before walker loops reserved their points and a fallback spot could land on a path. Fix: build in two passes, walkers first, then standers, with the same loop reserved before any stander fallback.
- **Test:** `scripts/test/test_npc_pass7_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - walker speed above the limit clamps to 24

- **Fault / gap:** safeWalkSpeed dropped a speed above 24 all the way to 5, so a faster walker config became slower than a normal one. Fix: clamp any positive finite speed above 24 down to 24, keeping the default 5 for zero, negative and non-finite values.
- **Test:** `scripts/test/test_npc_pass7_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - TalkBox server-ended talk skips the extra closed handshake

- **Fault / gap:** When the server ended a conversation by sending no lines, TalkBox.say called TalkBox.hide, which sent a closed remote back even though the server already knew. Fix: a quietClose flag suppresses that redundant closed while manual closes and other exits still notify the server.
- **Test:** `scripts/test/test_npc_pass7_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close-out

- **20 fresh rounds:** `scripts/test/test_npc_pass7_round01.py` .. `test_npc_pass7_round20.py` each failed first on the old source, then passed after its fix; combined pass 7 run `Ran 20 tests OK`. Pass 1 + pass 2 + pass 3 + pass 4 + pass 5 + pass 6 + pass 7 NPC regression `Ran 140 tests OK`.
- **What pass 7 changed:** TownFolk FOLK no longer overwrites string face styles with the look target (renamed `look`, `TownFolk.start` reads `cfg.look`), so Nell `narrow`, Rowe `round` and Pip `narrow` keep their intended faces; stale pass 1 round 07 pin updated from `face = Vector3` to `look = Vector3`. Deep Well palette entries added to `AREA_SKIN`, `AREA_ACCENT`, `AREA_SHIRT` and `AREA_TROUSERS` (skin 220,174,140; accent 136,92,78; shirt 92,100,132; trousers 44,48,64), explicit colours still win and town defaults stay. Hair-only configs keep `AREA_ACCENT` for the mouth while the brow uses the hair colour. Attentive idle breathing near a player scales the breath wave by 0.45 while sway still holds. Paused walkers call `turnBody` so they face a nearby player. Walkers within 3 studs on the same level keep apart: one pauses using a deterministic model-name tie-break and the other keeps moving. A moving walker resets its stale `nudges` counter. `People.stand` and `People.walkLoop` untrack an existing entry for the same model before inserting, keeping one tracked entry per person. `NpcTalk.start` can run again to dress late models; prompt and remote wiring are guarded once by `wiredPrompts` and `remoteWired` while prompt text is still normalized; `last` and `closed` are module-level so a re-start keeps pending second-press state and close count; manual close clears `HG_LastLine`; talk sets `HG_TalkHold` for 25 seconds and clears it on second-press close or manual close; `People` pauses a walker whose hold is a future timestamp or true and resumes when expired or cleared. `TalkBox.short` and `NpcTalk.clipLine` clean trailing comma/semicolon/colon on short lines and add a full stop when punctuation was removed. Long speaker names use `MAX_NAME = 18` plus three dots. TownFolk builds in two passes, walkers first, so walker loops reserve `occupied` before any stander fallback. `safeWalkSpeed` clamps positive finite speed above 24 to 24 while keeping default 5. `TalkBox.say` sets `quietClose` around a server-ended empty-lines close so no redundant `closed` handshake is sent, while manual close and other exits still notify the server.
- **Scope / safety:** R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no `LoadAnimation`; `SAVE-LOCK.md` never edited; Boofy's 13 read-only files and other lanes untouched. People, TownFolk, NpcTalk and TalkBox BETA/map copies are byte-identical; Guidance was not edited in pass 7. No save and no publish.
- **Proof rows:** 20 `npc pass 7 v794` rows in `docs/PROOF-LEDGER.md`, all `TEST ONLY`, each updated from pending to its fix commit. Fix hashes: 01 `fb53bbeb`, 02 `a8d2533d`, 03 `d7d2aae5`, 04 `b0d10b17`, 05 `4884ff2f`, 06 `b0da49dc`, 07 `181d2b4a`, 08 `6589a120`, 09 `0108f062`, 10 `9e90fb8c`, 11 `5e158e3b`, 12 `4d69c031`, 13 `f03852c5`, 14 `570e1dc2`, 15 `f6750906`, 16 `7befc56f`, 17 `3ca4908b`, 18 `46fd6cbc`, 19 `2d2ebb05`, 20 `8423ac43`.
- **Merges:** merged current `origin/main` before each push without force or reset; per-round merges kept other lanes' board and ledger rows.
- **Checks run:** pass 7 focused tests 20 OK, pass 1-7 NPC regression 140 OK, proof ledger clean, shared map copies byte-identical, maintain mirror was synced to 4633. Final merged-tree full suite before the closeout sync: Ran 4628 tests in 89.499s, FAILED (failures=29, errors=2, skipped=1783); 2 stale count-mirror failures fixed by the sync, 20 movement pass 24, 7 failures and 2 errors in world pass 7, 0 NPC failures
- **Out-of-lane suite failures left untouched:** movement pass 24 rounds 1-20 (20 failures), world pass 7 rounds 2-10 (7 failures, 2 errors), and 2 stale count-mirror tests fixed by the maintain sync. No NPC tests failed.

## Studio Play checklist owed on TahaLaptop

- [ ] Open a real Studio Play session on TahaLaptop, record frames and check Output shows zero errors. This lane did not drive Studio (0 Play frames).
- [ ] Check faces: queue_two Nell shows a narrow face, walker_two Rowe a round face, sweeper Pip a narrow face; shopkeeper, queue_one, well_keeper, smith, walker_one and sitter keep their intended round/bright faces; standers still look toward their landmarks.
- [ ] Check Deep Well palette: a Deep Well person without explicit colours shows skin 220,174,140, shirt 92,100,132, trousers 44,48,64 and mouth accent 136,92,78; explicit colours still win; town defaults stay.
- [ ] Check hair-only colour: a forge person with hair colour but no accent has an area-accent mouth and hair-coloured brow; an explicit accent still wins.
- [ ] Check idle feel: a stander near a same-level player turns, sways less and breathes calmer than one far from a player.
- [ ] Check walkers: a paused walker faces a nearby player and stops on its spot; two walkers within 3 studs do not bunch, one pauses and the other continues; a moving walker clears old stall nudges; a high speed config clamps to 24 instead of dropping to 5; no joint `Transform` and no R15.
- [ ] Check talk and restart: a person added after `NpcTalk.start` gets a prompt on the next start; re-start normalizes a mutated prompt and one press sends one line set; a pending second press and the close count survive a re-start; manual close clears the stored last line and hold; an open talk pauses a walker and it resumes after the hold expires or the talk closes.
- [ ] Check talk text and close: short lines ending in comma, semicolon or colon show a clean full stop in the box and server lines; a long speaker name shows at most 18 letters plus three dots; server-ended empty lines close the box without an extra `closed` remote; manual close still tells the server.
- [ ] Check town placement: walkers are built before standers, fallback stander spots do not land on walker loops, and folk do not bunch up at landmarks or doorways.

