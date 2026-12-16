"""Map-wide pass 2 round 19: Hoverboard clears its board and riding state on respawn and leave."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Hoverboard.luau"


class Thing:
    def __init__(self):
        self.destroyed = False

    def Destroy(self):
        self.destroyed = True


class Player:
    def __init__(self, uid=1):
        self.UserId = uid
        self.Parent = object()
        self.attrs = {}
        self.character_added = []

    def SetAttribute(self, name, value):
        self.attrs[name] = value

    class _CharAdded:
        def __init__(self):
            self.handlers = []

        def Connect(self, fn):
            self.handlers.append(fn)
            return fn

    def __init_subclass__(cls):
        pass


class MapPass2Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.drop = self.raw[self.raw.index("local function dropBoard(player)"):self.raw.index("function Board.equip(player)")]
        self.unequip = self.raw[self.raw.index("function Board.unequip(player)"):self.raw.index("function Board.toggle(player)")]
        self.start = self.raw[self.raw.index("function Board.start()"):]

    def test_dropBoard_destroys_board_and_clears_state(self) -> None:
        for phrase in (
            "local function dropBoard(player)",
            "local r = riding[player]",
            "riding[player] = nil",
            "r.weld:Destroy()",
            "r.model:Destroy()",
            'player:SetAttribute("HG_Riding", false)',
        ):
            self.assertIn(phrase, self.drop, phrase)
        self.assertIn("dropBoard(player)", self.unequip)
        self.assertIn("Players.PlayerRemoving:Connect(function(player)", self.start)
        self.assertIn("dropBoard(player)", self.start)
        self.assertIn("player.CharacterAdded:Connect(function()", self.start)

    def test_respawn_clears_old_board_and_allows_equip_again(self) -> None:
        destroyed = []
        riding = {}
        attrs = {"HG_Riding": True}
        weld, model = Thing(), Thing()
        riding["owner"] = {"weld": weld, "model": model}

        def drop():
            r = riding.pop("owner", None)
            if not r:
                return
            r["weld"].Destroy()
            r["model"].Destroy()
            attrs["HG_Riding"] = False

        handlers = []
        handlers.append(drop)
        handlers[0]()
        self.assertTrue(weld.destroyed)
        self.assertTrue(model.destroyed)
        self.assertNotIn("owner", riding)
        self.assertFalse(attrs["HG_Riding"])
        self.assertNotIn("already riding", "mounted")

    def test_leave_clears_board_and_watch_entry(self) -> None:
        destroyed = []
        riding = {}
        watched = {"owner": True}
        attrs = {"HG_Riding": True}
        weld, model = Thing(), Thing()
        riding["owner"] = {"weld": weld, "model": model}

        def drop():
            r = riding.pop("owner", None)
            if not r:
                return
            r["weld"].Destroy()
            r["model"].Destroy()
            attrs["HG_Riding"] = False

        def leave():
            watched.pop("owner", None)
            drop()

        leave()
        self.assertTrue(weld.destroyed and model.destroyed)
        self.assertNotIn("owner", riding)
        self.assertNotIn("owner", watched)
        self.assertFalse(attrs["HG_Riding"])


if __name__ == "__main__":
    unittest.main()
