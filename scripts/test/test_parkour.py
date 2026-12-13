"""The parkour set, offline: the rules only, with no engine and no place.

The rules live in `src/shared/Parkour.luau`. This file reads every number out of that module's `CFG` table, mirrors
`Parkour.step` in Python step for step, and tests the rules: one per move for allowed and not allowed, the cooldowns,
the every-flag-off case (the one that matters most), and a 600-frame random run that must never leave the machine
stuck or the speed outside its bounds.
"""

from __future__ import annotations

import math
import random
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODULE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Parkour.luau"
TEXT = MODULE.read_text(encoding="utf-8")


def _numbers(block: str) -> dict[str, float | bool]:
    out: dict[str, float | bool] = {}
    for key, raw in re.findall(r"(\w+) = ([^,}]+)", block):
        raw = raw.strip()
        if raw in ("true", "false"):
            out[key] = raw == "true"
        else:
            try:
                out[key] = float(raw)
            except ValueError:
                pass
    return out


def config() -> dict:
    cfg: dict = {}
    for name in ("walk", "sprint"):
        match = re.search(rf"\b{name} = (\d+),", TEXT)
        assert match, name
        cfg[name] = float(match.group(1))
    for name in ("slide", "slideJump", "roll", "vault", "dash", "boost", "wallRun"):
        match = re.search(rf"\b{name} = \{{([^}}]+)\}}", TEXT, re.S)
        assert match, name
        cfg[name] = _numbers(match.group(1))
    cfg["MAX_SPEED"] = float(re.search(r"Parkour\.MAX_SPEED = (\d+)", TEXT).group(1))
    return cfg


CFG = config()
MODES = set(re.findall(r'"(\w+)"', re.search(r"Parkour\.MODES = \{([^}]+)\}", TEXT).group(1)))
COOLDOWNS = re.findall(r'"(\w+)"', re.search(r"local COOLDOWNS = \{([^}]+)\}", TEXT).group(1))


def new() -> dict:
    return {
        "mode": "ground", "t": 0.0, "speed": CFG["walk"], "dir": {"x": 0.0, "z": -1.0}, "height": 0.0,
        "cooldown": {k: 0.0 for k in COOLDOWNS}, "uses": CFG["dash"]["uses"], "energy": 1.0,
        "boosting": False, "wasGrounded": True, "ended": None,
    }


def any_on(cfg: dict | None = None) -> bool:
    c = cfg or CFG
    return any(c[name]["on"] for name in ("slide", "slideJump", "roll", "vault", "dash", "boost", "wallRun"))


def _unit(move):
    x = (move or {}).get("x", 0.0)
    z = (move or {}).get("z", 0.0)
    m = math.sqrt(x * x + z * z)
    return None if m < 0.01 else {"x": x / m, "z": z / m}


def _clamp(v):
    return max(CFG["walk"], min(CFG["MAX_SPEED"], v))


def can_vault(obstacle, cfg: dict | None = None) -> bool:
    V = (cfg or CFG)["vault"]
    if not (V["on"] and obstacle):
        return False
    if obstacle.get("distance") is None or obstacle["distance"] > V["reach"]:
        return False
    if obstacle.get("height") is None or obstacle["height"] > V["rise"]:
        return False
    return (obstacle.get("clear") or 0) >= V["clear"]


def step(state: dict, inp: dict, dt: float, cfg: dict | None = None) -> dict:
    """The same order as Parkour.step."""
    C = cfg or CFG
    inp = inp or {}
    dt = max(dt, 0.0)
    base = C["sprint"] if inp.get("sprint") else C["walk"]
    direction = _unit(inp.get("move")) or state["dir"]
    state["dir"] = direction
    in_speed = max(inp.get("speed", base), C["walk"])

    if not any_on(C):
        return {"mode": "off", "speed": max(C["walk"], min(C["MAX_SPEED"], in_speed)), "dir": direction,
                "lift": 0.0, "height": 0.0, "jump": False, "allowedJump": inp.get("grounded") is True, "ended": None}

    for key in COOLDOWNS:
        state["cooldown"][key] = max(0.0, state["cooldown"][key] - dt)
    state["t"] = max(0.0, state["t"] - dt)
    state["ended"] = None

    grounded = inp.get("grounded") is True
    landed = grounded and not state["wasGrounded"]
    state["wasGrounded"] = grounded
    if landed:
        state["uses"] = C["dash"]["uses"]
    if state["mode"] == "ground" and not grounded:
        state["mode"] = "air"
    elif state["mode"] == "air" and grounded:
        state["mode"] = "ground"

    B = C["boost"]
    if inp.get("boost") and B["on"] and state["energy"] >= B["minStart"]:
        state["boosting"] = True
    elif not inp.get("boost"):
        state["boosting"] = False
    if state["boosting"]:
        state["energy"] = max(0.0, state["energy"] - B["drain"] * dt)
        if state["energy"] <= 0:
            state["boosting"] = False
    else:
        state["energy"] = min(1.0, state["energy"] + B["refill"] * dt)

    state["speed"] = in_speed
    jump_out = False
    lift = 0.0
    mode = state["mode"]

    if mode == "slide":
        S = C["slide"]
        state["speed"] = max(state["speed"] - S["decay"] * dt, S["floor"])
        if not S["on"] or not grounded:
            state["mode"] = "ground"
            state["height"] = 0.0
            state["cooldown"]["slide"] = S["cooldown"]
            state["ended"] = "slide"
        elif inp.get("jump") and C["slideJump"]["on"]:
            jump_out = True
            lift = C["slideJump"]["up"]
            state["mode"] = "air"
            state["t"] = 0.0
            state["height"] = 0.0
            state["ended"] = "slide"
        elif inp.get("dive") and C["roll"]["on"] and state["cooldown"]["roll"] <= 0:
            state["cooldown"]["slide"] = S["cooldown"]
            state["mode"] = "roll"
            state["t"] = C["roll"]["time"]
            state["cooldown"]["roll"] = C["roll"]["cooldown"]
            state["height"] = 0.0
            state["speed"] = max(state["speed"], C["roll"]["speed"])
        elif state["t"] <= 0 or state["speed"] <= S["floor"]:
            state["mode"] = "ground"
            state["height"] = 0.0
            state["cooldown"]["slide"] = S["cooldown"]
            state["ended"] = "slide"
    elif mode == "roll":
        R = C["roll"]
        state["speed"] = max(state["speed"], R["speed"])
        if not R["on"] or state["t"] <= 0:
            state["mode"] = "ground" if grounded else "air"
            state["height"] = 0.0
            state["ended"] = "roll"
    elif mode == "vault":
        V = C["vault"]
        state["speed"] = max(state["speed"], V["speed"])
        if not V["on"] or state["t"] <= 0:
            state["mode"] = "ground" if grounded else "air"
            state["height"] = 0.0
            state["ended"] = "vault"
    elif mode == "dash":
        D = C["dash"]
        state["speed"] = max(state["speed"], D["speed"])
        if not D["on"] or state["t"] <= 0:
            state["mode"] = "ground" if grounded else "air"
            state["ended"] = "dash"
    elif mode == "wallrun":
        W = C["wallRun"]
        wall = inp.get("wall")
        if not W["on"] or state["t"] <= 0 or grounded or wall is None:
            state["mode"] = "ground" if grounded else "air"
            state["cooldown"]["wallrun"] = W["cooldown"]
            state["ended"] = "wallrun"
        elif inp.get("jump"):
            jump_out = True
            lift = C["slideJump"]["up"] * 0.8
            state["mode"] = "air"
            state["cooldown"]["wallrun"] = W["cooldown"]
            state["ended"] = "wallrun"
        else:
            state["speed"] = max(state["speed"], W["minSpeed"])

    if state["ended"] is None:
        if state["mode"] == "ground" and can_vault(inp.get("obstacle"), C) and state["cooldown"]["vault"] <= 0:
            state["mode"] = "vault"
            state["t"] = C["vault"]["time"]
            state["cooldown"]["vault"] = C["vault"]["cooldown"]
            state["height"] = C["vault"]["rise"]
        elif (C["dash"]["on"] and state["mode"] in ("ground", "air") and inp.get("dash")
              and state["uses"] > 0 and state["cooldown"]["dash"] <= 0):
            state["mode"] = "dash"
            state["t"] = C["dash"]["time"]
            state["uses"] -= 1
            state["cooldown"]["dash"] = C["dash"]["cooldown"]
            state["speed"] = max(state["speed"], C["dash"]["speed"])
        elif (C["slide"]["on"] and state["mode"] == "ground" and grounded and inp.get("sprint")
              and state["speed"] >= C["slide"]["minSpeed"] and state["cooldown"]["slide"] <= 0):
            state["mode"] = "slide"
            state["t"] = C["slide"]["time"]
            state["speed"] = max(state["speed"], C["slide"]["speed"])
            state["height"] = C["slide"]["height"]
        elif (C["roll"]["on"] and state["mode"] == "ground" and grounded and inp.get("dive")
              and state["cooldown"]["roll"] <= 0 and state["speed"] >= C["roll"]["minSpeed"]):
            state["mode"] = "roll"
            state["t"] = C["roll"]["time"]
            state["cooldown"]["roll"] = C["roll"]["cooldown"]
            state["height"] = 0.0
        elif (C["roll"]["on"] and state["mode"] == "ground" and grounded and landed
              and (inp.get("fallSpeed") or 0) >= C["roll"]["minFall"] and state["cooldown"]["roll"] <= 0):
            state["mode"] = "roll"
            state["t"] = C["roll"]["time"]
            state["cooldown"]["roll"] = C["roll"]["cooldown"]
        elif (C["wallRun"]["on"] and state["mode"] == "air" and not grounded and inp.get("wall")
              and state["speed"] >= C["wallRun"]["minSpeed"] and state["cooldown"]["wallrun"] <= 0):
            state["mode"] = "wallrun"
            state["t"] = C["wallRun"]["time"]
            state["height"] = 0.0

    if state["boosting"]:
        state["speed"] = max(state["speed"], C["boost"]["top"])
    state["speed"] = _clamp(state["speed"])

    return {
        "mode": state["mode"], "speed": state["speed"], "dir": state["dir"], "lift": lift,
        "height": state["height"], "jump": jump_out,
        "allowedJump": grounded or (state["mode"] == "slide" and C["slideJump"]["on"]),
        "ended": state["ended"],
    }


def with_flags(**flags) -> dict:
    """The same config with named moves off, so a test can prove a switch works on its own."""
    cfg = {k: dict(v) if isinstance(v, dict) else v for k, v in CFG.items()}
    for name, on in flags.items():
        cfg[name]["on"] = on
    return cfg


def run_frames(state, inputs, dt, cfg):
    plans = []
    for inp in inputs:
        plans.append(step(state, inp, dt, cfg))
    return plans


class RulesTest(unittest.TestCase):
    def test_the_numbers_are_read_out_of_the_module(self) -> None:
        self.assertEqual(18, CFG["walk"])
        self.assertEqual(26, CFG["sprint"])
        self.assertEqual(60, CFG["MAX_SPEED"])
        self.assertEqual(7, len([n for n in ("slide", "slideJump", "roll", "vault", "dash", "boost", "wallRun")
                                 if CFG[n]["on"] is True]), "every move starts switched on in the file")

    # 1. slide
    def test_slide_is_allowed_while_sprinting_and_grounded(self) -> None:
        st = new()
        plan = step(st, {"sprint": True, "grounded": True, "speed": 26}, 1 / 60)
        self.assertEqual("slide", plan["mode"])
        self.assertEqual(30.0, plan["speed"])
        self.assertEqual(2.0, plan["height"], "the slide drops the character's height")

    def test_slide_is_not_allowed_at_a_walk(self) -> None:
        st = new()
        plan = step(st, {"sprint": False, "grounded": True, "speed": 18}, 1 / 60)
        self.assertEqual("ground", plan["mode"])

    def test_slide_ends_on_its_time_and_never_below_the_floor(self) -> None:
        st = new()
        step(st, {"sprint": True, "grounded": True, "speed": 26}, 1 / 60)
        for _ in range(60):
            plan = step(st, {"sprint": True, "grounded": True, "speed": 26}, 1 / 60)
        self.assertEqual("ground", plan["mode"])
        self.assertGreaterEqual(plan["speed"], CFG["slide"]["floor"])

    # 2. slide jump
    def test_slide_jump_carries_the_speed_and_adds_the_lift_once(self) -> None:
        st = new()
        step(st, {"sprint": True, "grounded": True, "speed": 26}, 1 / 60)
        plan = step(st, {"sprint": True, "grounded": True, "speed": 30, "jump": True}, 1 / 60)
        self.assertEqual("air", plan["mode"])
        self.assertEqual(34.0, plan["lift"])
        self.assertGreaterEqual(plan["speed"], 26, "the horizontal speed carries into the air")
        later = step(st, {"grounded": False, "speed": plan["speed"], "jump": True}, 1 / 60)
        self.assertFalse(later["allowedJump"], "no double jump in the air")
        self.assertEqual(0.0, later["lift"], "the second press adds no lift")

    def test_slide_jump_is_not_allowed_out_of_anything_else(self) -> None:
        st = new()
        plan = step(st, {"grounded": True, "speed": 26, "jump": True}, 1 / 60)
        self.assertEqual("ground", plan["mode"])
        self.assertEqual(0.0, plan["lift"])

    # 3. roll
    def test_roll_is_allowed_on_a_hard_landing(self) -> None:
        st = new()
        st["wasGrounded"] = False
        plan = step(st, {"grounded": True, "speed": 26, "fallSpeed": 45}, 1 / 60)
        self.assertEqual("roll", plan["mode"])

    def test_roll_is_not_allowed_on_a_soft_landing_or_before_the_cooldown(self) -> None:
        st = new()
        st["wasGrounded"] = False
        plan = step(st, {"grounded": True, "speed": 26, "fallSpeed": 20}, 1 / 60)
        self.assertEqual("ground", plan["mode"])
        st2 = new()
        st2["wasGrounded"] = False
        step(st2, {"grounded": True, "speed": 26, "fallSpeed": 45}, 1 / 60)
        for _ in range(40):  # 0.66 s: inside the 0.9 s cooldown
            step(st2, {"grounded": True, "speed": 26}, 1 / 60)
        st2["wasGrounded"] = False
        plan = step(st2, {"grounded": True, "speed": 26, "fallSpeed": 45}, 1 / 60)
        self.assertNotEqual("roll", plan["mode"], "the cooldown must stop a second roll")

    def test_roll_from_a_slide_on_a_direction_press(self) -> None:
        st = new()
        step(st, {"sprint": True, "grounded": True, "speed": 26}, 1 / 60)
        plan = step(st, {"sprint": True, "grounded": True, "speed": 30, "dive": True}, 1 / 60)
        self.assertEqual("roll", plan["mode"])
        self.assertGreaterEqual(plan["speed"], CFG["roll"]["speed"], "the slide's momentum carries")

    # 4. vault
    def test_vault_is_allowed_over_a_low_obstacle_with_clear_space(self) -> None:
        st = new()
        plan = step(st, {"grounded": True, "speed": 24, "obstacle": {"height": 3.0, "distance": 2.0, "clear": 5.0}},
                    1 / 60)
        self.assertEqual("vault", plan["mode"])
        self.assertEqual(4.0, plan["height"])

    def test_vault_refuses_a_tall_obstacle_a_far_one_or_a_ceiling(self) -> None:
        st = new()
        plan = step(st, {"grounded": True, "speed": 24, "obstacle": {"height": 3.0, "distance": 2.0, "clear": 2.0}},
                    1 / 60)
        self.assertEqual("ground", plan["mode"], "no space above: nothing happens")
        plan = step(st, {"grounded": True, "speed": 24, "obstacle": {"height": 3.0, "distance": 9.0, "clear": 9.0}},
                    1 / 60)
        self.assertEqual("ground", plan["mode"], "out of reach: nothing happens")
        plan = step(st, {"grounded": True, "speed": 24, "obstacle": {"height": 9.0, "distance": 2.0, "clear": 9.0}},
                    1 / 60)
        self.assertEqual("ground", plan["mode"], "too tall: nothing happens")

    # 5. dash
    def test_dash_has_two_uses_then_a_cooldown_and_refills_on_landing(self) -> None:
        st = new()
        ground = {"grounded": True, "speed": 18}
        self.assertEqual("dash", step(st, {**ground, "dash": True}, 1 / 60)["mode"])
        self.assertEqual(60.0, st["speed"])
        self.assertEqual(1, st["uses"])
        # inside the 1.2 s cooldown the press does nothing, even with a use left: the dash in progress runs on
        # and no second use is spent
        step(st, {**ground, "dash": True}, 1 / 60)
        self.assertEqual(1, st["uses"], "the cooldown must not spend the second use")
        for _ in range(int(CFG["dash"]["cooldown"] * 60) + 2):
            step(st, ground, 1 / 60)
        self.assertEqual("dash", step(st, {**ground, "dash": True}, 1 / 60)["mode"], "the second use")
        self.assertEqual(0, st["uses"], "two uses, no more")
        for _ in range(int(CFG["dash"]["cooldown"] * 60) + 2):
            step(st, ground, 1 / 60)
        self.assertNotEqual("dash", step(st, {**ground, "dash": True}, 1 / 60)["mode"],
                            "out of uses the cooldown is not the only lock")
        st["wasGrounded"] = False
        step(st, ground, 1 / 60)  # a landing refills
        self.assertEqual(CFG["dash"]["uses"], st["uses"])

    # 6. boost
    def test_boost_raises_the_top_speed_and_ends_when_drained(self) -> None:
        st = new()
        plan = step(st, {"grounded": True, "sprint": True, "speed": 26, "boost": True}, 1 / 60)
        self.assertEqual(36.0, plan["speed"])
        for _ in range(int(1 / CFG["boost"]["drain"] / (1 / 60)) + 2):
            plan = step(st, {"grounded": True, "sprint": True, "speed": 26, "boost": True}, 1 / 60)
        self.assertFalse(st["boosting"], "the drain empties and boost ends")
        self.assertLessEqual(plan["speed"], CFG["boost"]["top"])
        st["energy"] = 0.0
        plan = step(st, {"grounded": True, "sprint": True, "speed": 26, "boost": True}, 1 / 60)
        self.assertFalse(st["boosting"], "it cannot restart until it refills past the start line")
        self.assertLess(plan["speed"], CFG["boost"]["top"])
        st["energy"] = 1.0
        plan = step(st, {"grounded": True, "sprint": True, "speed": 26, "boost": True}, 1 / 60)
        self.assertEqual(CFG["boost"]["top"], plan["speed"], "a full tank boosts again")

    # 7. wall run
    def test_wall_run_is_allowed_in_the_air_beside_a_wall_fast_enough(self) -> None:
        st = new()
        st["wasGrounded"] = False
        plan = step(st, {"grounded": False, "speed": 26, "wall": {"distance": 2.0, "normal": {"x": -1, "z": 0}}},
                    1 / 60)
        self.assertEqual("wallrun", plan["mode"])

    def test_wall_run_is_not_allowed_too_slow_or_on_the_ground(self) -> None:
        st = new()
        plan = step(st, {"grounded": False, "speed": 18, "wall": {"distance": 2.0}}, 1 / 60)
        self.assertEqual("air", plan["mode"], "under the minimum speed the wall does not hold")
        st2 = new()
        plan = step(st2, {"grounded": True, "speed": 26, "wall": {"distance": 2.0}}, 1 / 60)
        self.assertNotEqual("wallrun", plan["mode"])

    def test_wall_run_ends_on_its_time_and_on_jump(self) -> None:
        st = new()
        st["wasGrounded"] = False
        step(st, {"grounded": False, "speed": 26, "wall": {"distance": 2.0}}, 1 / 60)
        for _ in range(75):
            step(st, {"grounded": False, "speed": 26, "wall": {"distance": 2.0}}, 1 / 60)
        self.assertNotEqual("wallrun", st["mode"], "the run ends on its time")
        st2 = new()
        st2["wasGrounded"] = False
        step(st2, {"grounded": False, "speed": 26, "wall": {"distance": 2.0}}, 1 / 60)
        plan = step(st2, {"grounded": False, "speed": 26, "wall": {"distance": 2.0}, "jump": True}, 1 / 60)
        self.assertEqual("air", plan["mode"])
        self.assertTrue(plan["jump"])

    # the one that matters most
    def test_every_flag_off_does_nothing_at_all(self) -> None:
        cfg = with_flags(slide=False, slideJump=False, roll=False, vault=False, dash=False, boost=False, wallRun=False)
        self.assertFalse(any_on(cfg))
        st = new()
        before = {k: (dict(v) if isinstance(v, dict) else v) for k, v in st.items()}
        plan = step(st, {"sprint": True, "grounded": True, "speed": 26, "jump": True, "dive": True, "dash": True,
                         "boost": True, "obstacle": {"height": 2.0, "distance": 1.0, "clear": 9.0},
                         "wall": {"distance": 1.0}}, 1 / 60, cfg)
        self.assertEqual("off", plan["mode"])
        self.assertEqual(26.0, plan["speed"])
        self.assertEqual(0.0, plan["height"])
        self.assertEqual(before, st, "with every flag off the state must not move at all")

    def test_one_flag_off_does_not_disturb_the_others(self) -> None:
        cfg = with_flags(roll=False)
        st = new()
        plan = step(st, {"grounded": True, "speed": 26, "dive": True}, 1 / 60, cfg)
        self.assertNotEqual("roll", plan["mode"])
        plan = step(st, {"sprint": True, "grounded": True, "speed": 26}, 1 / 60, cfg)
        self.assertEqual("slide", plan["mode"])

    def test_a_move_writes_nothing_below_the_base_and_never_above_the_dash(self) -> None:
        st = new()
        plan = step(st, {"grounded": True, "speed": 2, "dash": True}, 1 / 60)
        self.assertGreaterEqual(plan["speed"], CFG["walk"])
        self.assertLessEqual(plan["speed"], CFG["MAX_SPEED"])

    def test_six_hundred_frames_of_random_input_never_stick_or_leave_the_bounds(self) -> None:
        rng = random.Random(163)
        st = new()
        seen = set()
        for frame in range(600):
            inp = {
                "sprint": rng.random() < 0.6,
                "grounded": rng.random() < 0.55,
                "jump": rng.random() < 0.2,
                "dive": rng.random() < 0.15,
                "dash": rng.random() < 0.1,
                "boost": rng.random() < 0.35,
                "speed": rng.choice([18, 22, 26, 30, 44]),
                "fallSpeed": rng.choice([0, 10, 30, 50]),
                "move": {"x": rng.uniform(-1, 1), "z": rng.uniform(-1, 1)},
                "obstacle": rng.choice([None, {"height": 2.0, "distance": 2.0, "clear": 6.0},
                                        {"height": 8.0, "distance": 2.0, "clear": 1.0}]),
                "wall": rng.choice([None, {"distance": 2.0}]),
            }
            plan = step(st, inp, 1 / 60)
            seen.add(plan["mode"])
            self.assertIn(plan["mode"], MODES, f"frame {frame}: mode {plan['mode']} is not one of {sorted(MODES)}")
            self.assertGreaterEqual(plan["speed"], CFG["walk"], f"frame {frame}")
            self.assertLessEqual(plan["speed"], CFG["MAX_SPEED"], f"frame {frame}")
            self.assertIn(plan["height"], (0.0, CFG["slide"]["height"], CFG["vault"]["rise"]), f"frame {frame}")
            if st["mode"] in ("slide", "roll", "vault", "dash", "wallrun"):
                limit = {"slide": CFG["slide"]["time"], "roll": CFG["roll"]["time"], "vault": CFG["vault"]["time"],
                         "dash": CFG["dash"]["time"], "wallrun": CFG["wallRun"]["time"]}[st["mode"]]
                self.assertLessEqual(st["t"], limit + 1e-9, f"frame {frame}: {st['mode']} ran past its time")
        self.assertGreater(len(seen), 3, f"the random run should reach most modes, reached {sorted(seen)}")
        self.assertIn("ground", MODES)


if __name__ == "__main__":
    unittest.main()
