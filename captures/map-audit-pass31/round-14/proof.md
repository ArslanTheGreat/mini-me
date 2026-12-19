# Map audit pass 31 round 14 (TEST ONLY)

- **Fault:** BlockyBody.withBlockyLook writes Shirt and Pants on a bad description, so a bad value errors the body look build.
- **Fix:** `BlockyBody.withBlockyLook` now returns desc unless desc is an Instance HumanoidDescription before the asset checks and writes.
- **Focused test:** `test_map_pass31_round14` failed first then 1 test OK; proof `captures/map-audit-pass31/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
