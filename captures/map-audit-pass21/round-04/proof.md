# Map audit pass 21 round 04 (TEST ONLY)

- **Fault:** Grade III ore nodes: `OreRevamp.qualityOf` calls `tonumber` on raw `Quality` and `GradeNumber` attributes, which throws on a boolean or table attribute instead of using the grade fallback.
- **Fix:** `OreRevamp` now has `numberAttr(v)` (number or string only) and uses it for `Quality` and the `GradeNumber` fallback before the `Grade` letter fallback.
- **Focused test:** `test_map_pass21_round4` 1 test OK; proof `captures/map-audit-pass21/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
