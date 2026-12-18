# Map audit pass 24 round 09 (TEST ONLY)

- **Fault:** Gemkin panel: `GemGrowth.row` copies raw `C.maxLevel`, `C.rateStep` and `C.refillStep` into the screen row, so a bad outfitters config errors the card.
- **Fix:** `Growth.row` now sanitizes maxLevel, rateStep and refillStep before the row fields.
- **Focused test:** `test_map_pass24_round9` failed first then 1 test OK; proof `captures/map-audit-pass24/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
