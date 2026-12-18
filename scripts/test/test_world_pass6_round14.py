"""World pass 6 round 14: BETA FallSave must forget ground after a deep gate teleport like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"
class T(unittest.TestCase):
    def test_deep_gate_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('local gateAt = player:GetAttribute("HG_DeepGateAt")', s, str(p))
            # Map pass 19 round 17 (37c53c6c): a gate timestamp must also not be in the future.
            self.assertIn('local byGate = type(gateAt) == "number" and gateAt == gateAt and gateAt ~= math.huge and gateAt ~= -math.huge and gateAt <= now and (now - gateAt) < 2', s, str(p))
            self.assertIn("if byGate or byJump or (moved > 60 and root.Position.Y > rec.cf.Position.Y - DROP) then", s, str(p))
            self.assertIn('local how = if byGate then "deep gate" elseif byJump then "teleport" else "move"', s, str(p))
if __name__ == "__main__": unittest.main()
