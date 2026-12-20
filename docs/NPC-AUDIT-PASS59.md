# NPC audit pass 59 - TEST ONLY

Base after fresh origin merge: `ab49f1c30` merged into `9ebdae0d8` keeping both sides. Fix/tests: `29d446198`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **Fair 4-ray facing budget.** `People.luau` adds a FIFO turn queue (`facingTurnQueue`, head pointer, stale limit, `facingTurnAdmit`, `facingTurnFinish`). A near NPC waits in line once; only the queue head consumes the shared budget. A served NPC leaves the head and the queue resets clean when empty. The 20-NPC model uses the real budget constant (4 rays per 0.25 second window) and proves every NPC gets a first ray turn in windows 1-5 (first turn index 0-4), with no NPC starved forever.
2. **Shared 0.15 second E cooldown on a phone.** `TalkBox.luau` adds `pendingTalkPressAt`, `rememberTalkPress` and `applyPendingTalkPress`. A second quick press during the cooldown is caught from `InputBegan` on both the key path (`Enum.KeyCode.E`) and the touch path (`Enum.UserInputType.Touch` or `MouseButton1`). When the cooldown ends, `refreshTalkPrompts` restores a held prompt still in range and applies the held press once through `InputHoldBegin` and `InputHoldEnd`. The model proves a second tap 0.05 seconds later is held and applies once at 0.15 seconds on both key and touch.
3. **Three hints with a zone change in the middle of the gap.** `Guidance.luau` adds `hintZoneAllowed`, `onHintZoneChanged` and `watchHintZone`, bound to player `HG_CaveArea` and `HG_Zone`. A valid zone change leaves the FIFO hint queue and the delayed gap timer intact. A wrong zone change (cave area or `HG_Zone == "cavern"`) calls `clearHint`, which clears the banner, drops the queue and bumps the token so the old timer cannot show a ghost. The model proves the queue keeps `hintC` after a valid zone change and clears clean after a wrong zone change, with at most one banner visible. `GuidanceHud.luau` was checked and kept one `HintBanner` instance, one `Visible = true` site, one busy gate and the serial timer check. Single-banner check ran in round 15.
4. **Death or respawn in the middle of a talk prompt.** `NpcTalk.luau` adds per-player life watchers (`playerLifeLinks`, `watchPlayerLife`, `watchCharacter`) that connect `Humanoid.Died` and `player.CharacterAdded` to `resetPlayerTalk`. Death drops the talk hold, clears `last` state and sends an empty close to the client at once, not only after `CharacterRemoving`. Respawn clears again, so the player can talk again. `TalkBox.luau` adds `resetTalkPromptState` to restore held prompts, clear other-key prompts, gate, cooldown and pending press on `CharacterRemoving` and `CharacterAdded`.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | People fair facing turn queue constants | Added a FIFO turn queue, head pointer, stale limit and per-entry asked/queued fields. | `captures/npc-audit-pass59/round-01/` TEST ONLY |
| 02 | facingTurnAdmit queues each waiting NPC once and admits only the head | facingTurnAdmit drops stale heads, enqueues once and returns true only for the queue head. | `captures/npc-audit-pass59/round-02/` TEST ONLY |
| 03 | facingTurnFinish pops only the served head | facingTurnFinish clears the head slot, advances the pointer and clears the queued flag. | `captures/npc-audit-pass59/round-03/` TEST ONLY |
| 04 | facingBlocked defers non-head NPCs and serves the head before raycast | facingBlocked calls facingTurnAdmit before takeFacingRayBudget and facingTurnFinish after it. | `captures/npc-audit-pass59/round-04/` TEST ONLY |
| 05 | 20 near NPCs each get a first facing ray inside five 0.25 second windows | FIFO simulation proves every NPC gets a turn in windows 1-5 and no NPC is starved forever. | `captures/npc-audit-pass59/round-05/` TEST ONLY |
| 06 | TalkBox remembers a second quick E press during the shared cooldown | Added pending press time, pending window, rememberTalkPress and cooldown guard. | `captures/npc-audit-pass59/round-06/` TEST ONLY |
| 07 | Quick press is caught on the phone touch path and the key path | rememberTalkPress accepts KeyCode.E, Touch and MouseButton1; InputBegan passes input type and key. | `captures/npc-audit-pass59/round-07/` TEST ONLY |
| 08 | Held press applies to the restored talk prompt after cooldown | applyPendingTalkPress checks expiry, range and enabled state, then InputHoldBegin and InputHoldEnd. | `captures/npc-audit-pass59/round-08/` TEST ONLY |
| 09 | refreshTalkPrompts marks the restored prompt and applies the held press | restore loop records restoredPrompt; refresh calls applyPendingTalkPress(restoredPrompt) after it. | `captures/npc-audit-pass59/round-09/` TEST ONLY |
| 10 | Two fast taps 0.05 seconds apart work on key and touch | Key and touch model proves first press fires, second is held and applies once at 0.15 seconds. | `captures/npc-audit-pass59/round-10/` TEST ONLY |
| 11 | Guidance zone check for town NPC hints | Added HINT_ZONE_ATTRIBUTES, hintZoneAllowed reading HG_CaveArea and HG_Zone. | `captures/npc-audit-pass59/round-11/` TEST ONLY |
| 12 | Guidance cancels hints only when the new zone makes them wrong | onHintZoneChanged calls clearHint only when hintZoneAllowed is false; watchHintZone binds both attributes. | `captures/npc-audit-pass59/round-12/` TEST ONLY |
| 13 | Guidance.start watches zone attributes for new and existing players | PlayerAdded and existing-player setup call watchHintZone. | `captures/npc-audit-pass59/round-13/` TEST ONLY |
| 14 | Three hints with a zone change in the gap keep or cancel cleanly with one banner | Model and source check prove valid zone keeps rest of queue, wrong zone clears queue and token, single banner. | `captures/npc-audit-pass59/round-14/` TEST ONLY |
| 15 | GuidanceHud single banner guard holds through zone clears | Checked one Banner instance, one visible-true site, busy guard, clearHints, serial timer check and server zone handler. | `captures/npc-audit-pass59/round-15/` TEST ONLY |
| 16 | NpcTalk watches Humanoid.Died and CharacterAdded per player | Added player life links, watchPlayerLife and watchCharacter connecting Died and CharacterAdded to resetPlayerTalk. | `captures/npc-audit-pass59/round-16/` TEST ONLY |
| 17 | NpcTalk life watchers attach on join and existing players and clean on leave | PlayerAdded and existing-player loops call watchPlayerLife; PlayerRemoving disconnects and clears links. | `captures/npc-audit-pass59/round-17/` TEST ONLY |
| 18 | Death in a talk releases the NPC hold and allows a later talk | resetPlayerTalk clears stale holds, last state and sends empty close; model proves hold drop and new acquire. | `captures/npc-audit-pass59/round-18/` TEST ONLY |
| 19 | TalkBox resets held prompts, cooldown and pending press on death and respawn | resetTalkPromptState re-enables held prompts, clears maps, gate, cooldown and pending; Removing and Added call it. | `captures/npc-audit-pass59/round-19/` TEST ONLY |
| 20 | BETA and map copies stay identical with all four pass 59 fixes | Six pairs match byte-for-byte; pass 59 needles present on both; respawn model starts clean; protected files absent. | `captures/npc-audit-pass59/round-20/` TEST ONLY |

## Checks

- Fresh origin merge before start: `ab49f1c30` merged into `9ebdae0d8` keeping both sides; no conflicts.
- Fail-first against clean base `9ebdae0d8`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 59 on edited tree: `Ran 20 tests OK`.
- All NPC suite: `Ran 1192 tests OK (skipped=172)`.
- BETA/map byte-identical: `People.luau`, `TalkBox.luau`, `Guidance.luau`, `GuidanceHud.luau`, `NpcTalk.luau`, `TownFolk.luau`.
- No old pins needed a refresh.
- 20 `npc pass 59` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. Stand near 20 NPCs and watch look-at turns: every nearby NPC turns toward the player within about 1.25 seconds; no fixed few always win, and phone frame time stays sane.
2. On a real phone, tap an E prompt then tap the talk prompt within 0.15 seconds: the second tap is not lost, and the talk opens when the cooldown ends. Repeat with the E key on laptop.
3. Trigger three Guidance hints with a zone change in the gap: valid zone keeps the rest queued with one banner at a time; entering the cave cancels clean with no ghost banner.
4. Start a talk, die, then respawn: the talk box and prompt close clean, the NPC stops holding the dead player, and talking again works after respawn.
5. Confirm no red Output from People, TalkBox, Guidance or NpcTalk. Earlier pass checklists remain owed.
