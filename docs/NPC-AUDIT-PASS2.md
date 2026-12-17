# NPC audit - pass 2 on the v794 baseline (2026-12-17, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 2 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Booovy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - varied height and width scale

- **Fault / gap:** People.build ignored cfg.height and cfg.width, so all R6 people had the same height and width. Fix: safeScale clamps finite cfg.height/cfg.width to 0.90-1.15 and sets HeightScale, WidthScale and DepthScale; NaN falls back to 1.
- **Test:** `scripts/test/test_npc_pass2_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
