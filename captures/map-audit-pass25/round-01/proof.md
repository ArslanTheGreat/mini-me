# Map audit pass 25 round 01 (TEST ONLY)

- **Fault:** Guide panel: `Guide.state` loops raw `Guidebook.floorOrder`, so a missing or non-table page order errors the guidebook screen.
- **Fix:** `Guide.state` now loops a table `order` only, else an empty table.
- **Focused test:** `test_map_pass25_round1` failed first then 1 test OK; proof `captures/map-audit-pass25/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
