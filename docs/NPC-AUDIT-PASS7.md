# NPC audit - pass 7 on the v794 baseline (2026-12-17, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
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

<!-- NEXT-ROUND -->
