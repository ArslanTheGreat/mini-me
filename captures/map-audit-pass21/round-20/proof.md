# Map audit pass 21 round 20 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.owned` calls `tonumber(level)` on a raw `p.gemkin` value, which throws on a boolean or table level.
- **Fix:** `GemGrowth.owned` now checks `p.gemkin` is a table and calls `tonumber(level)` only for number or string levels, then requires a finite positive value.
- **Focused test:** `test_map_pass21_round20` 1 test OK; proof `captures/map-audit-pass21/round-20/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
