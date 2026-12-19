"""Pass 6 round 8: MineLifeClient pickup hint fits 320 px and follows camera changes."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SOURCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


class MapPass6Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.src = SOURCE.read_text(encoding="utf-8")
        sw_start = self.src.index("local function screenWidth()")
        sw_end = self.src.index("local pickupHint = Instance.new")
        init_start = self.src.index("pickupHint.Size = UDim2.fromOffset")
        init_end = self.src.index("\n", init_start)
        bind_start = self.src.index("local hintCamera = nil")
        bind_end = self.src.index('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindHintCamera)') + len('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindHintCamera)')
        self.hint = self.src[sw_start:sw_end] + "\n" + self.src[init_start:init_end] + "\n" + self.src[bind_start:bind_end]

    def test_pickup_hint_uses_320_fallback_not_1280(self) -> None:
        self.assertIn("local function screenWidth(): number", self.hint)
        self.assertIn("return 320", self.hint)
        self.assertIn("local width = camera and camera.ViewportSize.X or 0", self.hint)
        self.assertNotIn("1280", self.hint)
        self.assertIn("math.min(360, math.max(220, screenWidth() - 24))", self.hint)

    def test_hint_binds_current_camera_and_disconnects_old_listener(self) -> None:
        for phrase in (
            "local hintCamera = nil",
            "local hintCameraConn = nil",
            "local function bindHintCamera()",
            "if hintCameraConn then",
            "hintCameraConn:Disconnect()",
            "hintCamera = camera",
            'camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()',
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindHintCamera)',
            "bindHintCamera()",
        ):
            self.assertIn(phrase, self.hint, phrase)

    def test_headless_nil_camera_and_swap_resize_the_hint(self) -> None:
        binary = None
        for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
            if candidate.is_file():
                binary = str(candidate)
                break
        if not binary:
            import shutil
            binary = shutil.which("luau") or shutil.which("luau.exe")
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        shim = r"""
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    local conn = { Connected = true }
    local entry = { fn = fn, conn = conn }
    table.insert(self.handlers, entry)
    function conn:Disconnect()
      if not self.Connected then return end
      self.Connected = false
      for i, e in ipairs(s.handlers) do if e == entry then table.remove(s.handlers, i); break end end
    end
    return conn
  end
  function s:Fire(...)
    for _, entry in ipairs(table.clone(self.handlers)) do entry.fn(...) end
  end
  return s
end
local function newCamera(w, h)
  local c = { ViewportSize = { X = w, Y = h or 568 }, _sig = nil }
  function c:GetPropertyChangedSignal(name)
    if not self._sig then self._sig = signal() end
    return self._sig
  end
  return c
end
local workspace = { CurrentCamera = nil, _sig = signal() }
function workspace:GetPropertyChangedSignal(name) return self._sig end
local UDim2 = { fromOffset = function(x, y) return { XO = x, YO = y } end }
TweenInfo = { new = function() return {} end }
TweenService = { Create = function() return { Play = function() end, Cancel = function() end } end }
task = { delay = function() end }
local pickupHint = { Size = { XO = 0, YO = 0 } }
local function finiteNumber(value, fallback)
  if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then return fallback end
  return value
end
local rawTypeof = typeof
typeof = function(v) if type(v) == "table" and (v.ViewportSize or v.CurrentCamera ~= nil or v._sig) then return "Instance" end return rawTypeof(v) end
local function want(ok, what) if not ok then error("BAD " .. what) end end
"""
        spec = r"""
want(pickupHint.Size.XO == 296, "no camera gives 296 px hint, got " .. tostring(pickupHint.Size.XO))
local wide = newCamera(1280, 720)
workspace.CurrentCamera = wide
workspace._sig:Fire()
want(pickupHint.Size.XO == 360, "wide camera caps hint at 360, got " .. tostring(pickupHint.Size.XO))
local phone = newCamera(320, 568)
workspace.CurrentCamera = phone
workspace._sig:Fire()
want(pickupHint.Size.XO == 296, "camera swap to 320 gives 296, got " .. tostring(pickupHint.Size.XO))
wide.ViewportSize = { X = 1280, Y = 720 }
wide._sig:Fire()
want(pickupHint.Size.XO == 296, "old camera resize is ignored, got " .. tostring(pickupHint.Size.XO))
phone.ViewportSize = { X = 390, Y = 844 }
phone._sig:Fire()
want(pickupHint.Size.XO == 360, "new resize to 390 caps at 360, got " .. tostring(pickupHint.Size.XO))
print("PASS6 R8 SWAP OK")
"""
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "minehint.spec.luau"
            path.write_text(shim + "\n" + self.hint + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS6 R8 SWAP OK", run.stdout)


if __name__ == "__main__":
    unittest.main()
