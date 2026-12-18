# Map audit pass 20 round 15 (TEST ONLY)

- **Fault:** `TravelDoors.placeOnArrival` trusted `layout.arrival` and `layout.lookAt` as finite vectors, so a bad arrival layout could build a NaN CFrame.
- **Fix:** Added `finiteVector(v)` and return false before the ground ray when either vector is not a finite Vector3; both copies match.
- **Focused test:** test_map_pass20_round15: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
