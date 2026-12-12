"""Guard: the numbers in the place contract must match the numbers in the code.

`docs/PLACE-CONTRACT.md` holds the agreed value, the file and the line. This test reads that
table and measures each row in the Luau source, so a rebuild cannot silently undo a fix.

A row in state `open` is a fix that is agreed but not in `src` yet: it prints `DRIFT` and the
suite stays green. A row in state `locked` fails on any other number. An `open` row that has
started to match fails too, so the row cannot stay open after the fix lands.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "docs" / "PLACE-CONTRACT.md"
DOORS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
WELL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"
CAVERN = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"

TOLERANCE = 0.005


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def number(pattern: str, source: str, what: str) -> float:
    found = re.search(pattern, source)
    if not found:
        raise AssertionError("cannot read %s from the source" % what)
    return float(found.group(1))


def rows() -> list[dict]:
    """Every row of the contract table, in file order."""
    found = re.search(r"^## Rows$(.*?)^## ", text(CONTRACT), re.S | re.M)
    if not found:
        raise AssertionError("the Rows table is missing from PLACE-CONTRACT.md")
    table = []
    for line in found.group(1).splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[0] in ("id", "") or set(cells[0]) <= set("- "):
            continue
        table.append({"id": cells[0], "agreed": cells[1], "code": cells[2], "line": int(cells[3]),
                      "how": cells[4], "state": cells[5]})
    if not table:
        raise AssertionError("the Rows table in PLACE-CONTRACT.md is empty")
    return table


def door_clear() -> float:
    source = text(DOORS)
    height = number(r"height = ([0-9.]+),\s*--", source, "Cfg.height")
    lintel = number(r"lintel = ([0-9.]+),", source, "Cfg.lintel")
    sill_height = number(r'piece\(model, "Sill", Vector3\.new\(w, ([0-9.]+),', source, "the Sill height")
    sill_centre = number(r'piece\(model, "Sill".*?at\(0, ([0-9.]+),', source, "the Sill centre")
    return height - lintel - (sill_centre + sill_height / 2)


def well_lip() -> float:
    source = text(WELL)
    height = number(r'"Portal step", Vector3\.new\([0-9.]+, ([0-9.]+),', source, "the Portal step height")
    centre = number(r'"Portal step".*?Vector3\.new\(0, ([0-9.]+), 0\)\)', source, "the Portal step centre")
    return centre + height / 2


def mouth_headroom_detail() -> float:
    source = text(CAVERN)
    course = re.search(r'Vector3\.new\(6\.2, ([0-9.]+), [0-9.]+\)\s*,?\s*\n\s*CFrame\.new\([^\n]*base \+ ([0-9.]+) \+ row \* ([0-9.]+)',
                       source)
    if not course:
        raise AssertionError("cannot read the mouth stone courses")
    height, first, step = (float(value) for value in course.groups())
    courses = (first + 3 * step) - height / 2  # row 3 is the top course, its underside
    return courses


def relative(source: str, part: str) -> float:
    """Underside of a mouth part, relative to `base`."""
    block = re.search(r'"%s".*?CFrame\.new\([^,]+,\s*base \+ ([0-9.]+)' % re.escape(part), source, re.S)
    if not block:
        raise AssertionError("cannot read %s at the mine mouth" % part)
    centre = float(block.group(1))
    height = number(r'"%s", Vector3\.new\([0-9.]+, ([0-9.]+),' % re.escape(part), source,
                    "the %s height" % part)
    return centre - height / 2


def mouth_headroom() -> float:
    source = text(CAVERN)
    landing = re.search(r'"Landing", Vector3\.new\(12, ([0-9.]+), [0-9.]+\), '
                        r"CFrame\.new\(Cavern\.ENTRY\.X, mouthY - ([0-9.]+)", source)
    if not landing:
        raise AssertionError("cannot read the mouth Landing")
    landing_top = -float(landing.group(2)) + float(landing.group(1)) / 2
    lowest = min(relative(source, "Chipped lintel"), relative(source, "Lintel chip"),
                 mouth_headroom_detail())
    return lowest - landing_top


def adopt_branch() -> str:
    source = text(DOORS)
    found = re.search(r"local function buildDoor.*?FindFirstChild\(\"Door_\" \.\. door\.key\)(.*?)\n\tfor ", source, re.S)
    if not found:
        raise AssertionError("cannot find the existing-door path in buildDoor")
    return found.group(1)


READERS = {
    "door-clear": door_clear,
    "well-lip": well_lip,
    "mouth-headroom": mouth_headroom,
}


class ContractTable(unittest.TestCase):
    def test_every_row_names_a_place_and_a_line_that_exists(self) -> None:
        for row in rows():
            with self.subTest(row["id"]):
                path = ROOT / row["code"]
                self.assertTrue(path.is_file(), "%s is missing" % row["code"])
                self.assertGreaterEqual(row["line"], 1)
                self.assertLessEqual(row["line"], len(text(path).splitlines()))
                self.assertIn(row["id"], set(READERS) | {"door-adopt"},
                              "%s has no reader" % row["id"])

    def test_rows_match_the_code(self) -> None:
        for row in rows():
            with self.subTest(row["id"]):
                if row["id"] == "door-adopt":
                    self.check_adopt(row)
                    continue
                live = READERS[row["id"]]()
                agreed = float(row["agreed"])
                same = abs(live - agreed) <= TOLERANCE
                if row["state"] == "locked":
                    self.assertTrue(same, "%s: agreed %.2f, code %.2f" % (row["id"], agreed, live))
                elif same:
                    self.fail("%s now reads %.2f, so the fix is in: change its state to locked"
                              % (row["id"], live))
                else:
                    print("DRIFT %s: agreed %.2f, code %.2f (%s line %d)"
                          % (row["id"], agreed, live, row["code"], row["line"]))

    def check_adopt(self, row: dict) -> None:
        branch = adopt_branch()
        adopted = "TravelPlaceId" in branch and "SetAttribute" in branch
        if row["state"] == "locked":
            self.assertTrue(adopted, "buildDoor still returns an existing door untouched")
        elif adopted:
            self.fail("buildDoor now adopts an existing door: change door-adopt to locked")
        else:
            print("DRIFT door-adopt: buildDoor returns an existing door untouched (%s line %d)"
                  % (row["code"], row["line"]))


if __name__ == "__main__":
    unittest.main()
