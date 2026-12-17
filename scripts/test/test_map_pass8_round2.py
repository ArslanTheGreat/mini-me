"""Pass 8 round 2: ToolInput catches up a spyglass camera swap without the CurrentCamera signal."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round4 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "ToolInput.luau"

SHIM = base.SHIM.replace(
    "function workspace:GetPropertyChangedSignal(name)",
    "function _unusedCameraSignal(name)",
)

SPEC_NO_SIGNAL = r"""
local camA = workspace.CurrentCamera
local camB = newObj("Camera", "CamB")
camB.FieldOfView = 90
local tool, handle = newTool("spyglass")
addChild(char, tool)
player:SetAttribute("SpyglassOn", true)
player:GetAttributeChangedSignal("SpyglassOn"):Fire()
want(camA.FieldOfView == 24, "spyglass zooms camera A, got " .. tostring(camA.FieldOfView))
workspace.CurrentCamera = camB
tool.Activated:Fire()
want(camA.FieldOfView == 70, "camera A restored on the next tap, got " .. tostring(camA.FieldOfView))
want(camB.FieldOfView == 24, "camera B zoomed on the next tap, got " .. tostring(camB.FieldOfView))
player:SetAttribute("SpyglassOn", false)
player:GetAttributeChangedSignal("SpyglassOn"):Fire()
want(camB.FieldOfView == 90, "camera B restored to its base, got " .. tostring(camB.FieldOfView))
print("PASS8 R2 NOSIGNAL OK")
"""


class MapPass8Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")

    def test_sync_hook_is_declared_before_use_tool(self) -> None:
        self.assertIn("local syncHook: (() -> ())? = nil", self.raw)
        self.assertLess(self.raw.index("local syncHook"), self.raw.index("local function useTool(source: string)"))
        self.assertIn("syncHook = sync", self.raw)
        sync = self.raw[self.raw.index("local function sync()"):]
        self.assertLess(sync.index("end\nsyncHook = sync"), sync.index("local function watchTool"))

    def test_use_tool_refreshes_before_it_reads_the_equipped_tool(self) -> None:
        use = self.raw[self.raw.index("local function useTool(source: string)"):self.raw.index("local function onAction")]
        self.assertIn("if syncHook then\n\t\tsyncHook()\n\tend", use)
        self.assertLess(use.index("syncHook()"), use.index("equippedTool()"))
        self.assertIn('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(sync)', self.raw)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SOURCE__", self.raw.rstrip().removesuffix('return "ToolInput ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "tool82.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_camera_swap_without_signal_catches_up_on_tap(self) -> None:
        self.run_spec(SPEC_NO_SIGNAL, "PASS8 R2 NOSIGNAL OK")


if __name__ == "__main__":
    unittest.main()
