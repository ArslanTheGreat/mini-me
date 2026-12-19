# Map audit pass 25 round 09 (TEST ONLY)

- **Fault:** Gemkin mining: `GemkinMine.cutsText` indexes raw `E.qualityHits`, `G.rateGrade` and `Config.gradeNames`, so a bad config errors the Gemkin card line.
- **Fix:** `GemkinMine.cutsText` now falls back for hits config, sanitizes the rate grade, checks progress and uses a safe grade name.
- **Focused test:** `test_map_pass25_round9` failed first then 1 test OK; proof `captures/map-audit-pass25/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
