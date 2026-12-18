# NPC audit pass 35 round 01 - TalkBox.build guards screen creation, naming and config inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build created and configured the talk ScreenGui raw, so a failed screen build could error before the catcher and box were built.
- **Fix:** TalkBox.build wraps screen creation, naming and config inside pcall.
- **Proof method:** `scripts/test/test_npc_pass35_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass35_round01.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
