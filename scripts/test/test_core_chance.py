"""Guard: the core drop path must read Config.coreChance and honour guaranteedCore.

The economy finding on 2026-12-15 found that PhysicalMining.popCore dropped a core on every
break while Config.coreChance = 1 / 3 sat unread, and Config.nodes.tutorial.guaranteedCore was
never read either. These checks read src as text with comments stripped, so a comment cannot
look like a live read. Pass 332 also runs the seeded roll itself with luau and shows the first
roll and the odds over 3000 breaks.
"""

from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CONFIG = "shared/Config.luau"
DROP = "server/PhysicalMining.luau"
MINING = "shared/Mining.luau"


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


def chance_expression(config_text: str) -> str:
    """The plain number expression on the Config.coreChance line, e.g. `1 / 3`."""
    match = re.search(r"Config\.coreChance\s*=\s*([^\n]+)", strip_comments(config_text))
    if not match:
        raise AssertionError("Config.coreChance is not in Config.luau")
    expr = match.group(1).strip()
    if not re.fullmatch(r"[0-9\s/+*.-]+", expr):
        raise AssertionError("Config.coreChance is not a plain number expression: " + expr)
    return expr


def local_function(text: str, name: str) -> str:
    """One top-level `local function <name>(...) ... end` block, types and all."""
    marker = "local function %s(" % name
    start = text.index(marker)
    end = text.index("\nend", start) + len("\nend")
    return text[start:end]


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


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
        found = faults(self.files)
        self.assertFalse(found, "\n".join(found))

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

    def test_real_popcore_rolls_one_in_three_with_a_seeded_rng(self) -> None:
        files = sources(SRC)
        chance = eval(chance_expression(files[CONFIG]), {"__builtins__": {}}, {})
        self.assertAlmostEqual(1 / 3, chance, places=12, msg="Config.coreChance must stay 1 / 3")

        drop = strip_comments(files[DROP])
        self.assertIn("CORE_ROLL_SEED = 20261215", drop)
        self.assertIn("local CORE_SEED_MAX = 2147483647", drop)
        self.assertIn("local seedNow = if os.time then os.time() else 0", drop)
        self.assertIn("local coreRollSeed = ((seedNow + CORE_ROLL_SEED) % (CORE_SEED_MAX - 1)) + 1", drop)
        self.assertIn("local function seededRoll(seed: number): (number, number)", drop)
        self.assertIn("local nextSeed = (x * 16807) % CORE_SEED_MAX", drop)
        self.assertIn("return (nextSeed - 1) / CORE_SEED_MAX, nextSeed", drop)
        self.assertIn("roll, coreRollSeed = seededRoll(coreRollSeed)", drop)

        pop = drop.split("local function popCore(", 1)[1].split("\nend", 1)[0]
        self.assertIn('local kind = seam:GetAttribute("Kind")', pop)
        # Pickaxe pass 36 round 12 (a3bbe152) guards a non-table Config.nodes before popCore reads it.
        self.assertIn("local def = kind and Config.nodes and Config.nodes[kind] or nil", pop)
        self.assertIn("local roll = nextCoreRoll()", pop)
        self.assertIn("if not (def and def.guaranteedCore) and roll >= Config.coreChance then", pop)
        self.assertNotIn("math.random", pop, "popCore must not use the shared unseeded math.random stream")
        # The no-core return sits before the core part, the CorePop event and the print.
        gate = pop.index("roll >= Config.coreChance")
        self.assertLess(gate, pop.index("spawnCore("), "a missed roll must return before spawnCore")
        self.assertLess(gate, pop.index("CorePop"), "a missed roll must return before the CorePop event")
        self.assertLess(gate, pop.index("core pops out for"), "a missed roll must return before the print")

    def test_seeded_roll_shows_the_first_roll_and_one_in_three_odds(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        files = sources(SRC)
        drop = strip_comments(files[DROP])
        chance = chance_expression(files[CONFIG])
        seed_match = re.search(r"CORE_ROLL_SEED\s*=\s*(\d+)", drop)
        self.assertIsNotNone(seed_match, "PhysicalMining needs CORE_ROLL_SEED")
        seed = int(seed_match.group(1))
        max_match = re.search(r"local CORE_SEED_MAX\s*=\s*(\d+)", drop)
        self.assertIsNotNone(max_match, "PhysicalMining needs CORE_SEED_MAX")
        seed_max = int(max_match.group(1))
        spec = f"""-- test_core_chance: the seeded roll and the 1-in-3 odds, run with the real popCore roll.
local Config = {{ coreChance = {chance} }}
local CORE_SEED_MAX = {seed_max}
{local_function(drop, "seededRoll")}

local function givesCore(roll)
	return roll < Config.coreChance
end

local seed = {seed}
local total, drops = 3000, 0
local firstRoll = nil
for _ = 1, total do
\tlocal roll
\troll, seed = seededRoll(seed)
\tif firstRoll == nil then firstRoll = roll end
\tif givesCore(roll) then drops += 1 end
end
local rollA, nextA = seededRoll({seed})
local rollB, nextB = seededRoll({seed})
assert(rollA == rollB and nextA == nextB, "the same seed must give the same roll")
assert(firstRoll >= 0 and firstRoll < 1, "first roll must be in [0, 1), got " .. tostring(firstRoll))
assert(givesCore(0), "roll 0 must drop a core")
assert(givesCore(0.3), "roll 0.3 must drop a core")
assert(not givesCore(0.34), "roll 0.34 must not drop a core")
assert(not givesCore(1), "roll 1 must not drop a core")
local rate = drops / total
assert(math.abs(rate - Config.coreChance) < 0.02,
\tstring.format("odds %.4f too far from %.4f", rate, Config.coreChance))
print(string.format("CORE ROLL seed=%d first=%.6f drops=%d/%d rate=%.4f expected=%.4f one_in=%.2f",
\t{seed}, firstRoll, drops, total, rate, Config.coreChance, 1 / Config.coreChance))
"""
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "core_roll.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        out = (run.stdout + run.stderr).strip()
        self.assertEqual(0, run.returncode, out)
        match = re.search(
            r"CORE ROLL seed=(\d+) first=([\d.]+) drops=(\d+)/(\d+) rate=([\d.]+) expected=([\d.]+) one_in=([\d.]+)",
            out,
        )
        self.assertIsNotNone(match, out)
        self.assertEqual(seed, int(match.group(1)))
        first_roll = float(match.group(2))
        drops = int(match.group(3))
        total = int(match.group(4))
        rate = float(match.group(5))
        expected = float(match.group(6))
        self.assertTrue(0 <= first_roll < 1, f"first seeded roll {first_roll}")
        self.assertEqual(3000, total)
        self.assertAlmostEqual(1 / 3, expected, places=4)
        self.assertAlmostEqual(1 / 3, rate, delta=0.02,
                               msg=f"{drops} drops in {total} seeded breaks, rate {rate:.4f}")
        self.assertAlmostEqual(3.0, float(match.group(7)), places=2, msg="1 in 3 means one_in = 3")


if __name__ == "__main__":
    unittest.main()
