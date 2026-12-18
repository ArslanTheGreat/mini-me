# Map audit pass 25 round 03 (TEST ONLY)

- **Fault:** Guide panel: `Guide.giveStarter` reads raw `Config.Gemkin.guidebook`, so a missing Gemkin config errors the free first girl grant.
- **Fix:** `Guide.giveStarter` now reads guidebook only from table Gemkin and guidebook config, else empty tables and the mica fallback.
- **Focused test:** `test_map_pass25_round3` failed first then 1 test OK; proof `captures/map-audit-pass25/round-03/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
