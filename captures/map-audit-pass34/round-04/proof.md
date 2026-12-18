# Map audit pass 34 round 04 (TEST ONLY)

- **Fault:** RusticForms.buildTree trusts bad centre, scale, parent or spot name, so bad input errors or builds from bad numbers.
- **Fix:** `RusticForms.buildTree` now returns unless centre is a finite Vector3, scale and s are finite numbers, parent is an Instance and spotName is nil or a string.
- **Focused test:** `test_map_pass34_round4` failed first then 1 test OK; proof `captures/map-audit-pass34/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
