# Map audit pass 27 round 03 (TEST ONLY)

- **Fault:** HoleGrid.slabAt indexes raw point, parent and region name, so a bad slab query errors the grid floor build.
- **Fix:** `HoleGrid.slabAt` now requires a Vector3 point and Instance parent and sanitizes the folder region name to a string.
- **Focused test:** `test_map_pass27_round3` failed first then 1 test OK; proof `captures/map-audit-pass27/round-03/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
