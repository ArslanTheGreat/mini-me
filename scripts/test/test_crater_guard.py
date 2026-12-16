"""A landing crater is never a hole, never built per landing, and never a floor Destroy.

The mine floor already drops the character near the seams, so a crater that collides or moves floor
geometry would make that worse. These checks read the source only, with comments stripped first:

* every crater or landing-impact Part in `src` is created with `CanCollide = false` and `Anchored = true`;
* no landing or hit handler creates a Part with `Instance.new` - a crater and its dust come from a fixed pool
  (a pooled Sound setup is not a crater or dust Part);
* no landing path destroys floor geometry.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"

CRATER_FILE = re.compile(r"crater|landing|impact|footdust|foot_dust", re.I)
CRATER_WORD = re.compile(r"\bcrater\b", re.I)
LANDING_HANDLER = re.compile(r"^\s*(?:local\s+)?function\s+([A-Za-z0-9_.:]*?land[A-Za-z0-9_]*)\s*\(", re.I)
HIT_HANDLER = re.compile(r"^\s*(?:local\s+)?function\s+([A-Za-z0-9_.:]*?(?:hit|strike|impact)[A-Za-z0-9_]*)\s*\(", re.I)
FUNCTION_START = re.compile(r"^\s*(?:local\s+)?function\b")
PART_NEW = re.compile(r"Instance\.new\(\s*[\"'](Part|MeshPart|WedgePart|CornerWedgePart|TrussPart|UnionOperation)[\"']\s*\)")
FLOOR_DESTROY = re.compile(
    r"\b(floor\w*|ground\w*|terrain\w*|seam\w*|rock\w*|step\w*|stair\w*|slab\w*|tile\w*|baseplate|"
    r"hit[.:]Instance|result[.:]Instance|ray[.:]Instance)[.:]Destroy\s*\(", re.I)


def sources(folder: pathlib.Path) -> dict[str, str]:
    return {str(path.relative_to(folder)).replace("\\", "/"): path.read_text(encoding="utf-8")
            for path in sorted(folder.rglob("*.luau"))}


def code(text: str) -> str:
    """Comments cut off each line; a comment cannot look like a crater part."""
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def crater_files(files: dict[str, str]) -> list[str]:
    """Files that hold crater or landing-impact code: by name, or by a `crater` word in the code."""
    return sorted(name for name, text in files.items()
                  if CRATER_FILE.search(name) or CRATER_WORD.search(code(text)))


def functions(text: str):
    """Yield (name, start_line, body) for each top-level-shaped function block."""
    lines = code(text).splitlines()
    index = 0
    while index < len(lines):
        if FUNCTION_START.match(lines[index]):
            start = index
            depth = 0
            end = index
            for j in range(index, len(lines)):
                depth += len(re.findall(r"\bfunction\b", lines[j]))
                depth -= len(re.findall(r"(?m)^\s*end\b", lines[j]))
                end = j
                if depth <= 0:
                    break
            name = re.search(r"function\s+([A-Za-z0-9_.:]*)", lines[start])
            yield (name.group(1) if name and name.group(1) else "<anonymous>", start + 1,
                   "\n".join(lines[start:end + 1]))
            index = max(index + 1, end + 1)
        else:
            index += 1


def handler_match(fn: str):
    """A landing or hit handler name, matched with its parameter list so the pattern can see it."""
    return LANDING_HANDLER.match("function %s(" % fn) or HIT_HANDLER.match("function %s(" % fn)


def part_faults(files: dict[str, str]) -> list[str]:
    """Crater or landing-impact Parts whose body does not say CanCollide = false and Anchored = true."""
    found = []
    for name in crater_files(files):
        lines = code(files[name]).splitlines()
        for number, line in enumerate(lines, 1):
            if not PART_NEW.search(line):
                continue
            block = "\n".join(lines[number - 1:number + 14])
            if re.search(r"\.CanCollide\s*=\s*true\b", block):
                found.append("%s:%d creates a crater part with CanCollide = true - a crater is never a hole" % (name, number))
            elif not re.search(r"\.CanCollide\s*=\s*false\b", block):
                found.append("%s:%d creates a crater part with CanCollide not explicitly false "
                             "(use `.CanCollide = false` in the block) - a crater is never a hole" % (name, number))
            if not re.search(r"\.Anchored\s*=\s*true\b", block):
                found.append("%s:%d creates a crater part with no `Anchored = true` in the block" % (name, number))
            if re.search(r"\.Can(Q|er)y\s*=\s*true\b", block) or re.search(r"\.CanTouch\s*=\s*true\b", block):
                found.append("%s:%d creates a crater part that can query or touch - a crater is never a hole" % (name, number))
    return found


def pool_faults(files: dict[str, str]) -> list[str]:
    """`Instance.new` inside a landing or hit handler, or anywhere in a landing-file handler."""
    found = []
    for name, text in files.items():
        landing_file = bool(CRATER_FILE.search(name))
        for fn, line, body in functions(text):
            if not handler_match(fn) and not landing_file:
                continue
            if PART_NEW.search(body):
                found.append("%s:%d %s creates a Part with Instance.new in a landing or hit path - a crater and its "
                             "dust must come from a fixed pool" % (name, line, fn))
    return found


def floor_destroy_faults(files: dict[str, str]) -> list[str]:
    """A Destroy on floor geometry inside a crater file or a landing handler."""
    found = []
    for name, text in files.items():
        landing_file = bool(CRATER_FILE.search(name))
        targets = []
        if landing_file:
            targets.append((name, 1, code(text)))
        else:
            for fn, line, body in functions(text):
                if handler_match(fn):
                    targets.append((name, line, body))
        for fname, first, body in targets:
            for offset, line_text in enumerate(body.splitlines()):
                m = FLOOR_DESTROY.search(line_text)
                if m:
                    found.append("%s:%d destroys floor geometry (`.%s.Destroy()`) in a landing path - "
                                 "no floor may be removed or moved for a crater" % (fname, first + offset, m.group(1)))
    return found


def all_faults(files: dict[str, str]) -> list[str]:
    return part_faults(files) + pool_faults(files) + floor_destroy_faults(files)


class CraterGuard(unittest.TestCase):
    def setUp(self) -> None:
        self.files = sources(SRC)

    def test_the_files_were_found(self) -> None:
        self.assertGreater(len(self.files), 50)
        self.assertIn("client/PlayerMoves.luau", self.files)

    def test_a_part_with_no_CanCollide_or_Anchored_fails(self) -> None:
        files = {"client/Crater.luau": "local p = Instance.new(\"Part\")\np.Parent = workspace\n"}
        found = part_faults(files)
        self.assertEqual(2, len(found), found)
        self.assertIn("client/Crater.luau:1", found[0])
        self.assertIn("CanCollide not explicitly false", found[0])
        self.assertIn("no `Anchored = true`", found[1])

    def test_a_good_crater_part_passes(self) -> None:
        files = {"client/Crater.luau":
                 "local p = Instance.new(\"Part\")\np.Anchored = true\np.CanCollide = false\n"
                 "p.CanQuery = false\np.CanTouch = false\np.Parent = workspace\n"}
        self.assertEqual([], all_faults(files), all_faults(files))

    def test_CanCollide_true_fails(self) -> None:
        files = {"server/LandingCrater.luau":
                 "local p = Instance.new(\"Part\")\np.Anchored = true\np.CanCollide = true\n"}
        found = part_faults(files)
        self.assertTrue(any("CanCollide = true" in line for line in found), found)

    def test_Instance_new_in_a_landing_handler_fails(self) -> None:
        files = {"client/FootDust.luau":
                 "local function landed(height)\n\tlocal p = Instance.new(\"Part\")\n\tp.Anchored = true\n"
                 "\tp.CanCollide = false\nend\n"}
        found = pool_faults(files)
        self.assertEqual(1, len(found), found)
        self.assertIn("client/FootDust.luau:1", found[0])
        self.assertIn("fixed pool", found[0])

    def test_Instance_new_in_a_hit_handler_fails(self) -> None:
        files = {"server/NewThing.luau":
                 "local function onHit(player, part)\n\tlocal p = Instance.new(\"Part\")\nend\n"}
        found = pool_faults(files)
        self.assertEqual(1, len(found), found)
        self.assertIn("onHit", found[0])

    def test_a_comment_is_not_a_crater_part(self) -> None:
        files = {"client/Crater.luau": "-- Instance.new(\"Part\") was removed\nreturn nil\n"}
        self.assertEqual([], all_faults(files))

    def test_a_floor_Destroy_in_a_landing_handler_fails(self) -> None:
        files = {"server/LandingCrater.luau":
                 "local function craterLanded(hit)\n\thit.Instance:Destroy()\n\tlocal ground = hit.Instance\n"
                 "\tground:Destroy()\nend\n"}
        found = floor_destroy_faults(files)
        self.assertEqual(2, len(found), found)
        self.assertIn("hit.Instance.Destroy()", found[0])

    def test_the_real_tree_has_no_crater_fault(self) -> None:
        found = all_faults(self.files)
        self.assertEqual([], found, "\n".join(found))


if __name__ == "__main__":
    unittest.main()
