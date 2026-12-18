# NPC audit pass 38 round 14 - People.build guards second malformed cfg warn inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build warned about an empty trimmed id raw, so a warn error could error the build.
- **Fix:** People.build wraps the second malformed cfg warn inside pcall.
- **Proof method:** `scripts/test/test_npc_pass38_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass38_round14.py` (fix commit `bb489eb91`; renumbered to pass 38 in `19b85044b` when origin closed pass 37)
- **Before fix:** exit 1 (baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass38/focused-pass38.log`)
- **Regression:** all NPC tests passed (`Ran 772 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round14_guard (scripts.test.test_npc_pass38_round14.NpcPass38Round14.test_round14_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
