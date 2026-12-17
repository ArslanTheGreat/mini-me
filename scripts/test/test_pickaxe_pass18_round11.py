"""Pass 18 round 11: MineLife creature swing refuses a body welded to a SeatPart."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round11Test(unittest.TestCase):
    def test_listener_rejects_seat_part(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        listener = code[code.index("swing.OnServerEvent:Connect"):code.index('print(string.format("[MineLife] swing at')]
        seated = "if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then"
        guard = "if bodyHum and bodyHum.SeatPart ~= nil then"
        self.assertIn(seated, listener)
        self.assertIn(guard, listener)
        self.assertLess(listener.index(seated), listener.index(guard))
        self.assertLess(listener.index(guard), listener.index("local now = os.clock()"))
        block = listener[listener.index(guard):listener.index("local now = os.clock()")]
        self.assertIn("seated or ragdolled swing refused", block)
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
