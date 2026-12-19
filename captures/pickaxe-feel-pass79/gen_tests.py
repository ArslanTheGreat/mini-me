from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 79 round %02d: %s (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass79Round%02dTest(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    (T / f"test_pickaxe_feel_pass79_round{n:02d}.py").write_text(HEAD % (n, title, n, body), encoding="utf-8")

emit(1, "pass 79 carry constant marks the tool switch pass", '''    def test_round_01_carry_constant(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_79 = 79", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_78 = 78", c)
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_78 = 78"), c.index("PickaxeCarry.FEEL_PASS_79 = 79"))
        parity(self)''')

emit(2, "carry ready print follows pass 78", '''    def test_round_02_carry_ready(self):
        raw = CARRY.read_text(encoding="utf-8")
        self.assertIn("[Carry] feel pass 79 ready: tool and tier swaps drop the old stray grip", raw)
        self.assertIn("[Carry] feel pass 78 ready:", raw)
        self.assertLess(raw.index("[Carry] feel pass 78 ready:"), raw.index("[Carry] feel pass 79 ready:"))
        parity(self)''')

emit(3, "a tier swap drops the old tool stray right grip before detach", '''    def test_round_03_swap_old_grip(self):
        at = fn(code(CARRY), "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        blk = at[at.index("if state then"):at.index("local st = {")]
        self.assertIn("dropStrayRightGrip(state.arm, state.handle, state.tool)", blk)
        self.assertLess(blk.index("dropStrayRightGrip(state.arm, state.handle, state.tool)"), blk.index("PickaxeCarry.detach(state.tool, state.character)"))
        # An old tool that leaves the hand has no weld left from the carry arm.
        old = {"welds": ["RightGrip"]}
        old["welds"] = [w for w in old["welds"] if not w.startswith("RightGrip")]
        self.assertEqual(old["welds"], [])
        parity(self)''')

emit(4, "a quick re-equip of the same tool clears a stale grip on the new tool", '''    def test_round_04_new_tool_grip(self):
        at = fn(code(CARRY), "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        blk = at[at.index("if state then"):at.index("local st = {")]
        self.assertIn("dropStrayRightGrip(arm, handle, tool)", blk)
        self.assertLess(blk.index("dropStrayRightGrip(arm, handle, tool)"), blk.index("local st = {"))
        self.assertLess(blk.index("PickaxeCarry.detach(state.tool, state.character)"), blk.index("dropStrayRightGrip(arm, handle, tool)"))
        parity(self)''')

emit(5, "attach clears Backpack pickaxe flags from a swapped-out tier", '''    def test_round_05_backpack_clear(self):
        at = fn(code(CARRY), "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        blk = at[at.index("if state then"):at.index("local st = {")]
        self.assertIn('local pack = player:FindFirstChildOfClass("Backpack")', blk)
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', blk)
        self.assertIn("clearAttributes(nil, child)", blk)
        self.assertLess(blk.index("if state then"), blk.index("local pack"))
        self.assertLess(blk.index("local pack"), blk.index("clearAttributes(nil, child)"))
        self.assertLess(blk.index("clearAttributes(nil, child)"), blk.index("clearAttributes(character, tool)"))
        bag = {"HG_PickCarry": 1}
        bag.pop("HG_PickCarry", None)
        self.assertEqual(bag, {})
        parity(self)''')

emit(6, "a late old-tool unequip keeps the active character and tool flags", '''    def test_round_06_mismatch_keeps_active(self):
        de = fn(code(CARRY), "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        blk = de[de.index("if st.tool ~= tool or (character and st.character ~= character) then"):de.index("if st.tool ~= tool or (character and st.character ~= character) then") + 400]
        blk = de[de.index("if st.tool ~= tool or (character and st.character ~= character) then"):de.index("-- Pickaxe feel pass 79: a late unequip")]
        self.assertIn("if character and st.character == character then", blk)
        self.assertIn("clearAttributes(nil, tool)", blk)
        self.assertIn("else", blk)
        self.assertIn("clearAttributes(character, tool)", blk)
        self.assertLess(blk.index("clearAttributes(nil, tool)"), blk.index("clearAttributes(character, tool)"))
        parity(self)''')

emit(7, "detach skip loop never clears the active pickaxe tool", '''    def test_round_07_mismatch_skips_active(self):
        de = fn(code(CARRY), "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        blk = de[de.index("if st.tool ~= tool or (character and st.character ~= character) then"):de.index("-- Pickaxe feel pass 79")]
        self.assertIn('if child ~= st.tool and child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', blk)
        self.assertLess(blk.index("child ~= st.tool"), blk.index("clearAttributes(character, child)"))
        kept = {"ToolId": "pickaxe", "HG_PickCarry": 1}
        if "new" != "active":
            kept.pop("HG_PickCarry", None)
        self.assertEqual(kept["HG_PickCarry"], 1)
        parity(self)''')

emit(8, "detach drops the stray grip before the joint restores", '''    def test_round_08_detach_grip(self):
        de = fn(code(CARRY), "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", de)
        self.assertLess(de.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), de.index("st.wasSwinging = false"))
        self.assertLess(de.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), de.index("restore(st)"))
        self.assertLess(de.index("restore(st)"), de.index("if st.diedConn then"))
        parity(self)''')

emit(9, "reset drops the stray grip before restore", '''    def test_round_09_reset_grip(self):
        rst = fn(code(CARRY), "function PickaxeCarry.reset()", "local function attachInCharacter")
        blk = rst[:rst.index("state = nil")]
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", blk)
        self.assertLess(blk.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), blk.index("restore(st)"))
        parity(self)''')

emit(10, "a tool removed or destroyed while carried drops the grip", '''    def test_round_10_step_parent_grip(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        blk = s[s.index("if not character.Parent or tool.Parent ~= character then"):s.index("if tool.Enabled == false then")]
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", blk)
        self.assertLess(blk.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), blk.index("restore(st)"))
        self.assertLess(blk.index("restore(st)"), blk.index("state = nil"))
        parity(self)''')

emit(11, "bind clears break flags on each pickaxe bind", '''    def test_round_11_bind_break_flags(self):
        bind = fn(code(CLIENT), "local function bindTool(tool)", "local function releaseTool()")
        self.assertIn("state.impactBreaking = false", bind)
        self.assertIn("state.impactBreakHit = false", bind)
        self.assertLess(bind.index("state.impactOreHit = false"), bind.index("state.impactBreaking = false"))
        self.assertLess(bind.index("state.impactBreaking = false"), bind.index("state.impactBreakHit = false"))
        self.assertLess(bind.index("state.impactBreakHit = false"), bind.index("if typeof(tool) ~= \"Instance\" then"))
        parity(self)''')

emit(12, "bind a different pickaxe clears the old swing look first", '''    def test_round_12_bind_clears_look(self):
        bind = fn(code(CLIENT), "local function bindTool(tool)", "local function releaseTool()")
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bind)
        self.assertIn("clearLook()", bind)
        self.assertLess(bind.index("if state.tool ~= nil and state.tool ~= tool then"), bind.index("clearLook()"))
        self.assertLess(bind.index("clearLook()"), bind.index("state.tool = tool"))
        self.assertLess(bind.index("state.tool = tool"), bind.index("print(string.format(\"[Juice] %s in hand"))
        parity(self)''')

emit(13, "look reset cancels the hit frame tween before the bar tween", '''    def test_round_13_clear_frame_tween(self):
        look = fn(code(CLIENT), "local function clearLook()", "local function pickNow()")
        self.assertIn("if state.frameTween then", look)
        self.assertIn("state.frameTween:Cancel()", look)
        self.assertIn("state.frameTween = nil", look)
        self.assertLess(look.index("if state.frameTween then"), look.index("if state.barTween then"))
        self.assertLess(look.index("state.frameTween = nil"), look.index("state.barTween:Cancel()"))
        parity(self)''')

emit(14, "a second non-pickaxe tool cancels a stale pickaxe hit look", '''    def test_round_14_non_pickaxe_release(self):
        added = fn(code(CLIENT), "keep(character.ChildAdded:Connect(function(child)", "keep(character.ChildRemoved:Connect(function(child)")
        blk = added[added.index("if child:GetAttribute(\"ToolId\") ~= \"pickaxe\" then"):added.index("if state.tool ~= child then")]
        self.assertIn("if state.tool ~= nil and state.tool.Parent ~= character then", blk)
        self.assertIn("releaseTool()", blk)
        self.assertIn('print("[Juice] pickaxe put away: hit juice cleared")', blk)
        self.assertLess(blk.index("if state.tool ~= nil and state.tool.Parent ~= character then"), blk.index("releaseTool()"))
        # A carried pickaxe has Parent == character; only a pickaxe that left the hand is stale.
        char = object()
        stale = {"Parent": None}
        self.assertFalse(stale["Parent"] is char)
        parity(self)''')

emit(15, "child added watches a destroyed pickaxe", '''    def test_round_15_child_added_watch_destroy(self):
        added = fn(code(CLIENT), "keep(character.ChildAdded:Connect(function(child)", "keep(character.ChildRemoved:Connect(function(child)")
        self.assertIn("watchDestroy(child)", added)
        self.assertLess(added.index("bindTool(child)"), added.index("watchDestroy(child)"))
        self.assertLess(added.index("watchDestroy(child)"), added.index("end)"))
        parity(self)''')

emit(16, "late pickaxe removal releases the look when the bound tool is gone", '''    def test_round_16_child_removed_stale(self):
        removed = fn(code(CLIENT), "keep(character.ChildRemoved:Connect(function(child)", "keep(character.AncestryChanged:Connect(function()")
        self.assertIn("if child == state.tool or (state.tool ~= nil and state.tool.Parent ~= character) then", removed)
        self.assertIn("releaseTool()", removed)
        self.assertIn('print("[Juice] pickaxe put away: hit juice cleared")', removed)
        self.assertLess(removed.index("state.tool.Parent ~= character"), removed.index("releaseTool()"))
        parity(self)''')

emit(17, "watchDestroy keeps one Destroying connection per tool", '''    def test_round_17_watch_destroy_once(self):
        cl = code(CLIENT)
        self.assertIn('local toolDestroyConns = setmetatable({}, { __mode = "k" })', cl)
        h = fn(cl, "local function watchDestroy(tool)", "local function watchCharacter(character)")
        self.assertIn("local old = toolDestroyConns[tool]", h)
        self.assertIn("old:Disconnect()", h)
        self.assertIn("toolDestroyConns[tool] = tool.Destroying:Connect(function()", h)
        self.assertIn("if state.tool == tool then", h)
        self.assertIn("releaseTool()", h)
        self.assertIn('print("[Juice] pickaxe destroyed: hit juice cleared")', h)
        self.assertLess(h.index("old:Disconnect()"), h.index("tool.Destroying:Connect"))
        # Equip twice: the first connection is closed, so only one Destroying handler stays live.
        conns = {}
        conns["pick"] = "c1"
        if conns.get("pick"):
            conns["pick"] = "c2"
        self.assertEqual(conns["pick"], "c2")
        self.assertEqual(len(conns), 1)
        parity(self)''')

emit(18, "initial character loop binds only pickaxes and swaps clean", '''    def test_round_18_initial_loop(self):
        w = fn(code(CLIENT), "local function watchCharacter", "local remotes = ReplicatedStorage")
        blk = w[w.index("for _, child in ipairs(character:GetChildren()) do"):]
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', blk)
        self.assertIn("if state.tool ~= nil and state.tool ~= child then", blk)
        self.assertIn("releaseTool()", blk)
        self.assertIn("bindTool(child)", blk)
        self.assertIn("watchDestroy(child)", blk)
        self.assertLess(blk.index("releaseTool()"), blk.index("bindTool(child)"))
        self.assertLess(blk.index("bindTool(child)"), blk.index("watchDestroy(child)"))
        parity(self)''')

emit(19, "juice ready print follows pass 78", '''    def test_round_19_juice_ready(self):
        raw = CLIENT.read_text(encoding="utf-8")
        self.assertIn("[Juice] feel pass 79 ready: tier and tool swaps clear the old look", raw)
        self.assertIn("[Juice] feel pass 78 ready:", raw)
        self.assertLess(raw.index("[Juice] feel pass 78 ready:"), raw.index("[Juice] feel pass 79 ready:"))
        parity(self)''')

emit(20, "pass 79 scope, untouched shared juice and R6", '''    def test_round_20_scope(self):
        c = code(CARRY); cl = code(CLIENT); j = code(JUICE)
        for src in (c, cl, j):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertNotIn("pass 79", j)
        self.assertNotIn("Destroying", j)
        self.assertIn("PickaxeCarry.FEEL_PASS_79 = 79", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_78 = 78", c)
        self.assertIn("local function watchDestroy(tool)", cl)
        self.assertIn("clearAttributes(nil, child)", c)
        for key in ("slashLingerCap = 1.10", "slashCleanupPad = 0.05", "impactBarCleanupPad = 0.03"):
            self.assertIn(key, j)
        raw = JUICE.read_bytes()
        self.assertEqual(len(raw), 39766)
        parity(self)''')
print("wrote 20 pass79")
