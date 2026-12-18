# Map audit pass 24 round 18 (TEST ONLY)

- **Fault:** Ore seams: `OreRevamp.fractionOf` compares raw `s.seamHealth` and `s.health`, so a non-table state or bad health errors every hit bar update.
- **Fix:** `fractionOf` now checks the state table and both health fields as finite numbers before the clamp.
- **Focused test:** `test_map_pass24_round18` failed first then 1 test OK; proof `captures/map-audit-pass24/round-18/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
