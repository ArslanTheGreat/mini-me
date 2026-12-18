# NPC audit pass 12 round 02 - People.eyesOf keeps only GuiObject eye frames

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.eyesOf collected any descendant named EyeLeft or EyeRight, so blinkEyes wrote Size on a non-GuiObject eye entry and errored.
- **Fix:** require d:IsA("GuiObject") before adding an eye frame.
- **Proof method:** `scripts/test/test_npc_pass12_round02.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `a125e65b`
- **Test:** `scripts/test/test_npc_pass12_round02.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
