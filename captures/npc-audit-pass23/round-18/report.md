# NPC audit pass 23 round 18 - TownFolk.cacheDoors guards the door Name read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.cacheDoors read d.Name raw after the BasePart check, so a failed door Name read could error the doorway scan.
- **Fix:** TownFolk.cacheDoors wraps the door Name read inside pcall and skips a failed name.
- **Proof method:** `scripts/test/test_npc_pass23_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round18.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
