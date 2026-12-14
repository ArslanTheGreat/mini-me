"""One animation loader on the Play path, and one named owner for the player's walk.

Three bugs came from a second copy of a movement script, and two of them froze or blended a player:

* **Pass 143:** `CreatureLife` found a creature by model name, and the player's character carried the
  same name, so it froze the player's rig - `WalkSpeed` 0, `JumpPower` 0, the root anchored, the
  `Root` joint disabled. The player joined in `FallingDown` and could not walk.
* **Pass 177:** two scripts loaded the locomotion clips, so every still showed a blend - measured once
  as `HG_run` at weight 0.55 beside `Animation1` at 1.00 and `HG_idle` at 0.45.
* **2026-12-14:** a stale copy of `MovePoseRunner` and `Locomotion` inside the live place destroyed
  `Animate` at spawn, so the walk animation stopped playing.

The repo cannot see inside the place, so it guards the source it can read: exactly one loader of a
player's locomotion clips, and every file that writes `WalkSpeed` or anchors a rig named with its
reason. A file that writes `WalkSpeed` **and** anchors a root is a rig freezer, and it must name the
player guard that keeps a player out.

This test does not prove the place. It proves the repo cannot grow a second copy without a named red.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"

# Every file that calls `Animator:LoadAnimation`, and what it loads. One of these is the Play path.
LOADERS = {
    "client/MovePoseRunner.luau":
        "the player's idle, walk and run from LocomotionSet.IDS - the one loader on the Play path",
    "server/People.luau":
        "NPC idle, walk and cheer from its own table; never a player's locomotion",
    "shared/PickaxeSwing.luau":
        "the pickaxe tool clip on the player's rig, not a locomotion clip",
}

# Every file that writes `Humanoid.WalkSpeed`, and why it may.
WALK_WRITERS = {
    "client/PlayerMoves.luau": "the base walk 18 and sprint 26, and the restore at spawn",
    "client/TalkBox.luau": "stops the walk while a talk box is open, thenrestores it",
    "shared/PickaxeSwing.luau": "saves the walk speed and puts it back after a swing",
    "server/CreatureLife.luau": "a creature rig only: refused for a player by belongsToPlayer",
    "server/SeamRush.luau": "slows a player while a rush is on, then restores",
    "server/Hoverboard.luau": "the board speed, and the walk it puts back",
    "server/People.luau": "NPC walk speeds: 5 for the town, the rig's own for a walker",
}

# Files that write WalkSpeed AND anchor a root: a rig freezer, and each names its player guard.
RIG_ANCHORS = {
    "server/CreatureLife.luau": "belongsToPlayer",
    "server/People.luau": "an NPC model that People built, never a player",
}


def sources(folder: pathlib.Path) -> dict[str, str]:
    """Every Luau file under `src`, keyed by its path from `src`."""
    return {str(path.relative_to(folder)).replace("\\", "/"): path.read_text(encoding="utf-8")
            for path in sorted(folder.rglob("*.luau"))}


def code(text: str) -> str:
    """The text with every `--` comment cut off each line, so a comment cannot look like a call."""
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def loaders(files: dict[str, str]) -> list[str]:
    """The files that call `Animator:LoadAnimation` outside a comment."""
    return sorted(name for name, text in files.items() if re.search(r":LoadAnimation\(", code(text)))


def walk_writers(files: dict[str, str]) -> list[str]:
    """The files that write `WalkSpeed` outside a comment."""
    return sorted(name for name, text in files.items() if re.search(r"\bWalkSpeed\s*=", code(text)))


def anchorers(files: dict[str, str]) -> list[str]:
    """The files that anchor a rig's root with `root.Anchored = true` outside a comment.

    A scene prop (`p.Anchored = true`) is not a rig and does not count.
    """
    return sorted(name for name, text in files.items()
                  if re.search(r"\broot\.Anchored\s*=\s*true", code(text), re.I))


def loader_faults(files: dict[str, str], named: dict[str, str] | None = None) -> list[str]:
    """One line per loader that is not in the named table."""
    named = LOADERS if named is None else named
    return ["%s calls LoadAnimation and is not a named loader: say what it loads and who starts it"
            % name for name in loaders(files) if name not in named]


def writer_faults(files: dict[str, str], named: dict[str, str] | None = None) -> list[str]:
    """One line per WalkSpeed writer, and per rig anchor, that is not in the named table."""
    named = WALK_WRITERS if named is None else named
    found = ["%s writes WalkSpeed and is not a named writer: say why it may and what starts it"
             % name for name in walk_writers(files) if name not in named]
    for name in anchorers(files):
        if name in walk_writers(files) and name not in RIG_ANCHORS:
            found.append("%s writes WalkSpeed and anchors a root with no player guard named: that is "
                         "how pass 143 froze the player" % name)
    return found


def guard_faults(text: str, guard: str = "belongsToPlayer") -> list[str]:
    """One line when a rig freezer does not refuse a player before it freezes the rig."""
    frozen = text.find("hum.WalkSpeed = 0")
    if frozen < 0:
        return []
    asked = text.find(guard)
    if asked < 0:
        return ["the rig freezer writes WalkSpeed = 0 and never names %s, so a player can be frozen"
                % guard]
    if asked > frozen:
        return ["%s is checked after WalkSpeed = 0, so the player is frozen before the guard runs"
                % guard]
    return []


class OnePlayDriver(unittest.TestCase):
    def setUp(self) -> None:
        self.files = sources(SRC)

    def test_the_files_were_found(self) -> None:
        self.assertGreater(len(self.files), 50, "the scan found almost no source files")
        self.assertIn("client/MovePoseRunner.luau", self.files)
        self.assertIn("client/Locomotion.luau", self.files)

    def test_one_player_loader_on_the_play_path(self) -> None:
        self.assertEqual([], loader_faults(self.files), "\n".join(loader_faults(self.files)))
        player = [name for name in loaders(self.files)
                  if LOADERS.get(name, "").startswith("the player's")]
        self.assertEqual(["client/MovePoseRunner.luau"], player,
                         "exactly one file may load a player's clips: %s" % player)

    def test_the_starter_does_not_load_a_clip(self) -> None:
        text = self.files["client/Locomotion.luau"]
        self.assertNotIn("LoadAnimation", code(text),
                         "Locomotion starts the runner; a loader here is the pass 177 blend again")

    def test_a_second_loader_is_named_with_its_file(self) -> None:
        files = dict(self.files)
        files["client/Extra.luau"] = "local a = Instance.new('Animation')\nanimator:LoadAnimation(a)"
        found = loader_faults(files)
        self.assertEqual(1, len(found), found)
        self.assertIn("client/Extra.luau", found[0])

    def test_a_comment_is_not_a_loader(self) -> None:
        files = {"client/Quiet.luau": "-- animator:LoadAnimation(a) was removed\nreturn nil"}
        self.assertEqual([], loader_faults(files))

    def test_every_walk_writer_is_named(self) -> None:
        found = writer_faults(self.files)
        self.assertEqual([], found, "\n".join(found))

    def test_a_new_walk_writer_with_no_flag_fails(self) -> None:
        files = dict(self.files)
        files["server/NewThing.luau"] = "hum.WalkSpeed = 0"
        found = writer_faults(files)
        self.assertEqual(1, len(found), found)
        self.assertIn("server/NewThing.luau", found[0])

    def test_a_new_rig_freezer_with_no_guard_fails(self) -> None:
        files = dict(self.files)
        files["server/NewRig.luau"] = "hum.WalkSpeed = 0\nroot.Anchored = true"
        found = writer_faults(files)
        self.assertTrue(any("server/NewRig.luau" in line and "player guard" in line for line in found),
                        found)

    def test_the_creature_rig_refuses_a_player_before_it_freezes(self) -> None:
        found = guard_faults(self.files["server/CreatureLife.luau"])
        self.assertEqual([], found, "\n".join(found))

    def test_a_late_guard_is_named(self) -> None:
        late = "local function prepareRig(m)\n\thum.WalkSpeed = 0\n\tif belongsToPlayer(m) then return end\nend"
        found = guard_faults(late)
        self.assertEqual(1, len(found), found)
        self.assertIn("after WalkSpeed = 0", found[0])


if __name__ == "__main__":
    unittest.main()
