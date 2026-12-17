"""Pass 4 round 7: Pickaxe.fit returns nil for a zero-size Handle so the client retries."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round07Test(unittest.TestCase):
    def test_fit_rejects_zero_size_handle(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Pickaxe.luau").read_text(encoding="utf-8"))
        fit = code[code.index("function Pickaxe.fit(tool)"):code.index("function Pickaxe.tierFor(pick)")]
        self.assertIn("if longest <= 0 then\n\t\treturn nil\n\tend", fit)
        self.assertLess(fit.index("if longest <= 0 then"), fit.index("local factor = 1"))
        client = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau").read_text(encoding="utf-8"))
        cfit = client[client.index("local function fit(tool)"):client.index("local KNOWN =")]
        self.assertIn("if not after then\n\t\treturn nil\n\tend", cfit)
        self.assertLess(cfit.index("if not after then"), cfit.index("fitDone[tool] = true"))


if __name__ == "__main__":
    unittest.main()
