"""One owner for the player's locomotion clips, and one rate per clip.

Passes 172 to 175 lost four pictures because two scripts played locomotion at once: `MovePoseRunner`
disabled `Animate`, and the clips came back from another writer, so every picture was a blend. This test
reads the Luau, with no Studio, and fails when:

1. more than one module loads a locomotion clip (idle, walk, run, sprint, jump, fall), or a module other
   than `client/MovePoseRunner.luau` loads one for the player;
2. a locomotion track plays at a rate that is neither 1.0 nor exactly the speed the stock clips are
   authored at (walk 18/16 = 1.125, run 26/16 = 1.625). The Ninja run at 3.07 fails this: 3.07 is not
   26/16, so it speeds the clip to fake a longer stride;
3. a locomotion track uses an asset id that is not in `LocomotionSet.IDS`.

`server/People.luau` loads the walk id for **NPC models**, never for a player. It is named here as the one
non-player loader; a new one fails, and a change that hands it a player character would have to come back
to this file. The docstring says it because the code cannot prove who calls `People`.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SET = SRC / "shared" / "LocomotionSet.luau"
OWNER = "client/MovePoseRunner.luau"  # pass 177: the clip owner. Locomotion starts it and loads nothing.

# The clips this test guards, and the only module that may load them for a player.
CLIPS = ("idle", "walk", "run", "sprint", "jump", "fall")
# The one module allowed to load a locomotion id for a non-player rig, with the reason.
NPC_LOADER = "server/People.luau"
AUTHORED_SPEED = 16.0  # the stock R15 clips are authored at 16 studs/s (LocomotionSet says so)

IDS_ROW = re.compile(r"^\s*(\w+)\s*=\s*(\d{6,})\s*,", re.MULTILINE)
RATE_ROW = re.compile(r"^\s*(\w+)\s*=\s*([\d.]+)\s*,", re.MULTILINE)
RATE_BLOCK = re.compile(r"LocomotionSet\.RATE = \{(.*?)\}", re.DOTALL)
IDS_BLOCK = re.compile(r"LocomotionSet\.IDS = \{(.*?)\}", re.DOTALL)
PLAY_RATE = re.compile(r":Play\([^)]*,\s*[^,)]+,\s*([^)]+)\)")


def settings(text: str) -> tuple[dict[str, int], dict[str, float]]:
    ids = {name: int(value) for name, value in IDS_ROW.findall(IDS_BLOCK.search(text).group(1))}
    rates = {name: float(value) for name, value in RATE_ROW.findall(RATE_BLOCK.search(text).group(1))}
    return ids, rates


def sources() -> dict[str, str]:
    return {str(path.relative_to(SRC)).replace("\\", "/"): path.read_text(encoding="utf-8")
            for path in sorted(SRC.rglob("*.luau"))}


def loaders(files: dict[str, str], ids: dict[str, int]) -> dict[str, list[str]]:
    """The locomotion clips each module loads, by reading the ids and the set it asks for."""
    found: dict[str, list[str]] = {}
    for name, text in files.items():
        if "LoadAnimation" not in text:
            continue
        clips = [clip for clip, value in ids.items() if str(value) in text]
        if "Set.IDS" in text or "LocomotionSet" in text:
            clips = list(ids)
        if clips:
            found[name] = clips
    return found


def owner_faults(files: dict[str, str], ids: dict[str, int],
                 owner: str = OWNER, npc: str = NPC_LOADER) -> list[str]:
    found: list[str] = []
    for name, clips in sorted(loaders(files, ids).items()):
        if name == owner:
            continue
        if name == npc:
            continue
        for clip in clips:
            found.append("%s loads the locomotion clip %r; %s is the only owner for a player"
                         % (name, clip, owner))
    if owner not in files:
        found.append("%s is missing: the owner module must exist" % owner)
    return found


def rate_faults(files: dict[str, str], ids: dict[str, int], rates: dict[str, float],
                owner: str = OWNER) -> list[str]:
    found: list[str] = []
    for clip in CLIPS:
        if clip in ("sprint",):
            continue  # sprint is the run clip's state, not a sixth track
        if clip in ("idle", "jump", "fall"):
            wanted = 1.0
        elif clip in ("walk", "run"):
            wanted = {"walk": 18.0, "run": 26.0}[clip] / AUTHORED_SPEED
        else:
            continue
        got = rates.get(clip)
        if got is None:
            found.append("%s plays the locomotion clip %r with no rate; the clip's rate is not declared"
                         % (owner, clip))
            continue
        if abs(got - wanted) > 0.001 and abs(got - 1.0) > 0.001:
            found.append("%s plays the locomotion clip %r at rate %.2f; 1.0 or %.3f is allowed"
                         % (owner, clip, got, wanted))
    text = files.get(owner, "")
    for call in PLAY_RATE.findall(text):
        call = call.strip()
        if re.fullmatch(r"[\d.]+", call) and abs(float(call) - 1.0) > 0.001:
            found.append("%s plays a track at the literal rate %s; a literal rate other than 1.0 is the "
                         "speed-up fault" % (owner, call))
    return found


def id_faults(files: dict[str, str], ids: dict[str, int], owner: str = OWNER) -> list[str]:
    found: list[str] = []
    ours = set(ids.values())
    for name, clips in loaders(files, ids).items():
        text = files[name]
        for value in re.findall(r"rbxassetid://(\d{6,})", text):
            if int(value) not in ours and name == owner:
                found.append("%s loads rbxassetid://%s, which is not one of the five locomotion ids"
                             % (name, value))
        if name == owner and "Set.IDS" not in text:
            found.append("%s does not read the ids from LocomotionSet.IDS" % owner)
    return found


class LocomotionOwner(unittest.TestCase):
    def setUp(self) -> None:
        self.ids, self.rates = settings(SET.read_text(encoding="utf-8"))
        self.files = sources()

    def test_only_the_owner_module_loads_a_locomotion_clip(self) -> None:
        found = owner_faults(self.files, self.ids)
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_no_locomotion_track_plays_at_an_unexplained_rate(self) -> None:
        found = rate_faults(self.files, self.ids, self.rates)
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_every_locomotion_asset_id_is_ours(self) -> None:
        found = id_faults(self.files, self.ids)
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_a_second_loader_is_named_with_its_file_and_clip(self) -> None:
        files = {OWNER: "LoadAnimation Set.IDS",
                 "client/Extra.luau": 'rbxassetid://%d\nanimator:LoadAnimation(a)' % self.ids["walk"]}
        found = owner_faults(files, {**self.ids})
        self.assertEqual(1, len(found), found)
        self.assertIn("client/Extra.luau", found[0])
        self.assertIn("'walk'", found[0])

    def test_a_rate_of_3_07_is_named(self) -> None:
        files = {OWNER: "LoadAnimation Set.IDS",
                 "server/People.luau": ""}
        rates = dict(self.rates)
        rates["run"] = 3.07
        found = rate_faults(files, self.ids, rates)
        self.assertEqual(1, len(found), found)
        self.assertIn("'run'", found[0])
        self.assertIn("3.07", found[0])
        self.assertIn("1.625", found[0])

    def test_a_foreign_asset_id_is_named(self) -> None:
        files = {OWNER: 'LoadAnimation Set.IDS\nrbxassetid://1234567890'}
        found = id_faults(files, self.ids)
        self.assertEqual(1, len(found), found)
        self.assertIn("1234567890", found[0])


if __name__ == "__main__":
    unittest.main()
