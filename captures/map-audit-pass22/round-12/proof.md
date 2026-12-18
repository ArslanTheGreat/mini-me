# Map audit pass 22 round 12 (TEST ONLY)

- **Fault:** Gemkin mining stats: `GemkinMine.stats` multiplies raw `s.Power`, `s.Speed`, `s.Luck` and `s.Endurance`, so a missing or non-number stat field errors an ore swing.
- **Fix:** `GemkinMine.stats` now reads each stat through a local `stat(name)` helper that returns 0 for missing, non-number, NaN or infinite values.
- **Focused test:** `test_map_pass22_round12` failed first then 1 test OK; proof `captures/map-audit-pass22/round-12/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
