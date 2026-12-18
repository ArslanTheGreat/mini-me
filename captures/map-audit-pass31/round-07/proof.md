# Map audit pass 31 round 07 (TEST ONLY)

- **Fault:** FindTruth.nearPart does vector math on a bad or non-finite point or a non-string name, so a bad find errors the truth report.
- **Fix:** `FindTruth.nearPart` now returns nil, math.huge unless pos is a finite Vector3 and name is a string before scanning descendants.
- **Focused test:** `test_map_pass31_round7` failed first then 1 test OK; proof `captures/map-audit-pass31/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
