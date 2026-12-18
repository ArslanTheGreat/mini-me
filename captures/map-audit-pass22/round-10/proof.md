# Map audit pass 22 round 10 (TEST ONLY)

- **Fault:** Deep Well load: `DeepWell` load calls raw `tonumber(data.dust)` and four more stored fields, so a boolean or table saved value throws during load.
- **Fix:** Both `DeepWell` copies now define `storedNumber(value)` (number or string only) and use it for `dust`, `pityA`, `pityS`, `pulls` and `refundOwed` before `safeWhole`.
- **Focused test:** `test_map_pass22_round10` failed first then 1 test OK; proof `captures/map-audit-pass22/round-10/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
