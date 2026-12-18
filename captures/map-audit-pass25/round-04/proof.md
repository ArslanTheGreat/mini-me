# Map audit pass 25 round 04 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.owned` reads raw `p.inventory` on a non-table profile, so a corrupt profile errors the Gemkin owned list.
- **Fix:** `Growth.owned` now returns an empty list when `p` is not a table.
- **Focused test:** `test_map_pass25_round4` failed first then 1 test OK; proof `captures/map-audit-pass25/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
