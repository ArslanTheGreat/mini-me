# Map audit pass 23 round 06 (TEST ONLY)

- **Fault:** Gemkin mining stats: `GemkinMine.swingCycle` multiplies raw `Speed` and divides by raw `ref`, so a missing or non-number Speed or tier reference errors the swing beat.
- **Fix:** `GemkinMine.swingCycle` now reads `rawSpeed` from the stats row, uses 0 unless it is a finite number, and uses 20 for a bad tier reference.
- **Focused test:** `test_map_pass23_round6` failed first then 1 test OK; proof `captures/map-audit-pass23/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
