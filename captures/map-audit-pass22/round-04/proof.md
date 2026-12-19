# Map audit pass 22 round 04 (TEST ONLY)

- **Fault:** Map return gate: `bindPads` reads `entrance.Position` for the Wellmouth duplicate check without checking `ReturnPad` is a BasePart, so a bad `ReturnPad` errors and aborts all pad setup.
- **Fix:** `bindPads` now uses `entrancePart` only when `ReturnPad` is a BasePart for the duplicate distance check.
- **Focused test:** `test_map_pass22_round4` failed first then 1 test OK; proof `captures/map-audit-pass22/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
