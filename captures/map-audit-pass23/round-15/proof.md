# Map audit pass 23 round 15 (TEST ONLY)

- **Fault:** Ore team assign: `OreRevamp.assign` reads `p.idle` and `idle.copies` raw, so a bad profile errors team assignment.
- **Fix:** `OreRevamp.assign` now returns false for a non-table profile or non-table `idle`/`idle.copies`.
- **Focused test:** `test_map_pass23_round15` failed first then 1 test OK; proof `captures/map-audit-pass23/round-15/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
