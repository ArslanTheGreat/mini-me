# Map audit pass 20 round 16 (TEST ONLY)

- **Fault:** `TravelDoors.joinSource` accepted a NaN or fractional teleport source id from teleport data or `SourcePlaceId`, poisoning `BETA_ArrivalFrom`.
- **Fix:** Added `sourceId(value)` with finite non-negative whole fallback 0 and used it for both source reads in both copies.
- **Focused test:** test_map_pass20_round16: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
