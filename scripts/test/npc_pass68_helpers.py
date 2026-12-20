"""Helpers for NPC audit pass 68 (TEST ONLY)."""
from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

from npc_pass63_helpers import ROOT, read
from npc_pass66_helpers import DEEPWELL_BETA, DEEPWELL_MAP, deepwell_src

OLD_13 = [
    ("scripts.test.test_map_pass4_round15", "MapPass4Round15", "test_bulk_pull_finishes_while_single_reveal_is_open"),
    ("scripts.test.test_map_pass4_round15", "MapPass4Round15", "test_single_reveal_closes_bulk_summary_before_opening"),
    ("scripts.test.test_map_pass4_round17", "MapPass4Round17", "test_second_ready_during_first_fade_cancels_the_old_fade"),
    ("scripts.test.test_map_pass4_round17", "MapPass4Round17", "test_two_ready_events_in_a_row_keep_the_second_toast"),
    ("scripts.test.test_map_pass5_round19", "MapPass5Round19", "test_camera_swap_and_viewport_resize_fit_the_screen"),
    ("scripts.test.test_map_pass5_round19", "MapPass5Round19", "test_no_camera_falls_back_to_320_and_all_controls_fit"),
    ("scripts.test.test_map_pass7_round13", "MapPass7Round13", "test_bulk_getstate_failure_still_draws_dust_and_pity"),
    ("scripts.test.test_map_pass7_round13", "MapPass7Round13", "test_bulk_getstate_success_draws_the_fresh_state"),
    ("scripts.test.test_map_pass7_round14", "MapPass7Round14", "test_refused_ten_pull_applies_fresh_state"),
    ("scripts.test.test_map_pass7_round14", "MapPass7Round14", "test_refused_ten_pull_survives_a_failed_refresh"),
    ("scripts.test.test_map_pass8_round20", "MapPass8Round20", "test_late_old_tick_does_not_overwrite_the_newest_balance"),
    ("scripts.test.test_map_pass8_round4", "MapPass8Round4", "test_failed_refusal_refresh_retries_and_draws_fresh_state"),
    ("scripts.test.test_map_pass9_round12", "MapPass9Round12", "test_apply_state_draws_and_hides_the_dust_chip"),
]

FIXED_NIL_KEYS = [
    "deepwell.prompt.Shown.well",
    "deepwell.prompt.Shown.other",
    "deepwell.prompt.Hidden",
    "deepwell.input.InputEnded",
    "deepwell.input.WindowFocusReleased",
    "deepwell.heartbeat.retry",
    "deepwell.heartbeat.refresh",
    "deepwell.player.DW_Shards",
    "deepwell.player.TravelNote",
    "deepwell.gui.EdgeMenu",
    "deepwell.gui.RevealCardOpen",
    "deepwell.gearOpen.Event",
    "deepwell.readyEvent.OnClientEvent",
    "deepwell.openRemote.OnClientEvent",
    "deepwell.prompt.ancestry.",
    "deepwell.prompt.enabled.",
    "deepwell.workspace.CurrentCamera",
    "deepwell.camera.ViewportSize.",
]


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def run_old_13() -> dict:
    """Run the exact 13 old Pass 4-9 DeepWell Luau tests; return counts and names."""
    if not luau_binary():
        return {"ran": 0, "skipped": 13, "failures": [], "errors": [], "missing": True}
    suite = unittest.TestSuite()
    loader = unittest.TestLoader()
    for module_name, class_name, method in OLD_13:
        module = __import__(module_name, fromlist=[class_name])
        cls = getattr(module, class_name)
        suite.addTests(loader.loadTestsFromName(method, cls))
    result = unittest.TestResult()
    suite.run(result)
    failed = [str(t) for t, _ in result.failures]
    errored = [str(t) for t, _ in result.errors]
    return {
        "ran": result.testsRun,
        "skipped": len(result.skipped),
        "failures": failed,
        "errors": errored,
        "missing": False,
    }


def safe_connect_helper_source() -> str:
    """Extract the pass 68 safeConnect helper block from BETA DeepWellClient."""
    src = read(DEEPWELL_BETA)
    start = src.index("-- Pass 68: one safe connection helper")
    end = src.index('safeConnect("deepwell.heartbeat.retry"', start)
    return src[start:end]


def run_safe_connect_spec(spec: str, marker: str) -> tuple[int, str]:
    """Run the pass 68 safeConnect helper in real Luau with custom mocks."""
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    helper = safe_connect_helper_source()
    harness = r"""
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    local entry = { fn = fn, connected = true }
    local conn = { Connected = true }
    function conn:Disconnect()
      if not self.Connected then return end
      self.Connected = false
      entry.connected = false
      for i, e in ipairs(s.handlers) do if e == entry then table.remove(s.handlers, i); break end end
    end
    table.insert(s.handlers, entry)
    return conn
  end
  function s:Fire(...)
    for _, e in ipairs(table.clone(s.handlers)) do
      if e.connected then e.fn(...) end
    end
  end
  return s
end
local Players = { LocalPlayer = nil }
local player = { alive = true }
function player:IsDescendantOf() return self.alive end
Players.LocalPlayer = player
local RunService = { Heartbeat = signal() }
local CONNECT_ERRORS = 0
local origConnect = RunService.Heartbeat.Connect
RunService.Heartbeat.Connect = function(self, fn)
  local ok, conn = pcall(function() return origConnect(self, fn) end)
  if not ok then CONNECT_ERRORS += 1 end
  return conn
end
local PRINTED = 0
local origPrint = print
print = function(...)
  local msg = tostring((...))
  if string.find(msg, "PASS68", 1, true) then
    return origPrint(...)
  end
  PRINTED += 1
end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
""" + helper + "\nRunService.Heartbeat:Connect(retryPendingConnections)\n" + spec
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "safe.spec.luau"
        path.write_text(harness, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, run.stdout + run.stderr


SIGNAL_CASES = {
    "promptShown": ('local svc = {}', 'svc.PromptShown = signal()', "deepwell.prompt.Shown.well", "PromptShown"),
    "promptHidden": ('local svc = {}', 'svc.PromptHidden = signal()', "deepwell.prompt.Hidden", "PromptHidden"),
    "inputEnded": ('local svc = {}', 'svc.InputEnded = signal()', "deepwell.input.InputEnded", "InputEnded"),
    "windowFocus": ('local svc = {}', 'svc.WindowFocusReleased = signal()', "deepwell.input.WindowFocusReleased", "WindowFocusReleased"),
}
