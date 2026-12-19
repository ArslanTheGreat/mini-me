# Map audit pass 27 round 08 (TEST ONLY)

- **Fault:** RusticFinish.sweep builds into a destroyed folder, so the sweep pass places parts with no parent.
- **Fix:** `RusticFinish.sweep` now returns when folder is missing or has no parent.
- **Focused test:** `test_map_pass27_round8` failed first then 1 test OK; proof `captures/map-audit-pass27/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
