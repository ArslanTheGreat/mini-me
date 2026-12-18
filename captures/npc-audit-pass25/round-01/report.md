# NPC audit pass 25 round 01 - TalkBox.build guards the catcher, close and more Activated connections inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.build connected the catcher, shared close button and more button Activated handlers raw, so a failed connection could error the whole talk box build.
- **Fix:** TalkBox.build wraps the catcher, shared close and more Activated connections inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round01.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
