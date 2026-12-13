"""The pickaxe build page's swing numbers against the code.

There is no `plans/PICKAXE-BUILD.md` yet. The closest page that carries the locked swing numbers is
`docs/PLAN-CLIP-REPLICATION.md` (P3): **20 frames at 30 fps = 0.667 s**, contact at **frame 7 =
0.2333 s**. Those five numbers are compared to `Shared/PickaxeClip`, and a disagreement names the number,
both values and where the page says it.

What this cannot check, and says so: the plan has no per-joint key table, so the four joint keys are not
compared here. `scripts/test/test_clip_spec.py` already compares the key table in
`plans/CLIP-SPEC-v2.md` section 4 to the same code. No Studio is needed for either.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
PLAN = ROOT / "docs" / "PLAN-CLIP-REPLICATION.md"
CLIP = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau"


def code_numbers(text: str) -> dict[str, float]:
    def number(name: str) -> float:
        found = re.search(rf"PickaxeClip\.{name} = ([^;\n]+)", text)
        if not found:
            raise AssertionError("PickaxeClip.%s is not in the module" % name)
        expression = found.group(1).split("--")[0].strip()  # a Lua comment is not part of the number
        return eval(expression, {"__builtins__": {}})  # 20 / 30 and 7 / 30

    return {"frames": number("LENGTH_FRAMES"), "fps": number("FPS"),
            "seconds": number("LENGTH"), "contact_frame": number("CONTACT_FRAME"),
            "contact_seconds": number("CONTACT_TIME")}


def plan_numbers(text: str) -> dict[str, float]:
    """The five numbers on the P3 row of the plan page."""
    row = next((line for line in text.splitlines() if "**P3**" in line), None)
    if row is None:
        raise AssertionError("the plan has no P3 (pickaxe swing) row")
    wanted = {"frames": r"(\d+) frames", "fps": r"(\d+) fps",
              "seconds": r"\d+ fps = ([\d.]+) s",
              "contact_frame": r"frame (\d+) =", "contact_seconds": r"frame \d+ = ([\d.]+) s"}
    found = {}
    for key, pattern in wanted.items():
        match = re.search(pattern, row)
        if not match:
            raise AssertionError("the P3 row has no %s number" % key)
        found[key] = float(match.group(1))
    return found


def faults(text: str, code: dict[str, float]) -> list[str]:
    found: list[str] = []
    for key, value in plan_numbers(text).items():
        got = code[key]
        if abs(value - got) > 0.001:
            found.append("PickaxeClip.%s is %g, the P3 row says %g" % (key, got, value))
    return found


class PickaxeBuild(unittest.TestCase):
    def setUp(self) -> None:
        self.plan = PLAN.read_text(encoding="utf-8")
        self.clip = CLIP.read_text(encoding="utf-8")

    def test_the_plan_swing_numbers_match_the_code(self) -> None:
        found = faults(self.plan, code_numbers(self.clip))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_a_wrong_contact_frame_is_named_with_both_values(self) -> None:
        code = code_numbers(self.clip)
        code["contact_frame"] = 9
        found = faults(self.plan, code)
        self.assertEqual(1, len(found), found)
        self.assertIn("contact_frame", found[0])
        self.assertIn("9", found[0])
        self.assertIn("7", found[0])
        self.assertIn("P3", found[0])


if __name__ == "__main__":
    unittest.main()
