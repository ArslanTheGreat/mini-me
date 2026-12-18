# Map audit pass 25 round 11 (TEST ONLY)

- **Fault:** Ore seams: `OreRevamp.barFor` reads raw oreBar width/height, oreReach and oreArt rock, so a bad bar config errors the ore health bar build.
- **Fix:** `barFor` now guards the state table and aura width, height, reach and rock colour with safe fallbacks.
- **Focused test:** `test_map_pass25_round11` failed first then 1 test OK; proof `captures/map-audit-pass25/round-11/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
