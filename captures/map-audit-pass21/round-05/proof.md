# Map audit pass 21 round 05 (TEST ONLY)

- **Fault:** Ore spawn: `OreRevamp.respawnSeconds` calls `tonumber` on the raw `RespawnSeconds` attribute, so a non-number attribute errors node setup instead of using the 60 s default.
- **Fix:** `OreRevamp.respawnSeconds` now reads the attribute through `numberAttr` and keeps the finite positive fallback of 60.
- **Focused test:** `test_map_pass21_round5` 1 test OK; proof `captures/map-audit-pass21/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
