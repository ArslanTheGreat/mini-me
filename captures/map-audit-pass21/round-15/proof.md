# Map audit pass 21 round 15 (TEST ONLY)

- **Fault:** Deep Well arrival light delay: `ZoneLight` and `UndergroundLight` Heartbeats add `dt` into `accrued` without a finite guard, so a non-finite frame delta freezes the cave light refresh and fade on the landing view.
- **Fix:** Both `ZoneLight` copies and both `UndergroundLight` copies now reject a non-number, NaN, infinite or negative `dt` before `accrued += dt`, with no lighting value changed.
- **Focused test:** `test_map_pass21_round15` 2 tests OK; proof `captures/map-audit-pass21/round-15/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
