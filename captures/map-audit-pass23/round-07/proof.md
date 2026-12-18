# Map audit pass 23 round 07 (TEST ONLY)

- **Fault:** Gemkin mining stats: `GemkinMine.rareChance` computes `(base or 0) * (1 + (swing.luck or 0))`, so a non-table swing or string base errors the rare roll.
- **Fix:** `GemkinMine.rareChance` now guards `base` and `swing.luck` as finite numbers before the clamp.
- **Focused test:** `test_map_pass23_round7` failed first then 1 test OK; proof `captures/map-audit-pass23/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
