# Map audit pass 21 round 11 (TEST ONLY)

- **Fault:** Door arrivals: `TravelDoors.joinSource` calls `tonumber` on `tele.from` and `data.SourcePlaceId`; a boolean or table teleport value throws before `sourceId` can sanitise it.
- **Fix:** Both `TravelDoors` copies now read source ids through `safeTonumber(value, fallback)` that accepts number or string only, then keep the existing finite guard and `sourceId(from)` sanitise.
- **Focused test:** `test_map_pass21_round11` 1 test OK; proof `captures/map-audit-pass21/round-11/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
