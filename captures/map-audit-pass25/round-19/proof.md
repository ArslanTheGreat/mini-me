# Map audit pass 25 round 19 (TEST ONLY)

- **Fault:** Map doors: `TravelDoors.placeOnArrival` calls char:FindFirstChild and reads layout.arrival without checking char or layout, so a bad arrival errors the map walk-in.
- **Fix:** Both `TravelDoors` copies now return false unless char is an Instance and layout is a table.
- **Focused test:** `test_map_pass25_round19` failed first then 1 test OK; proof `captures/map-audit-pass25/round-19/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
