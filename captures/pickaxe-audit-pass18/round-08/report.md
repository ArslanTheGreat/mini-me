# Pickaxe audit pass 18 round 8 - MineLife.pickaxeInHand ignores a disabled or hidden pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The server pickaxeInHand counted any Tool with ToolId pickaxe and a BasePart Handle, even when Tool.Enabled was false or the Handle was invisible.
- **Fix:** pickaxeInHand now requires child.Enabled ~= false and a visible Handle (Transparency and LocalTransparencyModifier both below 1) before returning true.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round08.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round08` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
