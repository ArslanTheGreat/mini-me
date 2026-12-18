"""Pass 19 round 16: Claim.restorePlots trusts a malformed saved owner, name and timestamp."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Claim.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_restore_validates_owner_name_and_last_seen(self) -> None:
        for source in (self.beta, self.map):
            restore = source[source.index("function Claim.restorePlots()"):source.index("function Claim.claim(")]
            for phrase in (
                "local owner = tonumber(saved.owner)",
                "if owner and owner == math.floor(owner) and owner > 0 and owner <= 9007199254740992 then",
                "saved.owner = owner",
                'if type(saved.name) ~= "string" or saved.name == "" then',
                'saved.name = "Miner"',
                "local last = tonumber(saved.last)",
                "if last == nil or last ~= last or last == math.huge or last == -math.huge or last <= 0 then",
                "last = os.time()",
                "if last > os.time() then",
                "saved.last = last",
                "plot.owner = saved.owner",
                "plot.ownerName = saved.name",
                "lastSeen[saved.owner] = saved.last or os.time()",
            ):
                self.assertIn(phrase, restore)
            self.assertLess(restore.index("local owner = tonumber(saved.owner)"), restore.index("plot.owner = saved.owner"))
            self.assertLess(restore.index("saved.last = last"), restore.index("lastSeen[saved.owner] = saved.last or os.time()"))


if __name__ == "__main__":
    unittest.main()
