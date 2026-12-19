# Map audit pass 29 round 04 (TEST ONLY)

- **Fault:** CuttingHouse.gradeNameFor trusts a non-table core and non-table gradeNames, so a bad core or config errors the grade lookup.
- **Fix:** `CuttingHouse.gradeNameFor` now uses a table gradeNames fallback and reads core.gradeName only from a table core.
- **Focused test:** `test_map_pass29_round4` failed first then 1 test OK; proof `captures/map-audit-pass29/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
