# Map audit pass 24 round 08 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.share` multiplies raw `E.idleWorkRate` and `C.rateStep`, so a missing rate config errors the Gemkin share row.
- **Fix:** `Growth.share` now reads finite rate and step config numbers, else 0.
- **Focused test:** `test_map_pass24_round8` failed first then 1 test OK; proof `captures/map-audit-pass24/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
