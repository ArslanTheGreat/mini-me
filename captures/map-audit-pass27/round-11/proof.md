# Map audit pass 27 round 11 (TEST ONLY)

- **Fault:** RusticShapes treats a non-boolean HG_TreeSpot attribute as a spot, so a string or number counts as a tree spot.
- **Fix:** `RusticShapes` now requires the boolean HG_TreeSpot == true for both tree spot checks.
- **Focused test:** `test_map_pass27_round11` failed first then 1 test OK; proof `captures/map-audit-pass27/round-11/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
