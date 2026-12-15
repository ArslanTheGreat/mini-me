"""Guard: the core drop path must read Config.coreChance and honour guaranteedCore.

The economy finding on 2026-12-15 found that PhysicalMining.popCore dropped a core on every
break while Config.coreChance = 1 / 3 sat unread, and Config.nodes.tutorial.guaranteedCore was
never read either. These checks read src as text with comments stripped, so a comment cannot
look like a live read. The real tree is expected to be red until the build chat lands the fix.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CONFIG = "shared/Config.luau"
DROP = "server/PhysicalMining.luau"


def sources(folder: pathlib.Path) -> dict[str, str]:
    return {path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8")
            for path in sorted(folder.rglob("*.luau"))}


def strip_comments(text: str) -> str:
    """Remove Luau line and block comments, preserving line numbers."""
    text = re.sub(r"--\[\[.*?\]\]", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def line_of(text: str, pattern: str) -> int | None:
    for number, line in enumerate(text.splitlines(), 1):
        if re.search(pattern, line):
            return number
    return None


def faults(files: dict[str, str]) -> list[str]:
    """Dead core settings: defined in Config.luau but not read by the core drop path."""
    config = strip_comments(files.get(CONFIG, ""))
    drop = strip_comments(files.get(DROP, ""))
    found: list[str] = []

    core_line = line_of(config, r"\bcoreChance\s*=")
    if core_line is not None:
        core_read = re.search(r"\bcoreChance\b", drop) or re.search(r"\bcoreRoll\s*\(", drop)
        if not core_read:
            readers = sorted(
                name for name, raw in files.items()
                if name not in (CONFIG, DROP) and re.search(r"\bcoreChance\b", strip_comments(raw))
            )
            if readers:
                detail = "the core drop path never reads it (only %s mentions it)" % ", ".join(readers)
            else:
                detail = "nothing outside %s reads it" % CONFIG
            found.append(
                "%s:%d defines Config.coreChance but %s - dead config" % (CONFIG, core_line, detail)
            )

    guarantee_line = line_of(config, r"\bguaranteedCore\s*=")
    if guarantee_line is not None and not re.search(r"\bguaranteedCore\b", drop):
        readers = sorted(
            name for name, raw in files.items()
            if name not in (CONFIG, DROP) and re.search(r"\bguaranteedCore\b", strip_comments(raw))
        )
        if readers:
            detail = "the core drop path never reads it (only %s mentions it)" % ", ".join(readers)
        else:
            detail = "nothing outside %s reads it" % CONFIG
        found.append(
            "%s:%d defines Config.nodes.guaranteedCore but %s - dead config" % (CONFIG, guarantee_line, detail)
        )

    return found


def config_text(*, core: bool = True, guarantee: bool = True) -> str:
    lines = ["local Config = {}", "Config.tierWeights = { 50, 27, 14, 7, 2 }"]
    if core:
        lines.append("Config.coreChance = 1 / 3")
    if guarantee:
        lines += ["Config.nodes = {", "\ttutorial = { hits = 3, guaranteedCore = true },", "}"]
    return "\n".join(lines) + "\n"


class CoreChanceGuard(unittest.TestCase):
    def test_the_real_tree_reads_core_chance_and_guaranteed_core(self) -> None:
        self.files = sources(SRC)
        self.assertIn(CONFIG, self.files)
        self.assertIn(DROP, self.files)
        config = strip_comments(self.files[CONFIG])
        self.assertRegex(config, r"\bcoreChance\s*=\s*1\s*/\s*3\b",
                         "Config.coreChance must stay one in three")
        found = faults(self.files)
        self.assertFalse(found, "core drop path is not honest: " + "; ".join(found))

    def test_core_chance_must_be_read_by_the_core_drop_path(self) -> None:
        files = {CONFIG: config_text(guarantee=False), DROP: "local function popCore()\nend\n"}
        found = faults(files)
        self.assertEqual(1, len(found), found)
        self.assertIn("coreChance", found[0])
        self.assertNotIn("guaranteedCore", found[0])

        # An uncalled helper that reads the value does not make it live.
        files["shared/Mining.luau"] = "function Mining.coreRoll(roll)\n\treturn roll < Config.coreChance\nend\n"
        found = faults(files)
        self.assertEqual(1, len(found), found)
        self.assertIn("shared/Mining.luau", found[0])

        files[DROP] = "local function popCore()\n\tif math.random() >= Config.coreChance then return end\nend\n"
        self.assertEqual([], faults(files))

        files[DROP] = "local function popCore()\n\tif not Mining.coreRoll(math.random()) then return end\nend\n"
        self.assertEqual([], faults(files))

    def test_guaranteed_core_must_be_read_by_the_core_drop_path(self) -> None:
        files = {
            CONFIG: config_text(),
            DROP: "local function popCore()\n\tif math.random() >= Config.coreChance then return end\nend\n",
        }
        found = faults(files)
        self.assertEqual(1, len(found), found)
        self.assertIn("guaranteedCore", found[0])
        self.assertNotIn("coreChance", found[0])

        files[DROP] = (
            "local function popCore(seam)\n"
            "\tlocal def = Config.nodes[seam:GetAttribute('Kind')]\n"
            "\tif not (def and def.guaranteedCore) and math.random() >= Config.coreChance then return end\n"
            "end\n"
        )
        self.assertEqual([], faults(files))

    def test_a_comment_is_not_a_read(self) -> None:
        files = {
            CONFIG: config_text(),
            DROP: (
                "local function popCore()\n"
                "\t-- Config.coreChance and guaranteedCore are named only in a comment\n"
                "\t--[[\n"
                "\tConfig.coreChance\n"
                "\tguaranteedCore\n"
                "\t]]\n"
                "end\n"
            ),
        }
        found = faults(files)
        self.assertEqual(2, len(found), found)
        joined = "\n".join(found)
        self.assertIn("coreChance", joined)
        self.assertIn("guaranteedCore", joined)


if __name__ == "__main__":
    unittest.main()
