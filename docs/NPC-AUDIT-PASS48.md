# NPC audit - pass 48 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish. No Studio writes.
`SAVE-LOCK.md` read only, never edited. Pass 48 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit, protected `Pickaxe.luau` and `Tools.luau` untouched, movement and mine untouched. Pass 47 and pass 27 to 46 guards and play-fault fixes stay intact. Outfits were not changed.

Pass 47 closed on main at `6e9efe5ec`. This pass started on `6e9efe5ec`. Fix and test commit `6d6ab1dae`. Origin/main moved during close first to `cd4138b71` (card audit pass 48 and pickaxe feel pass 81), then to `b594903fa` (map audit pass 46) merged in `da4e43daa`, then to `883a81845` (pickaxe feel pass 82) merged in `16abc9bc1`; final count mirror 9149 on the merged tree (9069 before merge).

## Focus

The NPC guidance and talk flow across other panels: named-NPC guidance hints and clearing when that talk finishes, Guidance and TalkBox together, TalkBox over collection, gear, card detail and a second talk, and a talk that starts during a walker route or while an NPC turns to the player.

## What pass 48 adds

20 fresh play-facing NPC fault rounds, not pcall guards.

| Round | File | Play-facing fault | Fix |
|---|---|---|---|
| 1 | Guidance.luau | Every guided step gets a named NPC hint entry. | NPC_HINTS maps all seven opening steps to a real TownFolk model, known id, fallback name and place. |
| 2 | Guidance.luau | An NPC guidance hint cannot target the live person's root. | npcInfoFor finds the TownFolk model and reads its current HumanoidRootPart or pivot position each publish. |
| 3 | Guidance.luau | An NPC guidance hint shows a stale or wrong townsperson name. | npcNameFor reads live PersonName, then PersonId through NPC_NAMES, then the step fallback. |
| 4 | Guidance.luau | An NPC guidance hint has no direction relative to the player. | npcDirFor compares the player LookVector and RightVector with the target offset and reports AHEAD, BEHIND, LEFT, RIGHT, HERE or NEARBY. |
| 5 | Guidance.luau | An NPC guidance hint text does not name the resolved NPC and place. | npcHintFor builds 'Talk to <name> at <where>.' from live info and the step place. |
| 6 | Guidance.luau | A missing NPC or finished chain leaves a stale hint or target. | publish clears Q_NpcTarget, Q_NpcHint, Q_NpcActive, Q_NpcId and Q_NpcDone when the NPC is missing, the step is done or the chain ends. |
| 7 | Guidance.luau | Finishing the named talk leaves that step's NPC hint on screen. | Guidance.talkDone matches the current step's NPC, records npcDoneKey, saves and publishes the cleared hint and done flag. |
| 8 | Guidance.luau | Talking to the wrong NPC clears another step's guidance hint. | Guidance.talkDone returns false unless npcMatches accepts the speaker's live PersonId or model name. |
| 9 | Guidance.luau | A talk that ends while the guidance card is hidden does not clear the hint. | npcMatches resolves the speaker id without reading FieldGuide or GuideHud, so the server clears the hint for hidden cards too. |
| 10 | Guidance.luau | Advancing a step keeps the previous step's NPC hint done flag. | advance resets npcDoneKey to an empty string when a step advances, so the next step starts a fresh hint. |
| 11 | Guidance.luau | A cleared NPC hint comes back after a save round trip. | snapshot writes npcDoneKey and restore reads it back, keeping the cleared hint across reloads. |
| 12 | NpcTalk.luau | NpcTalk close routes cannot reach Guidance.talkDone safely. | finishGuidance requires Guidance inside pcall and calls Guidance.talkDone only when it is a function. |
| 13 | NpcTalk.luau | Click and touch talk closes do not clear the named NPC guidance hint. | clickSpeak calls finishGuidance on second-press close and on switching from the previous speaker. |
| 14 | NpcTalk.luau | Prompt talk closes and switches do not clear the named NPC guidance hint. | The prompt Triggered handler calls finishGuidance on second-press close and on switching from the previous speaker. |
| 15 | NpcTalk.luau | Manual close, death, respawn or leave leaves the named NPC hint uncleared. | resetPlayerTalk and the remote closed handler call finishGuidance for the previous speaker. |
| 16 | NpcTalk.luau | A new talk inherits an old walker return timer before holding. | Click and prompt talk open clear HG_TalkReturn before setting HG_TalkHold so the walker stops and resumes cleanly. |
| 17 | TalkBox.luau | The open card collection binder does not close TalkBox. | panelOpen reads GirlCards Collection visibility and tall size, so an open binder closes the talk. |
| 18 | TalkBox.luau | An open card detail overlay does not close TalkBox. | panelOpen reads the visible Card detail overlay under GirlCards, so each detail card closes the talk. |
| 19 | TalkBox.luau | A talk opened over a panel still shows the box and leaves the NPC held. | TalkBox.say refuses over an open panel before showing, hides quietly, gives walk back and sends closed to the server. |
| 20 | TalkBox.luau | A second talk keeps the first talk's page and can restore walk mid-switch. | TalkBox.say resets TalkPage to 1 and keeps the walk stopped without calling giveWalkBack between talks. |

## Round details

- **Rounds 01-11 - Guidance:** `projects/hidden-gems-beta/src/server/Guidance.luau` and `projects/hidden-gems/Server/Guidance.luau`. Both copies carry the same pass 48 logic; the map copy keeps its map-specific place block. Guidance now publishes Q_NpcId, Q_NpcName, Q_NpcWhere, Q_NpcTarget, Q_NpcDir, Q_NpcHint, Q_NpcActive and Q_NpcDone on every publish. `Guidance.talkDone` clears the current step's hint for the matching live person with no visibility check, and `advance` and the save snapshot keep the done flag from going stale.
- **Rounds 12-16 - NpcTalk:** BETA and map copies byte-identical. `finishGuidance` hooks the prompt second press and switch, click/touch second press and switch, remote closed, and reset on death/respawn/leave. Opening either talk clears an old HG_TalkReturn before setting HG_TalkHold so a walker stops and resumes cleanly.
- **Rounds 17-20 - TalkBox:** BETA and map copies byte-identical. `panelOpen` now sees the GirlCards Collection binder and its Card detail overlay. `TalkBox.say` refuses before showing when any panel is open, hides and gives walk back, sends `closed` so the server drops the hold, resets TalkPage to 1 for a second talk, and keeps the walk stopped until the final close.

## Checks

- Failing first: `Ran 20 tests in 0.008s FAILED (failures=20)` (`captures/npc-audit-pass48/failing-first.log`)
- Focused pass 48: `Ran 20 tests in 0.011s OK` (`captures/npc-audit-pass48/focused-pass48.log`)
- All NPC suite: `Ran 972 tests in 0.768s OK (skipped=172)` (`captures/npc-audit-pass48/all-npc.log`)
- Count mirror: 9069 before the origin merge, 9109 on the merged tree; proof ledger `--check` clean; `queue_check.py` `QUEUE OK`; 20 `npc pass 48` TEST ONLY ledger rows.
- BETA and map copies byte-identical with `cmp` for `NpcTalk.luau` and `TalkBox.luau`; `Guidance.luau` carries the same pass 48 logic in both copies and preserves the map place block.

## Owed on TahaLaptop Studio Play

1. Stand near each named townsperson and check the guidance card hint and marker name, place, target and direction. Move or rename an NPC and confirm the hint follows or clears when the NPC is missing.
2. Finish the talk by Close, Escape, walking away, dying and opening another panel; confirm the named NPC hint clears, including while the guidance card is hidden, and never clears for the wrong NPC.
3. Open the collection binder and a card detail card, then trigger a talk by touch or click; the talk must not show over the card panel and the NPC must release its hold. Open gear and a second talk; confirm one box replaces lines on page one and the player stays stopped until the final close.
4. Talk to a walker mid-route and while the NPC is turning to face the player; the NPC stops cleanly and resumes after the talk.
5. Check that the guidance step changing mid-talk leaves the new step's hint correct and no old hint remains.

TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.
