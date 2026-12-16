"""Pass 3 round 12: the core reveal card opens only for a real core drop toast."""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
REVEAL = SRC / "client" / "VillageReveal.luau"
MINING = SRC / "server" / "PhysicalMining.luau"
CUTTING = SRC / "server" / "CuttingHouse.luau"

DROP_PATTERN = r"^Found a Tier %d+ core %(%w+%)$"


class MapPass3Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = REVEAL.read_text(encoding="utf-8")
        self.code = "\n".join(line.split("--", 1)[0] for line in self.raw.splitlines())
        self.mining = MINING.read_text(encoding="utf-8")
        self.cutting = CUTTING.read_text(encoding="utf-8")

    def test_reveal_uses_an_anchored_drop_toast_guard(self) -> None:
        for phrase in (
            "local function isDropToast(text: any): boolean",
            f'string.find(text, "{DROP_PATTERN}") ~= nil',
            "if isDropToast(text) then",
        ):
            self.assertIn(phrase, self.code, phrase)
        self.assertNotIn('string.find(text, "core")', self.code,
                         "the old broad substring guard pops the card on every core mention")

    def test_only_drop_toasts_open_the_card(self) -> None:
        def is_drop(text: object) -> bool:
            return isinstance(text, str) and re.search(r"^Found a Tier \d+ core \(\w+\)$", text) is not None

        accepted = (
            "Found a Tier 1 core (I)",
            "Found a Tier 3 core (IV)",
            "Found a Tier 5 core (V)",
        )
        for text in accepted:
            self.assertTrue(is_drop(text), text)
        rejected = (
            "Took Tier 1 core (I), 1 cores in the bag",
            "Loose core: E cuts it, Q takes it",
            "No cores to cut",
            "The cut failed, your core is safe",
            "Cores are not kept in this place",
            "This seam needs a Guild pick.",
            "Found a Tier core (I)",
            "Found a Tier 1 core (I) extra",
            "",
        )
        for text in rejected:
            self.assertFalse(is_drop(text), text)

    def test_guard_matches_the_real_server_toasts_and_the_parser_stays(self) -> None:
        self.assertIn('Save.toast, player, "Found a " .. tostring(coreRow.label)', self.mining)
        self.assertIn('string.format("Took %s, %d cores in the bag", tostring(row.label), held)', self.mining)
        self.assertIn('"Loose core: E cuts it, Q takes it"', self.mining)
        self.assertIn('"No cores to cut"', self.cutting)
        self.assertIn('"The cut failed, your core is safe"', self.cutting)
        self.assertIn('string.match(text, "Tier (%d+) core %((%w+)%)")', self.code)
        self.assertIn("local toastToken = 0", self.code)
        self.assertIn("hide(token)", self.code)


if __name__ == "__main__":
    unittest.main()
