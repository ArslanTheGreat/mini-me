"""Round 7 audit guards: PlayerMoves caches raycast params and stops probing every frame.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
MOVES = CLIENT / "PlayerMoves.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round7Audit(unittest.TestCase):
    def test_one_raycast_params_per_character(self) -> None:
        text = read(MOVES)
        self.assertEqual(1, text.count("RaycastParams.new()"),
                         "only paramsFor creates raycast params; both probes reuse it")
        self.assertIn("local function paramsFor(character: Model): RaycastParams", text)
        self.assertIn("if probeParams and probeParamsChar == character then", text)
        self.assertEqual(2, text.count("local params = paramsFor(character)"))

    def test_vault_probe_runs_only_on_jump_intent(self) -> None:
        text = read(MOVES)
        self.assertIn(
            "if root and jumpNow and isGrounded(hum) and not currentlyClimbing and not currentlyVaulting and forwardDown then",
            text,
            "stepSprint must not probe a vault every frame while forward is held",
        )
        self.assertIn("local obstacle = root and probeVault(hum, root, character)", text,
                      "the jump path still probes once per jump press")

    def test_climb_probe_is_rate_limited_and_direction_keyed(self) -> None:
        text = read(MOVES)
        for phrase in ("local wallProbeCache = nil", "local wallProbeAt = 0",
                       "if not wallProbeCache and now - wallProbeAt >= 0.1 then",
                       "wallProbeAt = now",
                       "wallProbeCache.dir.x - dirX", "wallProbeCache = nil",
                       "probeParams = nil", "wallProbeAt = 0"):
            self.assertIn(phrase, text)
        self.assertIn("wallProbeCache = probeClimbWall(hum, root, character)", text)


if __name__ == "__main__":
    unittest.main()
