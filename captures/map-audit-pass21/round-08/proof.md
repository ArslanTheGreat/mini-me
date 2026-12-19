# Map audit pass 21 round 08 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.copiesOf` returns the inventory copy value unvalidated, so a string, NaN, infinite or negative count reaches the row and upgrade check.
- **Fix:** `GemGrowth.copiesOf` now reads the value, requires a finite non-negative number and returns a whole `math.floor` count, else 0.
- **Focused test:** `test_map_pass21_round8` 1 test OK; proof `captures/map-audit-pass21/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
