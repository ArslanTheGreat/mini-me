# Map audit pass 22 round 20 (TEST ONLY)

- **Fault:** Spawn and vault floor edges: `FindGround.solidGroundAt` builds an overlap box from raw `at`, `top` and `reach`, so a non-finite point or non-positive reach can build a bad floor query.
- **Fix:** Both `FindGround` copies now define `finiteNumber` and return false from `solidGroundAt` for a non-Vector3/non-finite point, non-finite `top`/`reach`, or `reach <= 0`.
- **Focused test:** `test_map_pass22_round20` failed first then 1 test OK; proof `captures/map-audit-pass22/round-20/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
