# Map audit pass 34 round 10 (TEST ONLY)

- **Fault:** RusticShapes.crown reads XYZ on bad pos, size or seed, so bad input errors the crown build.
- **Fix:** `RusticShapes.crown` now returns unless pos and size are finite Vector3s and s is a finite number before math.max on size.
- **Focused test:** `test_map_pass34_round10` failed first then 1 test OK; proof `captures/map-audit-pass34/round-10/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
