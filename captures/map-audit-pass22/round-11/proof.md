# Map audit pass 22 round 11 (TEST ONLY)

- **Fault:** Gemkin mining stats: `GemkinMine.levelOf` reads `G.minLevel` and `G.maxLevel` raw despite the stale-Config default promise, so a missing block errors every Gemkin stat line.
- **Fix:** `GemkinMine.levelOf` now defaults `minLevel` to 1, `maxLevel` to 100 and `C.maxLevel` to 1 when missing or non-finite.
- **Focused test:** `test_map_pass22_round11` failed first then 1 test OK; proof `captures/map-audit-pass22/round-11/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
