# Map audit pass 32 round 09 (TEST ONLY)

- **Fault:** Inventory.equip trusts a bad player or item id, so bad input errors the equip.
- **Fix:** `Inventory.equip` now returns false, Bad request unless player is an Instance and itemId is a string before the ownership check.
- **Focused test:** `test_map_pass32_round9` failed first then 1 test OK; proof `captures/map-audit-pass32/round-09/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
