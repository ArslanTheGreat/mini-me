# Map audit pass 25 round 18 (TEST ONLY)

- **Fault:** Village cavern: `VillageCavern.open_pocket` calls holder:FindFirstChild and concatenates tierId without type checks, so a bad holder or tier id errors the pocket open.
- **Fix:** Both `VillageCavern` copies now return false unless holder is an Instance and tierId is a string.
- **Focused test:** `test_map_pass25_round18` failed first then 1 test OK; proof `captures/map-audit-pass25/round-18/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
