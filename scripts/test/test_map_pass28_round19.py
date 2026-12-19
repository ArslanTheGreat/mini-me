"""Map audit pass 28 round 19: GateLinks.setPrompt concatenates a raw Label and indexes raw link fields (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"


class MapPass28Round19(unittest.TestCase):
    def test_set_prompt_guards(self) -> None:
        raw = (MAP / "GateLinks.luau").read_text(encoding="utf-8")
        block = raw[raw.index("local function setPrompt"):raw.index("local function linkGate")]
        self.assertIn('if typeof(prompt) ~= "Instance" then', block)
        self.assertIn('if type(link) ~= "table" then', block)
        self.assertIn('local label = if type(link.Label) == "string" then link.Label else "Ring"', block)
        self.assertIn("prompt.ObjectText = label", block)
        self.assertIn('prompt.ObjectText = label.." (link pending)"', block)
        self.assertNotIn('prompt.ObjectText = link.Label', block)
        self.assertNotIn('link.Label.." (link pending)"', block)


if __name__ == "__main__":
    unittest.main()
