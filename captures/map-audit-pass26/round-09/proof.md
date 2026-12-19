# Map audit pass 26 round 09 (TEST ONLY)

- **Fault:** MineMap `floorAt` raycasts with no params, so water and non-colliding decor can hide or fake the tier floor bands.
- **Fix:** `MineMap` now uses a `FLOOR_RAY` with RespectCanCollide and IgnoreWater for every floor ray.
- **Focused test:** `test_map_pass26_round9` failed first then 1 test OK; proof `captures/map-audit-pass26/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
