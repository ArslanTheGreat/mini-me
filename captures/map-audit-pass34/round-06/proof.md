# Map audit pass 34 round 06 (TEST ONLY)

- **Fault:** RusticForms.hide writes Transparency, CastShadow and an attribute on a non-Instance part, so a bad part errors the hide step.
- **Fix:** `RusticForms.hide` now returns unless part is an Instance before writing the old-look hide properties.
- **Focused test:** `test_map_pass34_round6` failed first then 1 test OK; proof `captures/map-audit-pass34/round-06/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
