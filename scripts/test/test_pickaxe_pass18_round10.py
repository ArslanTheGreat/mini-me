"""Pass 18 round 10: MineLife creature swing refuses a non-finite or non-number Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round10Test(unittest.TestCase):
    def test_listener_rejects_invalid_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        listener = code[code.index("swing.OnServerEvent:Connect"):code.index('print(string.format("[MineLife] swing at')]
        old = 'if bodyHum and type(bodyHum.Health) == "number" and bodyHum.Health <= 0 then'
        guard = "if bodyHum and (type(bodyHum.Health) ~= \"number\" or bodyHum.Health ~= bodyHum.Health or math.abs(bodyHum.Health) == math.huge) then"
        seated = "if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then"
        self.assertIn(old, listener)
        self.assertIn(guard, listener)
        self.assertLess(listener.index(old), listener.index(guard))
        self.assertLess(listener.index(guard), listener.index(seated))
        block = listener[listener.index(guard):listener.index(seated)]
        self.assertIn("dead body swing refused", block)
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
