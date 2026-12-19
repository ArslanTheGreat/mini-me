# Map audit pass 31 round 17 (TEST ONLY)

- **Fault:** HG_ReturnToTown.waitFor calls WaitForChild with a non-string name or bad seconds, so a bad call errors the return link lookup.
- **Fix:** `HG_ReturnToTown.waitFor` keeps its existing parent Instance guard and now returns nil for a non-string name and replaces bad or infinite seconds with 5 before WaitForChild.
- **Focused test:** `test_map_pass31_round17` failed first then 1 test OK; proof `captures/map-audit-pass31/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map-only modules were changed in `projects/hidden-gems/Server`.
