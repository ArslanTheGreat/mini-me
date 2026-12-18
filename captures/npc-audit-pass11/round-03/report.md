# NPC audit pass 11 round 03 - People.build sets PrimaryPart only for a BasePart root

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build assigned model.PrimaryPart to any child named HumanoidRootPart even when that child was not a BasePart, which can error on a malformed model.
- **Fix:** require root:IsA("BasePart") before assigning model.PrimaryPart = root.
- **Proof method:** `scripts/test/test_npc_pass11_round03.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `dcb0f1f5`
- **Test:** `scripts/test/test_npc_pass11_round03.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
