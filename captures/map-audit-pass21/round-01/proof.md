# Map audit pass 21 round 01 (TEST ONLY)

- **Fault:** Lost Meridian return pad boot: `HG_ReturnToTown` waits forever on `HG_Beta_Link`/`ReturnPad`/`ReturnPrompt` and reads `DisplayName.Value` without a class check, so a missing or broken info value hangs or errors the pad script before it wires.
- **Fix:** `HG_ReturnToTown` now uses a bounded `waitFor(parent, name, seconds)` helper, checks the prompt is a `ProximityPrompt`, reads `DisplayName` only from a `StringValue` and falls back to "Lost Meridian".
- **Focused test:** `test_map_pass21_round1` 1 test OK; proof `captures/map-audit-pass21/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
