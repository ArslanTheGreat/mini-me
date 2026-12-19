# Map audit pass 22 round 05 (TEST ONLY)

- **Fault:** Warp pads: `HG_Warp.readableName` returns a non-string `WarpTo` attribute into `prompt.ObjectText`, so a boolean or number attribute errors `setupPad` and later pads never wire.
- **Fix:** `HG_Warp.readableName` now returns "Travel" for a non-string key before the readable-name table lookup.
- **Focused test:** `test_map_pass22_round5` failed first then 1 test OK; proof `captures/map-audit-pass22/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
