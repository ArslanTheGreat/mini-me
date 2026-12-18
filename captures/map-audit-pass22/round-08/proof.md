# Map audit pass 22 round 08 (TEST ONLY)

- **Fault:** Bag view: `GemGrowth.bag` loops `p.cores` and reads each core as a table, so a non-table core entry errors the bag listing.
- **Fix:** `Growth.bag` now iterates `p.cores` only when it is a table, skips non-table cores and checks `core.grade` is a number before the grade-name lookup.
- **Focused test:** `test_map_pass22_round8` failed first then 1 test OK; proof `captures/map-audit-pass22/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
