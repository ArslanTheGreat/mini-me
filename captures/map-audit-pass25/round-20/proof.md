# Map audit pass 25 round 20 (TEST ONLY)

- **Fault:** Map doors: `TravelDoors.Doors.start` indexes raw `Cfg.byPlace` and reads layout.doors without table checks, so a bad door config errors the map door build.
- **Fix:** Both `TravelDoors` copies now use a table byPlace map and require a table layout with a table doors list.
- **Focused test:** `test_map_pass25_round20` failed first then 1 test OK; proof `captures/map-audit-pass25/round-20/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
