# Map audit pass 31 round 13 (TEST ONLY)

- **Fault:** CreatureSkin.dress calls GetAttribute on a non-Instance model or non-string kind, so bad input errors the creature skinning.
- **Fix:** `CreatureSkin.dress` now returns unless model is an Instance and kind is a string before reading the Skinned attribute.
- **Focused test:** `test_map_pass31_round13` failed first then 1 test OK; proof `captures/map-audit-pass31/round-13/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
