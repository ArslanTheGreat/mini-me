# Map audit pass 23 round 10 (TEST ONLY)

- **Fault:** Deep Well rewards: `DeepWell.addDust` calls raw `tonumber(amount)`, so a boolean or table reward amount throws the payout path.
- **Fix:** Both `DeepWell` copies now call `tonumber(amount)` only for a number or string amount.
- **Focused test:** `test_map_pass23_round10` failed first then 1 test OK; proof `captures/map-audit-pass23/round-10/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
