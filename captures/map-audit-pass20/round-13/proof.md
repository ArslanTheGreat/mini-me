# Map audit pass 20 round 13 (TEST ONLY)

- **Fault:** `SeamRush.freeSpot` trusted non-finite tier width, z-range or floor values and could return a NaN rush spot.
- **Fix:** Added a local finite helper, reject non-finite or too-narrow tiers, and skip generated spots with any non-finite component; both copies match.
- **Focused test:** test_map_pass20_round13: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
