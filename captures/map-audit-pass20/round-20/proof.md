# Map audit pass 20 round 20 (TEST ONLY)

- **Fault:** `CuttingHouse.start` ground rays could hit water or non-colliding parts, seating the bench at a wrong height.
- **Fix:** Both ground rays now set `IgnoreWater = true` and `RespectCanCollide = true` before the raycast; both copies match.
- **Focused test:** test_map_pass20_round20: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
