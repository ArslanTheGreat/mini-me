# Map audit pass 27 round 17 (TEST ONLY)

- **Fault:** RusticForms.folder reuses a wrong-class folder and uses raw parent, so a non-Folder child errors the folder build.
- **Fix:** `RusticForms.folder` now uses an Instance base else workspace, destroys a wrong-class folder and makes a Folder.
- **Focused test:** `test_map_pass27_round17` failed first then 1 test OK; proof `captures/map-audit-pass27/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
