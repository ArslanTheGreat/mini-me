# Map audit pass 23 round 02 (TEST ONLY)

- **Fault:** Map doors: `bindPads` checks only `if not key` on `WarpTo`, so a boolean or number attribute reaches `names[key]`/`Places[key]` and `ObjectText`, erroring pad setup.
- **Fix:** `bindPads` now skips any pad whose `WarpTo` is not a string (`if type(key) ~= "string" then continue end`).
- **Focused test:** `test_map_pass23_round2` failed first then 1 test OK; proof `captures/map-audit-pass23/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
