# Map audit pass 29 round 03 (TEST ONLY)

- **Fault:** Hoverboard.unequip reads Character on a non-Instance player, so a bad player errors the dismount.
- **Fix:** `Hoverboard.unequip` now returns false unless player is an Instance before reading Character.
- **Focused test:** `test_map_pass29_round3` failed first then 1 test OK; proof `captures/map-audit-pass29/round-03/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
