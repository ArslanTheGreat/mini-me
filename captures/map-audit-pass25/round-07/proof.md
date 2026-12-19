# Map audit pass 25 round 07 (TEST ONLY)

- **Fault:** Gemkin mining: `GemkinMine.conditionOf` calls `string.lower` on a non-string ability effect, so a corrupt roster effect errors the ability table build.
- **Fix:** `conditionOf` now lowers only a string effect, else an empty string.
- **Focused test:** `test_map_pass25_round7` failed first then 1 test OK; proof `captures/map-audit-pass25/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
