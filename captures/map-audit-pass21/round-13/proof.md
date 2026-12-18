# Map audit pass 21 round 13 (TEST ONLY)

- **Fault:** Door start print: both `TravelDoors` copies call `tonumber` on the raw `ClearHeight` attribute while starting doors, so a non-number attribute can abort the door loop.
- **Fix:** Both `TravelDoors` copies now read `ClearHeight` through `safeTonumber(model:GetAttribute("ClearHeight"), 0)`.
- **Focused test:** `test_map_pass21_round13` 1 test OK; proof `captures/map-audit-pass21/round-13/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
