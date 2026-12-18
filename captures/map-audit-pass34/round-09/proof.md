# Map audit pass 34 round 09 (TEST ONLY)

- **Fault:** RusticShapes.seed reads XYZ on a bad Vector3, so a bad position errors the shape seed.
- **Fix:** `RusticShapes.seed` now returns 0 unless pos is a finite Vector3 before math.floor on its coordinates.
- **Focused test:** `test_map_pass34_round9` failed first then 1 test OK; proof `captures/map-audit-pass34/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
