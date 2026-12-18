# NPC audit - pass 10 on the v794 baseline (2026-12-18, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 10 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## What pass 10 adds beyond passes 1-9

| Round | New ground vs passes 1-9 |
|---|---|
| 1 | People.build rejects a colour whose green or blue channel is non-finite. |

## Round 1 - People.build validates every colour channel

- **Fault / gap:** People.build's validColour checked only the red channel, so a colour with a finite red and a NaN green or blue passed and reached HumanoidDescription. Fix: read R, G and B and require all three to be finite before using the colour.
- **Test:** `scripts/test/test_npc_pass10_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Fix commit recorded in the proof files and ledger row.
