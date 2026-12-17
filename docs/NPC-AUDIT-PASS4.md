# NPC audit - pass 4 on the v794 baseline (2026-12-17, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 4 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - face expressions and PersonFace attribute

- **Fault / gap:** faceOn placed every face's eyes and brows at the same height and People.build had no PersonFace attribute. Fix: faceOn offsets eye and mouth height per style (round, narrow, bright) and People.build stores PersonFace.
- **Test:** `scripts/test/test_npc_pass4_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
