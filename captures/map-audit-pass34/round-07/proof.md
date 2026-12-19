# Map audit pass 34 round 07 (TEST ONLY)

- **Fault:** RusticShapes.spotTrunk compares a non-string spot name against HG_SpotId, so a bad name can never match cleanly.
- **Fix:** `RusticShapes.spotTrunk` now returns nil unless spotName is a string before scanning trunks.
- **Focused test:** `test_map_pass34_round7` failed first then 1 test OK; proof `captures/map-audit-pass34/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
