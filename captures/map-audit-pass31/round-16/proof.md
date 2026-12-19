# Map audit pass 31 round 16 (TEST ONLY)

- **Fault:** BlockyBody.dress calls swap with a non-Instance character, so a bad character errors the dress check.
- **Fix:** `BlockyBody.dress` now returns false unless character is an Instance before calling BlockyBody.swap.
- **Focused test:** `test_map_pass31_round16` failed first then 1 test OK; proof `captures/map-audit-pass31/round-16/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
