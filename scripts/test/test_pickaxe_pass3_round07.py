"""Pass 3 round 7: malformed Impact and CorePop payloads are ignored."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round07Test(unittest.TestCase):
    def test_remote_payload_validated(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        impact = code[code.index("local function onImpact"):code.index("local function bindTool")]
        pop = code[code.index("local function onCorePop(at, _rank)"):code.index("local remotes = ReplicatedStorage")]
        self.assertIn('if typeof(at) ~= "Vector3" then\n\t\treturn\n\tend', impact)
        self.assertIn('if typeof(at) ~= "Vector3" then\n\t\treturn\n\tend', pop)
        self.assertLess(impact.index('typeof(at) ~= "Vector3"'), impact.index("flash(at, colour)"))
        self.assertLess(pop.index('typeof(at) ~= "Vector3"'), pop.index("local token = corePopToken"))


if __name__ == "__main__":
    unittest.main()
