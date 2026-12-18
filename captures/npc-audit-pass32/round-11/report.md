# NPC audit pass 32 round 11 - DeepWell buildPortal guards sign SurfaceGui inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildPortal created and attached the sign SurfaceGui raw, so a failed GUI could error the portal build.
- **Fix:** DeepWell buildPortal wraps sign SurfaceGui creation, style and parent inside pcall.
- **Proof method:** `scripts/test/test_npc_pass32_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass32_round11.py` (fix commit `7088b1fd1`)
- **Before fix:** exit 1 (`FAIL: test_round11_guard (scripts.test.test_npc_pass32_round11.NpcPass32Round11.test_round11_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass32/focused-pass32.log`)
- **Regression:** all NPC tests passed (`Ran 652 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round11_guard (scripts.test.test_npc_pass32_round11.NpcPass32Round11.test_round11_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
