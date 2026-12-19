# Map audit pass 31 round 03 (TEST ONLY)

- **Fault:** FallSave.spotName reads Magnitude on a non-Vector3 or non-finite point, so a bad point errors the ground name lookup.
- **Fix:** `FallSave.spotName` now returns unnamed ground unless pos is a finite Vector3 before the spot loop.
- **Focused test:** `test_map_pass31_round3` failed first then 1 test OK; proof `captures/map-audit-pass31/round-03/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
