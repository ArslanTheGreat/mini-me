# Map audit pass 24 round 20 (TEST ONLY)

- **Fault:** Village cavern: `Cavern.reset` calls `holder:FindFirstChild` and `holder:SetAttribute` without an Instance check, so a bad holder errors the seam reset.
- **Fix:** Both `VillageCavern` copies now return 0 when `holder` is not an Instance before the reset.
- **Focused test:** `test_map_pass24_round20` failed first then 1 test OK; proof `captures/map-audit-pass24/round-20/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
