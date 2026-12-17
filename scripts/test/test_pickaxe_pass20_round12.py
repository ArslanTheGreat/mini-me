"""Pass 20 round 12: PickaxeJuiceClient.slash sanitizes a corrupted nextSlash slot index."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round12Test(unittest.TestCase):
    def test_slash_sanitizes_next_index(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function slash(at: Vector3, colour: Color3)"):code.index("local function sparks(at: Vector3, colour: Color3)")]
        lines = [
            "local rawNext = tonumber(state.nextSlash)",
            "if not rawNext or rawNext ~= rawNext or math.abs(rawNext) == math.huge then",
            "rawNext = 0",
            "state.nextSlash = math.floor(rawNext)",
            "state.nextSlash = state.nextSlash % #made.slash + 1",
        ]
        for line in lines:
            self.assertIn(line, fn)
        idx = fn.index(lines[0])
        for line in lines[1:]:
            idx = fn.index(line, idx)


if __name__ == "__main__":
    unittest.main()
