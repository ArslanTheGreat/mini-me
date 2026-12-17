"""World pass 5 round 20: TravelDoorsClient must drop its custom prompt button when a door prompt is disabled or destroyed."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TravelDoorsClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "TravelDoorsClient.luau"
class T(unittest.TestCase):
    def test_prompt_cleanup(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("local function refreshPrompt()")
            b = s.index("local function selectPrompt", a)
            block = s[a:b]
            self.assertIn("selectedPrompt.Enabled ~= false", block, str(p))
            self.assertIn("selectedPrompt = nil", block, str(p))
            self.assertIn("prompt.AncestryChanged:Connect(function(_, parent)", s, str(p))
            self.assertIn("if not parent and selectedPrompt == prompt then selectPrompt(nil) end", s, str(p))
            self.assertIn("prompt:GetPropertyChangedSignal(\"Enabled\"):Connect(function()", s, str(p))
            self.assertIn("if not prompt.Enabled and selectedPrompt == prompt then selectPrompt(nil) end", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))
if __name__ == "__main__": unittest.main()
