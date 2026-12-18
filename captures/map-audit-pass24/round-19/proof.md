# Map audit pass 24 round 19 (TEST ONLY)

- **Fault:** Ore seams: `Ore.onMap` indexes `Config.Warp.Places` and calls `m:GetAttribute` without checking node or config tables, so a bad node errors the map check.
- **Fix:** `Ore.onMap` now requires an Instance node, table warp/Places config and a string map key before the place match.
- **Focused test:** `test_map_pass24_round19` failed first then 1 test OK; proof `captures/map-audit-pass24/round-19/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
