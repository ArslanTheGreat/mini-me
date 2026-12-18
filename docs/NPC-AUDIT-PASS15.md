# NPC audit - pass 15 on the v794 baseline (2026-12-18, BUCK)

**Status: IN PROGRESS on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 15 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 15 was the next free number on newest main at claim time (passes 1-14 were closed; the
highest NPC audit pass on newest main was pass 14 close `ff5c0536`).

## What pass 15 adds beyond passes 1-14

| Round | New ground vs passes 1-14 |
|---|---|
| 1 | DeepWell.start creates a missing DeepWellControl instead of indexing nil |
| 2 | People.place guards the model IsA check inside pcall |
| 3 | People.stand guards the model IsA check inside pcall |
| 4 | People.walkLoop guards the model IsA check inside pcall |
| 5 | People.eyesOf guards descendant IsA inside pcall |
| 6 | People.place reads foot Size and Position inside pcall |
| 7 | People heartbeat reads root AssemblyLinearVelocity inside pcall |
| 8 | People heartbeat rejects a non-Instance player Character |
| 9 | People.turnBody reads home LookVector inside pcall |
| 10 | Guidance.snapshot guards a non-table daily list before ipairs |
| 11 | TownFolk.cacheDoors guards descendant IsA inside pcall |
| 12 | TownFolk.clearAt reads part Transparency and CanCollide inside pcall |
| 13 | TownFolk.start only iterates a table cfg.loop |
| 14 | NpcTalk.nameFor guards a non-string model Name |
| 15 | NpcTalk.start sanitizes a corrupt MAX_LINES |
| 16 | NpcTalk.start sanitizes a corrupt HOLD_SECONDS |
| 17 | TalkBox.viewport wraps the CurrentCamera ViewportSize read in pcall |
| 18 | TalkBox.watch sanitizes a corrupt hideAt timer |
| 19 | Guidance.sweepCheck guards fallback node IsA inside pcall |
| 20 | DeepWell.rollOnce guards a non-table profile collection |

## Rounds

## Round 1 - DeepWell.start creates a missing DeepWellControl

- **Fault / gap:** DeepWell.start checked `control == nil or control:IsA("BindableFunction")` inside a pcall and then only created the control when the pcall failed or the class was wrong. A missing control passed the check and the next line indexed nil, so start errored. Fix: Add `control == nil` to the creation branch so a missing control is created.
- **Test:** `scripts/test/test_npc_pass15_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `250a32f9`.
