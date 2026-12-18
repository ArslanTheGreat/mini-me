# Map audit pass 29 round 08 (TEST ONLY)

- **Fault:** Clutter.blocked trusts a non-Vector3 pos and raw Roster.placed and Roster.spot, so bad input errors the clutter placement.
- **Fix:** `Clutter.blocked` now refuses non-Vector3 pos, guards corridor tables and calls Roster functions only when present with Vector3 spots.
- **Focused test:** `test_map_pass29_round8` failed first then 1 test OK; proof `captures/map-audit-pass29/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
