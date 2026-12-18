# Map audit pass 31 round 11 (TEST ONLY)

- **Fault:** CreatureShells.build reads descendants on a non-Instance model or bad size, so bad input errors the neck build.
- **Fix:** `CreatureShells.build` now returns nil unless model is an Instance and size is a Vector3 before finding body and head parts.
- **Focused test:** `test_map_pass31_round11` failed first then 1 test OK; proof `captures/map-audit-pass31/round-11/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
