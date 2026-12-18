# Map audit pass 23 round 20 (TEST ONLY)

- **Fault:** Spawn sign: `VillageCavern` casts a present `HG_Spawn` to BasePart without a class check, so a non-BasePart spawn prop errors the quest marker build.
- **Fix:** Both `VillageCavern` copies now use `spawn` only when `sp` is a BasePart, else the fallback 4000/0/812 coordinates.
- **Focused test:** `test_map_pass23_round20` failed first then 1 test OK; proof `captures/map-audit-pass23/round-20/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
