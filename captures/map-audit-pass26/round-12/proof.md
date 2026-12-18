# Map audit pass 26 round 12 (TEST ONLY)

- **Fault:** GreatTreeRoute `buildStops` loops raw `TreeRoute.stops` and formats raw id, name and pos, so a bad stops list errors the climb.
- **Fix:** `buildStops` now loops only a table stops list and only table stops with finite Vector3 pos, with safe text fields.
- **Focused test:** `test_map_pass26_round12` failed first then 1 test OK; proof `captures/map-audit-pass26/round-12/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
