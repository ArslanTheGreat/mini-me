"""Shared pin helper for pickaxe audit pass 53 (TEST ONLY).

Each round test checks one fresh guard in the BETA source and checks the map copy is
byte-identical. The helper is imported by the 20 round test files.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


ROUNDS = {
    1: {
        "file": "shared/PickaxeClip.luau",
        "map": "Shared/PickaxeClip.luau",
        "start": "function PickaxeClip.describe(): string",
        "end": "local function normalizeStage",
        "snippets": [
            'if type(PickaxeClip.NAME) ~= "string" then',
            "local descDefaults = { FPS = 30, LENGTH_FRAMES = 20, WINDUP_FRAMES = 4, STRIKE_FRAMES = 3, CONTACT_FRAME = 7, FOLLOW_FRAMES = 5, RECOVER_FRAMES = 8 }",
            "if type(v) ~= \"number\" or v ~= v or math.abs(v) == math.huge or v <= 0 then",
            "PickaxeClip[key] = fallback",
            "PickaxeClip.LENGTH = 20 / 30",
            "PickaxeClip.CONTACT_TIME = 7 / 30",
        ],
        "order": [
            ("local descDefaults =", "return string.format"),
            ("PickaxeClip.LENGTH = 20 / 30", "return string.format"),
            ("PickaxeClip.CONTACT_TIME = 7 / 30", "return string.format"),
        ],
    },
    2: {
        "file": "shared/PickaxeClip.luau",
        "map": "Shared/PickaxeClip.luau",
        "start": "function PickaxeClip.describePattern(): string",
        "end": "local PATTERN_EPS",
        "snippets": [
            "local rowNumbers = {",
            "if type(row[field]) ~= \"number\" or row[field] ~= row[field] or math.abs(row[field]) == math.huge or row[field] < 0 then",
            "row[field] = spec[1]",
            'if type(row.name) ~= "string" then',
            'row.name = "swing"',
        ],
        "order": [
            ("local rowNumbers =", "parts[#parts + 1] = string.format"),
            ('if type(row.name) ~= "string" then', "parts[#parts + 1] = string.format"),
        ],
    },
    3: {
        "file": "shared/PickaxeClip.luau",
        "map": "Shared/PickaxeClip.luau",
        "start": "function PickaxeClip.describePattern(): string",
        "end": "local PATTERN_EPS",
        "snippets": [
            "local summaryDefaults = { PATTERN_COUNT = 3, PATTERN_TOTAL_FRAMES = 20, PATTERN_TOTAL_SECONDS = 20 / 30, PATTERN_RESET_SECONDS = 1.0 }",
            "if type(value) ~= \"number\" or value ~= value or math.abs(value) == math.huge or value <= 0 then",
            "PickaxeClip[key] = fallback",
        ],
        "order": [
            ("local summaryDefaults =", "return string.format"),
            ("PickaxeClip[key] = fallback", "return string.format"),
        ],
    },
    4: {
        "file": "shared/PickaxeClip.luau",
        "map": "Shared/PickaxeClip.luau",
        "start": "local function sampleR6Keys(keys, time: number)",
        "end": "function PickaxeClip.sampleR6(time: number)",
        "snippets": [
            'if type(keys) ~= "table" or #keys < 1 then',
            'if type(key) ~= "table" or type(key.frame) ~= "number" or key.frame ~= key.frame or math.abs(key.frame) == math.huge then',
            'return { ["frame"] = 0, pitch = 0, roll = 0, rootPitch = 0, twist = 0, shoulder = 0, elbow = 0, wrist = 0, waist = 0 }',
        ],
        "order": [
            ('if type(keys) ~= "table" or #keys < 1 then', "if frame <= keys[1].frame"),
            ('if type(key) ~= "table" or type(key.frame) ~= "number"', "if frame <= keys[1].frame"),
        ],
    },
    5: {
        "file": "shared/PickaxeClip.luau",
        "map": "Shared/PickaxeClip.luau",
        "start": "local function sampleR6Keys(keys, time: number)",
        "end": "function PickaxeClip.sampleR6(time: number)",
        "snippets": [
            "PickaxeClip.LENGTH = 20 / 30",
            "PickaxeClip.FPS = 30",
            "PickaxeClip.PITCH_CAP_DEG = 95",
            "PickaxeClip.ROOT_CAP_DEG = 8",
        ],
        "order": [
            ("PickaxeClip.LENGTH = 20 / 30", "t = math.clamp(t, 0, PickaxeClip.LENGTH)"),
            ("PickaxeClip.FPS = 30", "local frame = t * PickaxeClip.FPS"),
            ("PickaxeClip.PITCH_CAP_DEG = 95", "pitch = math.clamp(angle(k.RightShoulder), -PickaxeClip.PITCH_CAP_DEG, PickaxeClip.PITCH_CAP_DEG)"),
            ("PickaxeClip.ROOT_CAP_DEG = 8", "rootPitch = math.clamp(angle(k.Waist), -PickaxeClip.ROOT_CAP_DEG, PickaxeClip.ROOT_CAP_DEG)"),
        ],
    },
    6: {
        "file": "shared/PickaxeJuice.luau",
        "map": "Shared/PickaxeJuice.luau",
        "start": "function PickaxeJuice.profile(pick): any",
        "end": "function PickaxeJuice.windowFrames()",
        "snippets": [
            'if type(key) ~= "string" then',
            "local chosen = PickaxeJuice.PROFILES[key]",
            'if type(chosen) ~= "table" then',
        ],
        "order": [
            ('if type(key) ~= "string" then', "local chosen = PickaxeJuice.PROFILES[key]"),
            ('if type(chosen) ~= "table" then', "return PickaxeJuice.PROFILES[PickaxeJuice.ORDER[n]]"),
        ],
    },
    7: {
        "file": "shared/PickaxeLadder.luau",
        "map": "Shared/PickaxeLadder.luau",
        "start": "function PickaxeLadder.prices()",
        "end": "return PickaxeLadder",
        "snippets": [
            "if type(row.price) ~= \"number\" or row.price ~= row.price or math.abs(row.price) == math.huge or row.price < 0 then",
            "row.price = 0",
            "if type(row.glimmer) ~= \"number\" or row.glimmer ~= row.glimmer or math.abs(row.glimmer) == math.huge or row.glimmer < 0 then",
            "row.glimmer = 0",
        ],
        "order": [
            ("row.price = 0", "out[i] = { shards = row.price, glimmer = row.glimmer }"),
            ("row.glimmer = 0", "out[i] = { shards = row.price, glimmer = row.glimmer }"),
        ],
    },
    8: {
        "file": "shared/PickaxeTiers.luau",
        "map": "Shared/PickaxeTiers.luau",
        "start": "for i, row in ipairs(Ladder.rows) do",
        "end": "PickaxeTiers.TARGET_STUDS",
        "snippets": [
            'if type(borrow) ~= "string" then',
            'borrow = ""',
        ],
        "order": [
            ("local borrow = row.borrow", 'if type(borrow) ~= "string" then'),
            ('if type(borrow) ~= "string" then', "local ownedMesh = Ladder.OWNED_MESHES[borrow]"),
        ],
    },
    9: {
        "file": "shared/Tools.luau",
        "map": "Shared/Tools.luau",
        "start": "function Tools.cooldown(id, tier)",
        "end": "function Tools.reach(id)",
        "snippets": [
            "if type(shape) == \"table\" and (type(shape.cooldown) ~= \"number\" or shape.cooldown ~= shape.cooldown or math.abs(shape.cooldown) == math.huge or shape.cooldown <= 0) then",
            "shape.cooldown = 1",
        ],
        "order": [
            ("shape.cooldown = 1", "return shape and shape.cooldown or 1"),
        ],
    },
    10: {
        "file": "shared/Tools.luau",
        "map": "Shared/Tools.luau",
        "start": "function Tools.reach(id)",
        "end": "local function part(parent",
        "snippets": [
            "if type(shape) == \"table\" and (type(shape.reach) ~= \"number\" or shape.reach ~= shape.reach or math.abs(shape.reach) == math.huge or shape.reach <= 0) then",
            "shape.reach = 6",
        ],
        "order": [
            ("shape.reach = 6", "return shape and shape.reach or 6"),
        ],
    },
    11: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "function PickaxeSwing.release(character)",
        "end": "function PickaxeSwing.attach(tool, character)",
        "snippets": [
            "local previousToken = camShakeToken[character]",
            "if type(previousToken) ~= \"number\" or previousToken ~= previousToken or math.abs(previousToken) == math.huge then",
            "camShakeToken[character] = 0",
        ],
        "order": [
            ("local previousToken = camShakeToken[character]", "camShakeToken[character] = (camShakeToken[character] or 0) + 1"),
            ("camShakeToken[character] = 0", "camShakeToken[character] = (camShakeToken[character] or 0) + 1"),
        ],
    },
    12: {
        "file": "shared/Tools.luau",
        "map": "Shared/Tools.luau",
        "start": "local function lookColor(rgb, fallback)",
        "end": "local function applyPickaxeLook",
        "snippets": [
            "if rgb[1] ~= rgb[1] or rgb[2] ~= rgb[2] or rgb[3] ~= rgb[3]",
            "or math.abs(rgb[1]) == math.huge or math.abs(rgb[2]) == math.huge or math.abs(rgb[3]) == math.huge then",
        ],
        "order": [
            ("if rgb[1] ~= rgb[1]", "return Color3.fromRGB(math.clamp(rgb[1], 0, 255)"),
        ],
    },
    13: {
        "file": "shared/Tools.luau",
        "map": "Shared/Tools.luau",
        "start": "local function applyPickaxeLook(tool, tier)",
        "end": "function Tools.build(id, tier)",
        "snippets": [
            'if typeof(size) ~= "Vector3" then',
        ],
        "order": [
            ("local size = handle.Size", 'if typeof(size) ~= "Vector3" then'),
            ('if typeof(size) ~= "Vector3" then', "local longest = math.max(size.X, size.Y, size.Z)"),
        ],
    },
    14: {
        "file": "shared/Tools.luau",
        "map": "Shared/Tools.luau",
        "start": "function Tools.build(id, tier)",
        "end": "function Tools.describe(id, tier)",
        "snippets": [
            'if type(spec) ~= "table" or type(spec.name) ~= "string" or typeof(spec.size) ~= "Vector3" or typeof(spec.at) ~= "Vector3" then',
            "continue",
        ],
        "order": [
            ('if type(spec) ~= "table" or type(spec.name) ~= "string"', "local p = part(tool, spec.name, spec.size"),
        ],
    },
    15: {
        "file": "shared/Tools.luau",
        "map": "Shared/Tools.luau",
        "start": "function Tools.build(id, tier)",
        "end": "function Tools.describe(id, tier)",
        "snippets": [
            'if typeof(shape.grip) ~= "CFrame" then',
            "shape.grip = CFrame.new(0, 0, 0)",
        ],
        "order": [
            ('if typeof(shape.grip) ~= "CFrame" then', "tool.Grip = shape.grip"),
        ],
    },
    16: {
        "file": "shared/Tools.luau",
        "map": "Shared/Tools.luau",
        "start": "function Tools.describe(id, tier)",
        "end": "return Tools",
        "snippets": [
            'if type(shape.tiers[tierName]) ~= "table" then',
            "shape.tiers[tierName] = {}",
            'if type(spec) ~= "table" or type(spec.name) ~= "string" then',
        ],
        "order": [
            ('local tierName = shape.tiers[tierKey] and tierKey or "timber"', 'if type(shape.tiers[tierName]) ~= "table" then'),
            ('if type(shape.tiers[tierName]) ~= "table" then', "for _, spec in ipairs(shape.tiers[tierName]) do"),
            ("for _, spec in ipairs(shape.tiers[tierName]) do", 'if type(spec) ~= "table" or type(spec.name) ~= "string" then'),
            ('if type(spec) ~= "table" or type(spec.name) ~= "string" then', "table.insert(names, spec.name)"),
        ],
    },
    17: {
        "file": "shared/Tools.luau",
        "map": "Shared/Tools.luau",
        "start": "function Tools.describe(id, tier)",
        "end": "return Tools",
        "snippets": [
            "if type(shape.cooldown) ~= \"number\" or shape.cooldown ~= shape.cooldown or math.abs(shape.cooldown) == math.huge or shape.cooldown <= 0 then",
            "shape.cooldown = 1",
            "if type(shape.reach) ~= \"number\" or shape.reach ~= shape.reach or math.abs(shape.reach) == math.huge or shape.reach <= 0 then",
            "shape.reach = 6",
        ],
        "order": [
            ("shape.cooldown = 1", 'return string.format("%s %s: %d parts'),
            ("shape.reach = 6", 'return string.format("%s %s: %d parts'),
        ],
    },
    18: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function ensurePool()",
        "end": "local state = {",
        "snippets": [
            'if type(slot) ~= "table" then',
            'if type(slot) ~= "table" or type(slot.parts) ~= "table" then',
        ],
        "order": [
            ('if type(slot) ~= "table" then', "if slot.part and slot.part.Parent then"),
            ('if type(slot) ~= "table" or type(slot.parts) ~= "table" then', "for _, part in ipairs(slot.parts or {}) do"),
        ],
    },
    19: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function floatNumber(at: Vector3, points: number, critical: boolean)",
        "end": "local function bannerWidth(): number",
        "snippets": [
            'if type(slot) ~= "table" or not slot.part or not slot.label then',
        ],
        "order": [
            ('if type(slot) ~= "table" or not slot.part or not slot.label then', "local host, label = slot.part, slot.label"),
        ],
    },
    20: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function coreNear(at: Vector3)",
        "end": "local function onCorePop(at, _rank)",
        "snippets": [
            "local pos = inst.Position",
            "if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z",
            "or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then",
        ],
        "order": [
            ("local pos = inst.Position", "local distance = (inst.Position - at).Magnitude"),
        ],
    },
}


def check_round(test, n: int) -> None:
    spec = ROUNDS[n]
    beta = BETA / spec["file"]
    copy = MAP / spec["map"]
    test.assertTrue(beta.is_file(), f"missing BETA source {beta}")
    test.assertTrue(copy.is_file(), f"missing map copy {copy}")
    code = code_only(beta.read_text(encoding="utf-8"))
    start = code.index(spec["start"])
    end = code.index(spec["end"], start)
    fn = code[start:end]
    for snippet in spec["snippets"]:
        test.assertIn(snippet, fn, f"round {n} missing guard: {snippet}")
    for before, after in spec.get("order", []):
        test.assertIn(before, fn, f"round {n} missing before: {before}")
        test.assertIn(after, fn, f"round {n} missing after: {after}")
        test.assertLess(fn.index(before), fn.index(after), f"round {n} order: {before} must come before {after}")
    test.assertEqual(beta.read_bytes(), copy.read_bytes(), f"round {n} BETA and map copies must be byte-identical")
