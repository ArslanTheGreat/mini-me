"""Pass 110: no rig or probe may touch a player who is really playing.

The owner was jittering in place while the pickaxe rig ran, because the rig took the first real player,
put a Tool in his Backpack and kept writing his HumanoidRootPart. These tests hold the guard in place.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
RIG = BETA / "scripts" / "rig" / "pickaxe_tests.luau"
GUARD = BETA / "scripts" / "rig" / "guard.luau"
RUNNER = BETA / "scripts" / "rig" / "run_pickaxe_tests.py"
DEBUG_PROBE = BETA / "src" / "server" / "DebugProbe.luau"

REFUSAL = "NOT TOUCHING: %d player(s) in the server (%s); the rig works on RigDummy only"
PROBE_REFUSAL = "REFUSED: %d player(s) in the server (%s); the rig only runs in a place with no player"


def code_only(text: str) -> str:
    """Drop comment lines, so a comment that explains the old bug is not read as code."""
    return "\n".join(line for line in text.splitlines() if not line.strip().startswith("--"))


class RigGuard(unittest.TestCase):
    def setUp(self) -> None:
        self.rig = RIG.read_text(encoding="utf-8")

    def test_rig_refuses_when_a_player_is_present(self) -> None:
        self.assertIn(REFUSAL, self.rig, "the rig must print the refusal line")
        self.assertIn("refuseIfPlayers", self.rig, "the rig must call the guard before it does anything")
        # the guard must run before the dummy is built
        self.assertLess(self.rig.index("refuseIfPlayers(\"Rig\")"), self.rig.index("buildDummy"))

    def test_rig_checks_the_beta_place(self) -> None:
        self.assertIn("102583151469622", self.rig, "the rig must know the BETA place id")
        self.assertIn("game.PlaceId", self.rig, "the rig must read the place id")

    def test_rig_builds_its_own_dummy(self) -> None:
        self.assertIn("RigDummy", self.rig)
        self.assertIn("HumanoidRigType.R6", self.rig)
        self.assertIn("EquipTool", self.rig, "the tool must be equipped on the dummy")

    def test_rig_never_takes_the_first_player(self) -> None:
        body = code_only(self.rig)
        self.assertNotIn("GetPlayers()[1]", body, "the rig must never take the first real player")
        self.assertNotIn("testPlayer", body, "the old player-based rig must be gone")

    def test_tap_tests_skip_without_a_player(self) -> None:
        self.assertIn('skip("4 tap path"', self.rig)
        self.assertIn('skip("7 tap swing"', self.rig)
        self.assertIn("needs a LocalPlayer", self.rig)

    def test_guard_module_holds_the_same_line(self) -> None:
        text = GUARD.read_text(encoding="utf-8")
        self.assertIn(REFUSAL, text)
        self.assertIn("102583151469622", text)

    def test_runner_reports_nothing_tested(self) -> None:
        text = RUNNER.read_text(encoding="utf-8")
        self.assertIn("no PASS, FAIL or SKIP line", text)
        self.assertIn("return 3", text)
        self.assertIn("SKIP", text)


class OtherProbes(unittest.TestCase):
    def test_debug_probe_refuses_to_move_a_player(self) -> None:
        text = DEBUG_PROBE.read_text(encoding="utf-8")
        self.assertIn(PROBE_REFUSAL, text)
        self.assertGreaterEqual(text.count('refuseIfPlayers("Probe")'), 3,
                                "every DebugProbe function that writes a root must be gated")

    def test_every_probe_that_moves_a_root_is_gated(self) -> None:
        ungated = []
        for path in sorted((BETA / "tools" / "probe").glob("*.luau")):
            text = path.read_text(encoding="utf-8")
            if "HumanoidRootPart" not in text and "root.CFrame" not in text:
                continue
            if "Pass 110 guard" not in text:
                ungated.append(path.name)
        self.assertEqual(ungated, [], f"probes that can move a player are not gated: {ungated}")

    def test_python_drivers_have_the_guard(self) -> None:
        for name in ("walk.py", "walk2.py", "castshots.py"):
            path = BETA / "tools" / name
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIn("_refuse_if_players", text, f"{name} must refuse when a player is present")

    def test_no_rig_file_takes_the_first_player(self) -> None:
        offenders = []
        for path in list((BETA / "scripts" / "rig").glob("*.luau")) + list((BETA / "scripts" / "rig").glob("*.py")):
            if "GetPlayers()[1]" in code_only(path.read_text(encoding="utf-8")):
                offenders.append(path.name)
        self.assertEqual(offenders, [], f"rig files still take the first player: {offenders}")

DUMMY_SKIP = ("a dummy cannot activate a Tool (no Player): "
              "checked Handle, RequiresHandle and toolanim instead")


class DummyActivation(unittest.TestCase):
    """Pass 113: a Tool raises Activated for a character a Player drives, and RigDummy has no Player.

    Asking the dummy for Activated was asking for something impossible, so that line failed every run and
    told us nothing about the tool. The test is honest now: it prints what a dummy can prove, and SKIP for the
    part it cannot. A PASS is still allowed, but only with a real count and the tool in the dummy's hand.
    """

    def setUp(self) -> None:
        self.rig = RIG.read_text(encoding="utf-8")

    def test_manual_activate_says_it_is_impossible_on_a_dummy(self) -> None:
        self.assertIn(DUMMY_SKIP, self.rig, "the impossible part must be stated in plain words")

    def test_manual_activate_skips_instead_of_failing(self) -> None:
        self.assertIn('skip("1 ManualActivate"', self.rig, "the impossible part must be a SKIP")
        self.assertNotIn('report(false, "1 ManualActivate"', self.rig,
                         "a dummy that cannot activate must not be reported as a tool failure")
        self.assertIn("SKIP", self.rig, "the rig helper prints SKIP") 

    def test_manual_activate_pass_needs_a_real_count_and_the_hand(self) -> None:
        guard = "inHand and hasHandle and tool.RequiresHandle and fired >= 1"
        self.assertIn(guard, self.rig, "a PASS must require the tool in the hand and a real Activated count")
        self.assertLess(self.rig.index(guard), self.rig.index('report(true, "1 ManualActivate"'),
                        "the guard must come before the PASS")

    def test_manual_activate_still_checks_the_handle_and_the_legacy_swing(self) -> None:
        start = self.rig.index("-- 1. ManualActivationOnly")
        end = self.rig.index("-- 5. it is a real Tool with a Handle", start)
        block = self.rig[start:end]
        self.assertIn('tool:FindFirstChild("Handle")', block, "the dummy proof must still check the Handle")
        self.assertIn("tool.RequiresHandle", block, "the dummy proof must still check RequiresHandle")
        self.assertIn('legacy.Value == "Slash"', block, "the dummy proof must still check toolanim = Slash")
        self.assertIn('tool.ManualActivationOnly = true', block, "the test still exercises ManualActivationOnly")

    def test_manual_activate_prints_measured_numbers(self) -> None:
        start = self.rig.index("-- 1. ManualActivationOnly")
        end = self.rig.index("-- 5. it is a real Tool with a Handle", start)
        self.assertIn("[Rig] measured:", self.rig[start:end],
                      "the skip must still print what was measured")

if __name__ == "__main__":
    unittest.main()
