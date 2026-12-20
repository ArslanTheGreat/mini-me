# NPC audit pass 60 - TEST ONLY

Base after fresh origin merge before start: `b09f7a88c` (origin main already at local HEAD, merge no-op, no conflicts). Fix/tests: `304ae3383`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **FIFO facing queue on leave, zone change and dead models.** `People.luau` adds `facingTurnCompact`, `facingTurnRemove`, `facingTurnClear` and `facingTurnPrune`. The queue stays dense, so a removed entry never leaves a nil hole at the head. Removing a model through `untrack`, the walker cleanup path or the Heartbeat dead-walker path drops its queued turn. `PlayerRemoving` clears the queue, and player `HG_CaveArea` or `HG_Zone` attribute changes clear it too. A prune scan removes dead or stale entries anywhere in the queue and resets their queued flag. The old pass 59 admit, finish and dead-cleanup pins stay green.
2. **Held press walked out of range.** `TalkBox.luau` clears `pendingTalkPressAt` and returns false when `applyPendingTalkPress` sees a missing, disabled or out-of-range prompt. The existing prompt check line stays as pinned in pass 59. When a refresh restores no prompt and no other key is cooling, the pending press also drops clean. A held press that walked out of range never reaches `InputHoldBegin` late.
3. **Talk radius boundary with no edge flicker.** `TalkBox.luau` `promptInRange` enters at the exact radius edge (`d <= maxDist`) and marks the prompt as inside. A prompt already inside keeps the small margin band (`maxDist + PROMPT_RANGE_MARGIN`) before it clears. Exact 10 studs is inside, 9 studs is inside, 11 studs is outside, and a player hovering around the edge does not flicker. The old margin-line pin stays in place.
4. **Talk content and empty or placeholder line guard.** `NpcTalk.luau` adds `PLACEHOLDER_LINES`, `talkLineUsable` and `sanitizeTalkLines`. Both the click route and the prompt-trigger route filter empty and placeholder lines, remove duplicate lines and fall back to role lines, `NpcTalk.DEFAULT` or `{"Morning."}` so no prompt can open with an empty or placeholder line. Data audit: all 9 `TownFolk` NPCs have 3 authored `lines` each; all 8 Abyss region NPCs in `Abyss.luau` have 4 authored lines each; all 3 Wayfarers in `Wayfarers.luau` have 7 authored dialogue nodes with non-empty text. Missing-line NPCs: none found in the authored talk data. Cast place models without authored lines still fall back to role or default lines, never empty.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | People queue helper set and map parity | Added compact, remove, clear and prune helpers; BETA and map copies equal. | `captures/npc-audit-pass60/round-01/` TEST ONLY |
| 02 | Untracked model leaves the facing queue | untrack calls dropFacingTurn before removing the model. | `captures/npc-audit-pass60/round-02/` TEST ONLY |
| 03 | Heartbeat dead walker drops queue and keeps old cleanup pin | Dead walker drops its facing turn; exact old cleanup line remains. | `captures/npc-audit-pass60/round-03/` TEST ONLY |
| 04 | Player leaving clears queue and watchers | PlayerRemoving calls facingTurnClear and disconnects zone hooks. | `captures/npc-audit-pass60/round-04/` TEST ONLY |
| 05 | Zone change drops queued turns | HG_CaveArea and HG_Zone attribute changes call facingTurnClear; PlayerAdded watches. | `captures/npc-audit-pass60/round-05/` TEST ONLY |
| 06 | Dead or stale entry anywhere is pruned | facingTurnPrune scans all live slots, drops dead/stale entries and clears queued flags. | `captures/npc-audit-pass60/round-06/` TEST ONLY |
| 07 | Dense queue and admit/finish pins | Compact copies non-nil entries; finish compacts after reset; admit inserts once. | `captures/npc-audit-pass60/round-07/` TEST ONLY |
| 08 | Out-of-range held press drops clean | applyPendingTalkPress clears pending and returns false before InputHoldBegin. | `captures/npc-audit-pass60/round-08/` TEST ONLY |
| 09 | No restored prompt clears pending press | Refresh drops pending when no prompt restored and no other key cools. | `captures/npc-audit-pass60/round-09/` TEST ONLY |
| 10 | Cooldown expiry out of range never holds prompt | Clear path precedes hold path; pending drop check present. | `captures/npc-audit-pass60/round-10/` TEST ONLY |
| 11 | Talk radius exact edge and one inside | Enter branch `d <= maxDist` marks inside and returns true at 10 and 9 studs. | `captures/npc-audit-pass60/round-11/` TEST ONLY |
| 12 | One outside and hysteresis band | Already-inside prompts keep margin up to 10.75; else false and flag clears. | `captures/npc-audit-pass60/round-12/` TEST ONLY |
| 13 | Radius function signature and old margin pin | Old promptInRange signature, distance and margin line are kept with pass 60 edge marker. | `captures/npc-audit-pass60/round-13/` TEST ONLY |
| 14 | Placeholder line sanitizer and fallback | Sanitizer filters empty and placeholder values, dedupes and falls back to DEFAULT or Morning. | `captures/npc-audit-pass60/round-14/` TEST ONLY |
| 15 | Click route sanitizes talk lines | clickSpeak calls sanitizeTalkLines after the existing fallback. | `captures/npc-audit-pass60/round-15/` TEST ONLY |
| 16 | Prompt route sanitizes talk lines | Prompt-trigger route calls sanitizeTalkLines after the empty default fallback. | `captures/npc-audit-pass60/round-16/` TEST ONLY |
| 17 | TownFolk talk line data audit | 9 TownFolk NPCs each have 3 usable authored lines; data report only. | `captures/npc-audit-pass60/round-17/` TEST ONLY |
| 18 | Abyss region NPC talk line data audit | 8 Abyss NPCs each have 4 usable authored lines; data report only. | `captures/npc-audit-pass60/round-18/` TEST ONLY |
| 19 | Wayfarers dialogue data audit | 3 Wayfarers each have authored non-empty dialogue nodes; data report only. | `captures/npc-audit-pass60/round-19/` TEST ONLY |
| 20 | BETA and map copies stay identical with all four fixes | Six pairs match byte-for-byte; pass 60 markers present. | `captures/npc-audit-pass60/round-20/` TEST ONLY |

## Checks

- Fresh origin fetch before start: origin main equal to local HEAD `b09f7a88c`; merge no-op, no conflicts.
- Fail-first against clean pre-fix worktree at `b09f7a88c`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 60 on edited tree: `Ran 20 tests OK`.
- All NPC suite: `Ran 1212 tests OK (skipped=172)`.
- BETA/map byte-identical: `People.luau`, `TalkBox.luau`, `Guidance.luau`, `GuidanceHud.luau`, `NpcTalk.luau`, `TownFolk.luau`.
- One old pin in pass 22 round 11 needed the exact Heartbeat cleanup line kept beside the new queue drop; no old assertion was weakened.
- 20 `npc pass 60` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `proof_ledger.py --check` clean; `queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Data report: talk content

- `TownFolk.luau`: 9 of 9 NPCs have 3 authored lines each. No NPC has missing lines.
- `Abyss.luau` region NPCs: 8 of 8 NPCs have 4 authored lines each. No NPC has missing lines.
- `Wayfarers.luau`: 3 of 3 NPCs have 7 authored dialogue nodes each with non-empty text. No NPC has missing lines.
- Cast place models without authored `PersonLine` data use role lines or `NpcTalk.DEFAULT`; the pass 60 sanitizer guarantees a usable line before any prompt opens.

## Owed on TahaLaptop Studio Play

1. Queue several nearby NPCs, then leave or change zone: queued turns drop, no dead model or stale turn wins a later facing window.
2. Tap the talk prompt inside the 0.15 second cooldown, then walk out of range before it ends: no late talk opens, and coming back starts clean.
3. Stand exactly at the talk radius edge, one stud inside and one stud outside: prompt appears at 10 and 9, clears at 11, and does not flicker while moving along the edge.
4. Talk to each TownFolk, Abyss and Wayfarer NPC: every prompt opens with real talk text, never empty or placeholder text.
5. Confirm no red Output from People, TalkBox or NpcTalk. Earlier pass checklists remain owed.
