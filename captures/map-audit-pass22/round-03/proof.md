# Map audit pass 22 round 03 (TEST ONLY)

- **Fault:** Map return gate: `HG_TravelDoors.bindPads` connects `back.Triggered` when `ReturnPrompt` is any object, so a non-ProximityPrompt child errors `bindPads` and no warp pad gets wired.
- **Fix:** `bindPads` now clears `back` to nil unless it is a `ProximityPrompt` before connecting the return pad.
- **Focused test:** `test_map_pass22_round3` failed first then 1 test OK; proof `captures/map-audit-pass22/round-03/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
