# Map audit pass 24 round 04 (TEST ONLY)

- **Fault:** Guide panel: `Guide.buy` writes `p.guide` through `or {}` on a non-table value, so a corrupt profile errors the page unlock write.
- **Fix:** `Guide.buy` now keeps a table `p.guide` or makes a new table before the unlock write.
- **Focused test:** `test_map_pass24_round4` failed first then 1 test OK; proof `captures/map-audit-pass24/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
