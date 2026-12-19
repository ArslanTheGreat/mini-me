# Map audit pass 26 round 01 (TEST ONLY)

- **Fault:** SeamRush boot reads raw `Config.economy.rushPay`, so a missing economy or rushPay table errors the rush setup and start print.
- **Fix:** `SeamRush.PAY` now uses a table economy config and falls back to the real pay table timber 30, dark 45, vault 75, village 30.
- **Focused test:** `test_map_pass26_round1` failed first then 1 test OK; proof `captures/map-audit-pass26/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
