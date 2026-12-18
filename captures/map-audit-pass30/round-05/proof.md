# Map audit pass 30 round 05 (TEST ONLY)

- **Fault:** BibleSweep.insideSeam walks ancestors on a non-Instance part, so a bad part errors the seam check.
- **Fix:** `BibleSweep.insideSeam` now returns nil unless part is an Instance BasePart before the ancestor walk.
- **Focused test:** `test_map_pass30_round5` failed first then 1 test OK; proof `captures/map-audit-pass30/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
