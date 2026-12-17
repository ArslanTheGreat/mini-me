"""Pass 8 round 3: a pull result carries its collection so the client fallback never keeps an old list."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
WELL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"

SPEC_BULK = r"""
STATE.collection = { miner = 1 }
PULL_RESULTS[10].collection = { miner = 1, fighter = 2 }
GETSTATE_FAIL = true
pull10.Activated:Fire()
local collectionLabel = nil
for _, c in ipairs(screen:GetChildren()) do
  if type(c.Text) == "string" and c.Text:sub(1, 11) == "Collection:" then collectionLabel = c end
end
want(collectionLabel ~= nil, "collection label exists")
want(string.find(collectionLabel.Text, "FIGHTER x2", 1, true) ~= nil, "bulk fallback draws the result collection, got " .. tostring(collectionLabel.Text))
want(string.find(collectionLabel.Text, "MINER x1", 1, true) ~= nil, "bulk fallback keeps the other owned girl: " .. tostring(collectionLabel.Text))
print("PASS8 R3 BULK OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.client = DEEP.read_text(encoding="utf-8")
        self.server = WELL.read_text(encoding="utf-8")

    def test_client_fallbacks_prefer_the_result_collection(self) -> None:
        self.assertEqual(2, self.client.count("collection = result.collection or state.collection"))
        self.assertNotIn("collection = state.collection", self.client)

    def test_server_returns_collection_on_single_and_bulk_pulls(self) -> None:
        self.assertIn("r.collection = p.collection", self.server)
        self.assertIn("collection = p.collection", self.server)
        self.assertIn("collection = p.collection,", self.server)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__DEEP_SOURCE__", self.client.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep83.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_bulk_fallback_draws_the_new_collection_list(self) -> None:
        self.run_headless(SPEC_BULK, "PASS8 R3 BULK OK")


if __name__ == "__main__":
    unittest.main()
