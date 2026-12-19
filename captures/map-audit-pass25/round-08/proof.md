# Map audit pass 25 round 08 (TEST ONLY)

- **Fault:** Gemkin mining: `GemkinMine.clearWork` indexes `workedByOre` with a nil ore, so a nil respawn or reset errors the endurance store clear.
- **Fix:** `GemkinMine.clearWork` now returns early when `ore` is nil.
- **Focused test:** `test_map_pass25_round8` failed first then 1 test OK; proof `captures/map-audit-pass25/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
