# Map audit pass 31 round 20 (TEST ONLY)

- **Fault:** OreBreak.plain writes part properties on a bad part or colour, so bad input errors the ore break dressing.
- **Fix:** `OreBreak.plain` now returns p unless p is an Instance BasePart and colour is a Color3 before writing part properties.
- **Focused test:** `test_map_pass31_round20` failed first then 1 test OK; proof `captures/map-audit-pass31/round-20/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
