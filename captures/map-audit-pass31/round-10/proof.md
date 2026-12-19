# Map audit pass 31 round 10 (TEST ONLY)

- **Fault:** CreatureShells.firstPart calls FindFirstChild on a non-Instance model or non-table names, so bad input errors the shell part search.
- **Fix:** `CreatureShells.firstPart` now returns nil unless model is an Instance and names is a table before scanning names.
- **Focused test:** `test_map_pass31_round10` failed first then 1 test OK; proof `captures/map-audit-pass31/round-10/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
