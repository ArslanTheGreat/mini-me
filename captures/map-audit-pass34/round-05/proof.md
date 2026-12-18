# Map audit pass 34 round 05 (TEST ONLY)

- **Fault:** RusticForms.groundUnder casts a ray with bad coordinates or a non-Instance folder, so bad input errors the ground probe.
- **Fix:** `RusticForms.groundUnder` now returns nil unless x and z are finite numbers and treeFolder is an Instance before building RaycastParams.
- **Focused test:** `test_map_pass34_round5` failed first then 1 test OK; proof `captures/map-audit-pass34/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
