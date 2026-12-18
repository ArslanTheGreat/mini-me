# Map audit pass 24 round 15 (TEST ONLY)

- **Fault:** Warp pads: `HG_Warp.onTriggered` indexes `Config.Warp.Places` without checking it is a table, so a bad warp config errors the pad route check.
- **Fix:** `HG_Warp.onTriggered` now uses `places` only when `warp.Places` is a table, else an empty table.
- **Focused test:** `test_map_pass24_round15` failed first then 1 test OK; proof `captures/map-audit-pass24/round-15/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
