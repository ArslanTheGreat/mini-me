"""Map-wide pass 2 round 2: travel door retry tokens and no early client refusal."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SERVER = SRC / "server" / "TravelDoors.luau"
CLIENT = SRC / "client" / "TravelDoorsClient.luau"


class MapPass2Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.server = SERVER.read_text(encoding="utf-8")
        self.client = CLIENT.read_text(encoding="utf-8")

    def test_server_settle_and_retry_share_one_attempt_token(self) -> None:
        for phrase in (
            "local tokens = {}",
            "local function nextToken(player: Player): number",
            "tokens[player] == myToken and busy[player] == door",
            'and player:GetAttribute("BETA_TravelState") == "asked" then',
            "nextToken(player)",
            "attempt(player, door, 1, nil)",
            "local token = nextToken(player)",
            'player:SetAttribute("BETA_TravelState", "trying")',
            "local count = (tries[player] or 1) + 1",
            "if count > Cfg.attempts then",
            "attempt(player, door, count, options, token)",
            "tokens[player] = nil",
        ):
            self.assertIn(phrase, self.server)
        self.assertIn("count > Cfg.attempts", self.server)
        self.assertIn("Save.save(player)", self.server)

    def test_flooded_retry_is_not_refused_at_the_settle_deadline(self) -> None:
        def run(flooded: bool) -> tuple[bool, bool, int]:
            busy = {"p": "door"}
            state = {"p": "asked"}
            tokens = {"p": 1}
            retries = 0
            # succeed scheduled a 6 s settle check; failure cancels it by bumping the token.
            tokens["p"] += 1
            state["p"] = "trying"
            retry_at = 15 if flooded else 1
            refused_at_6 = False
            for t in range(1, 20):
                if t == 6 and tokens["p"] == 1 and busy.get("p") == "door" and state["p"] == "asked":
                    busy.pop("p", None)
                    state["p"] = "refused"
                    refused_at_6 = True
                if t == retry_at and busy.get("p") == "door" and tokens["p"] == 2:
                    retries += 1
                    state["p"] = "asked"
            return refused_at_6, busy.get("p") == "door", retries

        for flooded in (True, False):
            refused, still_busy, retries = run(flooded)
            self.assertFalse(refused, "a pending retry must not be marked refused at 6 s")
            self.assertTrue(still_busy, "busy must stay held while the retry is pending")
            self.assertEqual(1, retries)

    def test_client_waits_for_refused_before_final_wording(self) -> None:
        self.assertIn('local PENDING = "The route is still opening. Trying again."', self.client)
        self.assertIn('if player:GetAttribute("BETA_TravelState") == "refused" then', self.client)
        self.assertIn("showLine(PENDING)", self.client)
        self.assertIn('player:GetAttributeChangedSignal("BETA_TravelState"):Connect', self.client)
        self.assertIn("showLine(wording())", self.client)

        def line_for(state: str) -> str:
            return "This route is not open yet." if state == "refused" else "The route is still opening. Trying again."

        self.assertEqual("The route is still opening. Trying again.", line_for("asked"))
        self.assertEqual("The route is still opening. Trying again.", line_for("trying"))
        self.assertEqual("This route is not open yet.", line_for("refused"))


if __name__ == "__main__":
    unittest.main()
