# Pickaxe Feel Pass 79 proof notes (TEST ONLY)

- Goal: tool and tier switching in the carry and juice lane: tier swaps while carried, mid-swing and mid-air, Backpack equips, tool removed or destroyed while carried, a second non-pickaxe tool mid-swing, quick equip-unequip-equip.
- Fix commit: `578b36def`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (156114 B, sha256 `427d4642f523bbd6`) and `PickaxeJuiceClient.luau` (180037 B, sha256 `968bfce2953c1149`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.044s FAILED (failures=18, errors=1)`.
- After fix: `Ran 20 tests in 0.021s OK`; focused pickaxe `Ran 1901 tests in 2.766s OK (skipped=227)`; movement with base `Ran 65 tests in 0.522s OK`; count mirror 8929.
- Logs: `logs/fail-first.log`, `logs/pass79.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
