# Map audit pass 31 round 08 (TEST ONLY)

- **Fault:** FindTruth.report calls mod.finds on a non-string label or a bad module, so a bad report errors the truth check.
- **Fix:** `FindTruth.report` now returns 0 unless label is a string and mod is a table with a function finds before calling it.
- **Focused test:** `test_map_pass31_round8` failed first then 1 test OK; proof `captures/map-audit-pass31/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
