# Map audit pass 31 round 06 (TEST ONLY)

- **Fault:** FallRig.plate writes part properties for a bad parent, name, size, position or colour, so bad input errors the fall rig build.
- **Fix:** `FallRig.plate` now returns nil unless parent is an Instance, name is a string, size and position are Vector3 and colour is a Color3.
- **Focused test:** `test_map_pass31_round6` failed first then 1 test OK; proof `captures/map-audit-pass31/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
