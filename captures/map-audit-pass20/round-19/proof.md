# Map audit pass 20 round 19 (TEST ONLY)

- **Fault:** `GirlCardsClient.drawEdge` rejected NaN and below-1 viewport height but did not reject infinite height, so an infinite `ViewportSize.Y` reached the edge slot calculation.
- **Fix:** Added a `math.abs(viewH) == math.huge` fallback to 480 immediately after the existing NaN/low guard, before `fitSlots`; both copies match.
- **Focused test:** test_map_pass20_round19: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
