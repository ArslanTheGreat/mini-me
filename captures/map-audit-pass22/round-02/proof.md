# Map audit pass 22 round 02 (TEST ONLY)

- **Fault:** Map doors: a reused door model (`Door_<key>`) with no `TravelPrompt` is returned as is, so `Doors.start` finds no prompt and the door stays dead on the map.
- **Fix:** `HG_TravelDoors.buildDoor` now checks the existing model for a `TravelPrompt`; when it is missing or not a `ProximityPrompt`, it creates and parents a fresh prompt on the `Handle`, `Panel` or `Sill` BasePart.
- **Focused test:** `test_map_pass22_round2` failed first then 1 test OK; proof `captures/map-audit-pass22/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
