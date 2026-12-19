"""NPC pass 20 round 01: Marlow gets a three-line dialog exchange"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round01(unittest.TestCase):
    def test_three_short_lines(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            town = H.text(path)
            folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
            block = re.search(r'id = "shopkeeper".*?lines = \{(.*?)\},', folk, re.S)
            self.assertIsNotNone(block, path)
            lines = re.findall(r'"([^"]+)"', block.group(1))
            self.assertEqual(3, len(lines), f"{lines} {path}")
            self.assertEqual('Tools, lanterns and a fair price in Shards.', lines[0], path)
            self.assertEqual(len(lines), len(set(lines)), f"{lines} {path}")
            for line in lines:
                self.assertTrue(1 <= len(line.encode("utf-8")) <= 46, line)
        self.assertEqual(H.text(H.BETA / "server" / "TownFolk.luau"), H.text(H.MAP / "Server" / "TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
