# Map audit pass 31 round 15 (TEST ONLY)

- **Fault:** BlockyBody.swap reads Parent on a non-Instance character, so a bad character errors the R6 body swap.
- **Fix:** `BlockyBody.swap` now returns nil unless character is an Instance before reading Parent.
- **Focused test:** `test_map_pass31_round15` failed first then 1 test OK; proof `captures/map-audit-pass31/round-15/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
