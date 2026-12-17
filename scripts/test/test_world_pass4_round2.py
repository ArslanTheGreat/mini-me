"""World pass 4 round 2: BETA DeepWellClient findWait must be bounded like the map."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"


class DeepWellClientWaitTest(unittest.TestCase):
    def test_beta_findwait_is_bounded_and_returns_nil(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        self.assertIn("local function findWait(parent: Instance, name: string, tries: number?)", src)
        self.assertIn("for _ = 1, tries or 30 do", src)
        self.assertIn("return nil", src)
        self.assertNotIn("while not found do", src)

    def test_beta_remotes_block_returns_early_like_map(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        self.assertIn('local remotes = findWait(ReplicatedStorage, "DeepWellRemotes", 30)', src)
        self.assertIn('if not remotes then', src)
        self.assertIn('local getState = findWait(remotes, "GetState", 5)', src)
        self.assertIn('local pullRemote = findWait(remotes, "Pull", 5)', src)
        self.assertIn('local openRemote = findWait(remotes, "Open", 5)', src)
        start = src.index('local remotes = findWait')
        self.assertIn("return", src[start:src.index('local getState', start)])
        self.assertEqual(MAP.read_text(encoding="utf-8").count("for _ = 1, tries or 30 do"), 1)


if __name__ == "__main__":
    unittest.main()
