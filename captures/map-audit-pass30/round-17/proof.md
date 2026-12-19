# Map audit pass 30 round 17 (TEST ONLY)

- **Fault:** ItemVisuals.board reads item.mesh on a truthy non-table item, so a bad item errors the fallback board build.
- **Fix:** `ItemVisuals.board` now sets a non-table item to nil so the fallback board builds safely before the mesh check.
- **Focused test:** `test_map_pass30_round17` failed first then 1 test OK; proof `captures/map-audit-pass30/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
