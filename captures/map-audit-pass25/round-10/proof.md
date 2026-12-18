# Map audit pass 25 round 10 (TEST ONLY)

- **Fault:** Ore seams: `OreRevamp.paleOf` indexes raw `E.oreArt.tints` and passes any value to Lerp, so a bad tint errors the ore health bar colour.
- **Fix:** `paleOf` now checks the oreArt and tints tables and uses BAR_PALE unless the tint is a Color3.
- **Focused test:** `test_map_pass25_round10` failed first then 1 test OK; proof `captures/map-audit-pass25/round-10/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
