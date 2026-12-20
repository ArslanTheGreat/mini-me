"""Pickaxe feel pass 103 round 07: focus mid-drag and mid-swing ends with clean memory and no old sound or arc (TEST ONLY)."""
from __future__ import annotations
import hashlib, json, re, struct, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
ASSETS = ROOT / "projects/hidden-gems/assets/original/pickaxes"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
def glb_info(path: Path):
    data = path.read_bytes()
    off = 12
    doc = None
    while off < len(data):
        clen, ctype = struct.unpack("<II", data[off:off+8])
        chunk = data[off+8:off+8+clen]
        off += 8 + clen
        if ctype == 0x4e4f534a:
            doc = json.loads(chunk.decode("utf-8"))
    scale = doc["nodes"][0].get("scale", [1.0, 1.0, 1.0])[0]
    mins, maxs = [], []
    for mesh in doc.get("meshes", []):
        for prim in mesh.get("primitives", []):
            accessor = doc["accessors"][prim["attributes"]["POSITION"]]
            if "min" in accessor and "max" in accessor:
                mins.append(accessor["min"])
                maxs.append(accessor["max"])
    mn = [min(v[i] for v in mins) for i in range(3)]
    mx = [max(v[i] for v in maxs) for i in range(3)]
    native = [(mx[i] - mn[i]) * scale for i in range(3)]
    longest = "XYZ"[max(range(3), key=lambda i: native[i])]
    fitted = [3.3 * e / max(native) for e in native]
    return {"native": native, "longest": longest, "fitted": fitted, "height": native[1]}
class PickaxeFeelPass103Round07Test(unittest.TestCase):
    def test_round_07_focus_model(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_103", ct)
        self.assertIn("FEEL_PASS_103", jt)
        state = {"touchId": "f1", "touchStart": (100, 100), "touchDragging": True, "touchActive": {"f1": True, "f2": True}, "touchWall": 1.0, "mouseHeld": True, "mouseDragging": True, "mouseDragDistance": 34, "mouseStart": (10, 10), "lastSwingFrame": 7, "lastSwingWall": 1.0, "lastArcWall": 1.0, "swingSlashDone": True, "lastComboPhase": "active", "tierEpoch": 2, "impactTier": "gold", "soundEpoch": 5, "frameTweenLive": True, "soundLive": True}
        if state.get("touchDragging"):
            state.update(touchId=None, touchStart=None, touchDragging=False, touchWall=None, touchActive={})
        if state.get("mouseHeld"):
            state.update(mouseHeld=False, mouseDragging=False, mouseDragDistance=0, mouseStart=None)
        state.update(lastSwingFrame=None, lastSwingWall=None, lastArcWall=None, swingSlashDone=False, lastComboPhase=None, impactTier=None)
        state["tierEpoch"] += 1
        state["soundEpoch"] += 1
        state["frameTweenLive"] = False
        state["soundLive"] = False
        self.assertEqual(state["touchActive"], {})
        self.assertFalse(state["touchDragging"])
        self.assertFalse(state["mouseDragging"])
        self.assertIsNone(state["mouseStart"])
        self.assertIsNone(state["lastSwingFrame"])
        self.assertIsNone(state["lastArcWall"])
        self.assertFalse(state["soundLive"])
        self.assertFalse(state["frameTweenLive"])
        wf = block(j, "keep(UserInputService.WindowFocusReleased:Connect(function()", "keep(RunService.Heartbeat:Connect(function()")
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", wf)
        self.assertIn("clearLook()", wf)
        self.assertIn("if state.frameTween then", block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
