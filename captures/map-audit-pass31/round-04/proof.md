# Map audit pass 31 round 04 (TEST ONLY)

- **Fault:** FallSave.rescue reads rec.cf and root positions on bad player, root, record or character inputs, so a bad record errors the rescue.
- **Fix:** `FallSave.rescue` now returns nil unless player, root and character are Instances and rec is a table with a CFrame rec.cf before reading positions.
- **Focused test:** `test_map_pass31_round4` failed first then 1 test OK; proof `captures/map-audit-pass31/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
