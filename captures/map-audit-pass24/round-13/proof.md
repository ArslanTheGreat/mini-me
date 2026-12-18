# Map audit pass 24 round 13 (TEST ONLY)

- **Fault:** Gemkin mining: `enduranceFactor` multiplies raw endurance config fields and divides by raw `ref`, so a bad config or tier reference errors a swing.
- **Fix:** `enduranceFactor` now sanitizes fullSeconds, fadeSeconds, floor, speed, base Endurance and worked seconds.
- **Focused test:** `test_map_pass24_round13` failed first then 1 test OK; proof `captures/map-audit-pass24/round-13/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
