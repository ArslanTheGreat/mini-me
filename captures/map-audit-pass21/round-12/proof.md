# Map audit pass 21 round 12 (TEST ONLY)

- **Fault:** Door cooldown: both `TravelDoors` copies copy `Warp.CooldownSeconds` raw into `Cfg.cooldown`, so a string, boolean, NaN or non-positive config value breaks the comparison.
- **Fix:** Both `TravelDoors` copies now define `cooldownSeconds(value)` with a number or string type check, finite positive clamp and an 8 s fallback, and set `cooldown = cooldownSeconds(Warp.CooldownSeconds)`.
- **Focused test:** `test_map_pass21_round12` 1 test OK; proof `captures/map-audit-pass21/round-12/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
