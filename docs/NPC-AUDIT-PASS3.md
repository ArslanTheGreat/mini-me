# NPC audit - pass 3 on the v794 baseline (2026-12-17, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 3 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - area tags and PersonArea attribute

- **Fault / gap:** TownFolk configs had no area tag and People.build wrote no PersonArea attribute, so NPCs could not be dressed or placed by area. Fix: all nine folk carry shop/plaza/well/forge/street area tags and People.build sets PersonArea, defaulting to town.
- **Test:** `scripts/test/test_npc_pass3_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 2 - unique classic outfits across town and Deep Well

- **Fault / gap:** TownFolk walker_two reused fighter's shirt 6714776044 and pants 4128128295, so two people shared one classic outfit. Fix: walker_two now wears pants 5346881935, giving all eleven people unique shirt+pants pairs inside the allowed classic ids.
- **Test:** `scripts/test/test_npc_pass3_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
