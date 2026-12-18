# NPC audit pass 22 round 03 - TalkBox.panelOpen guards the playerGui EdgeMenu attribute read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.panelOpen read playerGui EdgeMenu raw, so a bad attribute read could error the watch loop and leave the box open.
- **Fix:** TalkBox.panelOpen wraps the playerGui EdgeMenu attribute read inside pcall and uses nil on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round03.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Follow-up:** `923b75e64` keeps the existing `local edge = playerGui:GetAttribute("EdgeMenu")` pin line inside the pcall; `test_world_pass7_round11` stays green.
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
