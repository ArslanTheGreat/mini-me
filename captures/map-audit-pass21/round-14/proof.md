# Map audit pass 21 round 14 (TEST ONLY)

- **Fault:** Warp pads: `HG_Warp.cooldownSeconds` calls `tonumber` on a raw `CooldownSeconds` config value, which throws on a boolean or table value.
- **Fix:** `HG_Warp.cooldownSeconds` now reads the value, calls `tonumber` only for number or string values and keeps the 8 s fallback.
- **Focused test:** `test_map_pass21_round14` 1 test OK; proof `captures/map-audit-pass21/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
