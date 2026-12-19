# NPC audit pass 12 round 01 - People.stand stores root only when it is a BasePart

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand kept any child named HumanoidRootPart on the entry root, so a Folder or other non-BasePart root errored when the heartbeat read root.Position.
- **Fix:** require root:IsA("BasePart") before anchoring and storing entry.root, else root = nil so the heartbeat falls back to the model pivot.
- **Proof method:** `scripts/test/test_npc_pass12_round01.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `7ae63e55`
- **Test:** `scripts/test/test_npc_pass12_round01.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
