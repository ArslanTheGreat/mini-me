# Map audit pass 34 round 17 (TEST ONLY)

- **Fault:** RusticLook.freeAt queries a box with a bad CFrame, size or tolerance, so bad input errors the clearance check.
- **Fix:** `RusticLook.freeAt` now returns false, 0 unless cf is a CFrame, size is a Vector3 and tolerance is nil or a finite number before OverlapParams.
- **Focused test:** `test_map_pass34_round17` failed first then 1 test OK; proof `captures/map-audit-pass34/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
