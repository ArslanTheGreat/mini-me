# Map audit pass 20 round 04 (TEST ONLY)

- **Fault:** Map `FloorPatch` ran the BETA-only spawn pad and vault plinth route in Hollow Lanterns and Lost Meridian, adding stray floor slabs at BETA coordinates on map walks.
- **Fix:** Map `FloorPatch.start` now returns early when `HG_Beta_PlaceInfo.MapKey` is present and not `BETA`; the BETA copy keeps its floor route.
- **Focused test:** test_map_pass20_round4: 2 tests, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
