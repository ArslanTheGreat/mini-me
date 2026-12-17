"""Pass 11 round 11: GearPanel reuses an existing GearOpen/DeepWellOpen BindableEvent."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round16 as g16

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEAR = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"

SETUP_EXISTING = r"""
local existingGear = Instance.new("BindableEvent", "GearOpen")
existingGear.Parent = ReplicatedStorage
local existingDeep = Instance.new("BindableEvent", "DeepWellOpen")
existingDeep.Parent = ReplicatedStorage
do
__GEAR_SOURCE__
end
local gearGui = guiParent:FindFirstChild("GearGui")
local gearPanel = gearGui and gearGui:FindFirstChild("GearPanel")
local gear = ReplicatedStorage:FindFirstChild("GearOpen")
local deep = ReplicatedStorage:FindFirstChild("DeepWellOpen")
want(gearPanel ~= nil, "GearPanel built")
want(gear == existingGear, "the existing GearOpen event is reused")
want(deep == existingDeep, "the existing DeepWellOpen event is reused")
local gearCount, deepCount = 0, 0
for _, child in ipairs(ReplicatedStorage:GetChildren()) do
  if child.Name == "GearOpen" then gearCount += 1 end
  if child.Name == "DeepWellOpen" then deepCount += 1 end
end
want(gearCount == 1, "one GearOpen event, got " .. gearCount)
want(deepCount == 1, "one DeepWellOpen event, got " .. deepCount)
existingGear.Event:Fire("miner")
want(gearPanel.Visible == true, "the existing GearOpen event still opens the panel")
print("PASS10 R11 EVENT OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GEAR.read_text(encoding="utf-8")
        self.open_block = self.raw[self.raw.index("local openEvent"):self.raw.index("UserInputService.InputBegan")]

    def test_gear_open_reuses_an_existing_event_before_creating_one(self) -> None:
        block = self.open_block
        self.assertIn('local openEvent = ReplicatedStorage:FindFirstChild("GearOpen")', block)
        self.assertIn('if not (openEvent and openEvent:IsA("BindableEvent")) then', block)
        self.assertLess(block.index('FindFirstChild("GearOpen")'), block.index('Instance.new("BindableEvent")'))
        created = block[block.index('Instance.new("BindableEvent")'):block.index("openEvent.Event:Connect")]
        self.assertIn('openEvent.Name = "GearOpen"', created)
        self.assertIn("openEvent.Parent = ReplicatedStorage", created)

    def test_deep_well_open_reuses_an_existing_event_before_creating_one(self) -> None:
        block = self.open_block
        self.assertIn('local deepOpenEvent = ReplicatedStorage:FindFirstChild("DeepWellOpen")', block)
        self.assertIn('if not (deepOpenEvent and deepOpenEvent:IsA("BindableEvent")) then', block)
        self.assertLess(block.index('FindFirstChild("DeepWellOpen")'), block.index('deepOpenEvent = Instance.new("BindableEvent")'))
        created = block[block.index('deepOpenEvent = Instance.new("BindableEvent")'):block.index("deepOpenEvent.Event:Connect")]
        self.assertIn('deepOpenEvent.Name = "DeepWellOpen"', created)
        self.assertIn("deepOpenEvent.Parent = ReplicatedStorage", created)

    def run_headless(self) -> None:
        binary = g16.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = self.raw.rstrip()
        suffix = 'return "GearPanel ready"'
        self.assertTrue(source.endswith(suffix), "GearPanel still ends with its ready return")
        source = source[: -len(suffix)].rstrip()
        chunk = g16.SHIM + "\n" + SETUP_EXISTING.replace("__GEAR_SOURCE__", source)
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "gear1011.spec.luau"
            path.write_text(chunk, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS10 R11 EVENT OK", run.stdout)

    def test_existing_open_events_are_reused_and_still_open_the_panel(self) -> None:
        self.run_headless()


if __name__ == "__main__":
    unittest.main()
