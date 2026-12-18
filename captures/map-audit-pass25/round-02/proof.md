# Map audit pass 25 round 02 (TEST ONLY)

- **Fault:** Guide panel: `Guide.buy` compares raw price and wallet balance, so a non-number price or balance errors the buy handler or formats a bad line.
- **Fix:** `Guide.buy` now sanitizes price and balance to finite non-negative whole numbers before the compare and spend.
- **Focused test:** `test_map_pass25_round2` failed first then 1 test OK; proof `captures/map-audit-pass25/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
