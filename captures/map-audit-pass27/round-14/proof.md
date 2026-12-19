# Map audit pass 27 round 14 (TEST ONLY)

- **Fault:** RusticForms.trees calls raw TreeSpots.seed and spotsFor and uses the result as a table, so a bad module errors the tree pass.
- **Fix:** `RusticForms.trees` now calls seed and spotsFor only when they are functions and uses only a table spot list.
- **Focused test:** `test_map_pass27_round14` failed first then 1 test OK; proof `captures/map-audit-pass27/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
