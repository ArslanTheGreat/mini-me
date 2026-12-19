# Map audit pass 33 round 19 (TEST ONLY)

- **Fault:** RusticFinish.plant reads XYZ on a bad pos, size or seed value, so bad input errors the plant plate build.
- **Fix:** `RusticFinish.plant` now returns unless pos and size are finite Vector3s and s is a finite number before math.max on size.
- **Focused test:** `test_map_pass33_round19` failed first then 1 test OK; proof `captures/map-audit-pass33/round-19/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
