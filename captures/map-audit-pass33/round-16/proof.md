# Map audit pass 33 round 16 (TEST ONLY)

- **Fault:** MineMap.floorAt casts a ray with bad or non-finite coordinates, so bad input errors the floor probe.
- **Fix:** `MineMap.floorAt` now returns nil unless x, z and fromY are finite numbers before workspace:Raycast.
- **Focused test:** `test_map_pass33_round16` failed first then 1 test OK; proof `captures/map-audit-pass33/round-16/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
