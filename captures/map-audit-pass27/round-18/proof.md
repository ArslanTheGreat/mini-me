# Map audit pass 27 round 18 (TEST ONLY)

- **Fault:** RusticForms.start uses a non-Folder HG_RusticLook as its root, so a wrong-class root errors the rustic forms build.
- **Fix:** `RusticForms.start` now replaces a non-Folder HG_RusticLook root with workspace.
- **Focused test:** `test_map_pass27_round18` failed first then 1 test OK; proof `captures/map-audit-pass27/round-18/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
