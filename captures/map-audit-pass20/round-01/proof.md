# Map audit pass 20 round 01 (TEST ONLY)

- **Fault:** Deep Well arrival light delay: `HG_DeepGate.send` moved a player with no pre-stream, and `ZoneLight.refresh` did not exist (the gate called a nil refresh), while `ZoneLight` cast `HumanoidRootPart` to `BasePart` without checking its class.
- **Fix:** `ZoneLight` (BETA and map) now has `update(applyDay)` and `ZoneLight.refresh()`, checks `root and root:IsA("BasePart")`, and writes no `Lighting` property; `HG_DeepGate.send` calls `RequestStreamAroundAsync(pos, 4)` before the move and `refreshZone()` after it.
- **Focused test:** test_map_pass20_round1: 2 tests, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
