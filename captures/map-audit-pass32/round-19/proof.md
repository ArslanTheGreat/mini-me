# Map audit pass 32 round 19 (TEST ONLY)

- **Fault:** GreatTreeRoute.part writes part properties for a bad name, CFrame, size, colour or material, so bad input errors the route build.
- **Fix:** `GreatTreeRoute.part` now returns nil unless name is a string, cf is a CFrame, size is a Vector3, colour is a Color3 and material is nil or an EnumItem before creating the part.
- **Focused test:** `test_map_pass32_round19` failed first then 1 test OK; proof `captures/map-audit-pass32/round-19/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
