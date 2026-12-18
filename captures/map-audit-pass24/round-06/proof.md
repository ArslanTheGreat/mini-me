# Map audit pass 24 round 06 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.progress` indexes raw `C.steps[level+1]`, so a missing or non-table steps config errors the Gemkin progress read.
- **Fix:** `Growth.progress` now reads `steps` only from a table config, else an empty table.
- **Focused test:** `test_map_pass24_round6` failed first then 1 test OK; proof `captures/map-audit-pass24/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
