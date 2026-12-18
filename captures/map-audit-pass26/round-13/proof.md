# Map audit pass 26 round 13 (TEST ONLY)

- **Fault:** RouteScan.run treats any truthy fill value as fill and scans with no collide or water params, so decor or water can count as floor and a non-boolean fills.
- **Fix:** `RouteScan.run` now accepts only `fill == true` and sets RespectCanCollide and IgnoreWater on each scan ray.
- **Focused test:** `test_map_pass26_round13` failed first then 1 test OK; proof `captures/map-audit-pass26/round-13/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
