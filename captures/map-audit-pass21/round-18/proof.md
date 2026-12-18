# Map audit pass 21 round 18 (TEST ONLY)

- **Fault:** Cutting House bench: `CuttingHouse.gradeNameFor` and `rateFor` call `tonumber` on raw `gradeBonus` and `core.tier`, which throw on a boolean or table value.
- **Fix:** Both `CuttingHouse` copies now define `safeNumber(value, fallback)` (number or string only, finite) and use it for `gradeBonus` and `core.tier`.
- **Focused test:** `test_map_pass21_round18` 1 test OK; proof `captures/map-audit-pass21/round-18/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
