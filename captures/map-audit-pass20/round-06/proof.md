# Map audit pass 20 round 06 (TEST ONLY)

- **Fault:** `OreNodes.dress` never wrote a `Pick` default from `pickByGrade` and trusted present `Pick` / `Hits` attributes with NaN, infinite, zero or fractional values.
- **Fix:** Added `validCount` (finite positive whole number with fallback), wrote the default `Pick` from `Config.economy.pickByGrade[number]` when nil, and sanitized `Pick` and `Hits` in BETA and the map copy.
- **Focused test:** test_map_pass20_round6: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
