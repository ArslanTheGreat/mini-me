# NPC audit pass 45 round 05 - TalkBox stays open over the gear panel

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox panel list had HG_Bag, HG_Gems and HG_Shop but not GearGui, so the talk box stayed open over the gear panel.
- **Fix:** GearGui is added to the panels list so the talk box closes while gear is open.
- **Proof method:** `scripts/test/test_npc_pass45_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round05.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round05_fault (scripts.test.test_npc_pass45_round05.NpcPass45Round05.test_round05_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
