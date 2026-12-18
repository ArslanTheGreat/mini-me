# Map audit pass 22 round 01 (TEST ONLY)

- **Fault:** Map doors: `HG_TravelDoors` calls `require(folder:WaitForChild("Save"))` unbounded and treats a missing `Save` as a failed write, so map places without the Save module hang at boot or always refuse travel with "Could not save. Travel paused."
- **Fix:** `HG_TravelDoors` now loads `Save` optionally inside `pcall` with `WaitForChild("Save", 5)` and skips the save step when `Save` is nil, like the shared door script; BETA still saves before travel.
- **Focused test:** `test_map_pass22_round1` failed first then 1 test OK; proof `captures/map-audit-pass22/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
