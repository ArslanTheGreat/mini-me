# Map audit pass 31 round 12 (TEST ONLY)

- **Fault:** CreatureSkin.closest reads R/G/B on a non-Color3 base or non-table options, so bad input errors the creature colour match.
- **Fix:** `CreatureSkin.closest` now returns white unless base is a Color3 and options is a table, and returns base when options is empty before indexing options[1].
- **Focused test:** `test_map_pass31_round12` failed first then 1 test OK; proof `captures/map-audit-pass31/round-12/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
