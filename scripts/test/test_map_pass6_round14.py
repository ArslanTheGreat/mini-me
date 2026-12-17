"""Pass 6 round 14: Guidance.award marks a step only after its rewards succeed."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round18 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDANCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"

SHIM = base.SHIM.replace(
    '  if name == "DeepWell" then return deepMock end\n',
    '  if name == "DeepWell" then return deepMock end\n  if name == "Wallet" then return walletMock end\n',
).replace(
    "script = { Parent = { WaitForChild",
    """local walletFail = true
local walletCalls = {}
local walletMock = {
  add = function(player, kind, amount, source)
    table.insert(walletCalls, { kind = kind, amount = amount })
    if walletFail then return false, 0 end
    local n = (player:GetAttribute("W_Glimmer") or 0) + amount
    player:SetAttribute("W_Glimmer", n)
    return true, n
  end,
}
script = { Parent = { WaitForChild""",
)

SPEC_WALLET = r"""
local p = newPlayer("WalletFail", 601)
PROFILES[601] = { guide = guideProfile(1, true) }
PlayersMock.list = { p }
Guidance.start()
walletFail = true
Guidance.seamBroke(p, "tutorial")
want(PROFILES[601].guide.step == 1, "step stays 1 while Glimmer is unpaid, got " .. tostring(PROFILES[601].guide.step))
want(PROFILES[601].guide.awarded[1] == nil, "step is not marked awarded before Glimmer succeeds")
want(p:GetAttribute("Q_Step") == 1, "published step stays 1, got " .. tostring(p:GetAttribute("Q_Step")))
want(p:GetAttribute("DW_Shards") == 250, "Shards paid once, got " .. tostring(p:GetAttribute("DW_Shards")))
want(#walletCalls == 1, "one Glimmer attempt, got " .. tostring(#walletCalls))
walletFail = false
Guidance.seamBroke(p, "tutorial")
want(PROFILES[601].guide.step == 2, "step advances after the Glimmer retry, got " .. tostring(PROFILES[601].guide.step))
want(PROFILES[601].guide.awarded[1] == true, "step awarded after retry")
want(p:GetAttribute("DW_Shards") == 250, "Shards not paid twice, got " .. tostring(p:GetAttribute("DW_Shards")))
want(p:GetAttribute("W_Glimmer") == 20, "Glimmer paid once, got " .. tostring(p:GetAttribute("W_Glimmer")))
want(#walletCalls == 2, "Glimmer retried once, got " .. tostring(#walletCalls))
print("PASS6 R14 WALLET OK")
"""

SPEC_DUST = r"""
local p = newPlayer("DustFail", 602)
PROFILES[602] = { guide = guideProfile(1, true) }
PlayersMock.list = { p }
Guidance.start()
walletFail = false
local oldDust = deepMock.addDust
deepMock.addDust = function() return nil end
Guidance.seamBroke(p, "tutorial")
want(PROFILES[602].guide.step == 1, "step stays 1 while Shards fail, got " .. tostring(PROFILES[602].guide.step))
want(PROFILES[602].guide.awarded[1] == nil, "step is not marked awarded before Shards succeed")
want((p:GetAttribute("DW_Shards") or 0) == 0, "Shards not paid on failure")
deepMock.addDust = oldDust
Guidance.seamBroke(p, "tutorial")
want(PROFILES[602].guide.step == 2, "step advances after the Shards retry, got " .. tostring(PROFILES[602].guide.step))
want(p:GetAttribute("DW_Shards") == 250, "Shards paid once, got " .. tostring(p:GetAttribute("DW_Shards")))
want(p:GetAttribute("W_Glimmer") == 20, "Glimmer paid once, got " .. tostring(p:GetAttribute("W_Glimmer")))
want(#walletCalls == 1, "Glimmer not paid twice, calls " .. tostring(#walletCalls))
print("PASS6 R14 DUST OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")

    def test_award_pays_before_marking_and_advance_stops_on_failure(self) -> None:
        award = self.raw[self.raw.index("local function award"):self.raw.index("local function advance")]
        self.assertIn("if not allPaid then", award)
        self.assertIn("return false", award)
        self.assertIn('if wok and result ~= false and result ~= nil then', award)
        self.assertLess(award.index("well.addDust"), award.index("s.awarded[index] = true"))
        self.assertLess(award.index("Wallet.add"), award.index("s.awarded[index] = true"))
        advance = self.raw[self.raw.index("local function advance"):self.raw.index("function Guidance.accept")]
        self.assertIn("if not award(player, s, s.step) then", advance)
        self.assertIn("break", advance)
        self.assertLess(advance.index("if not award(player, s, s.step) then"), advance.index("s.step += 1"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__GUIDE_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide14.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_refused_glimmer_pauses_step_and_retries_without_double_shards(self) -> None:
        self.run_headless(SPEC_WALLET, "PASS6 R14 WALLET OK")

    def test_refused_shards_pause_step_and_retry_without_double_glimmer(self) -> None:
        self.run_headless(SPEC_DUST, "PASS6 R14 DUST OK")


if __name__ == "__main__":
    unittest.main()
