"""Shared pin helper for pickaxe audit pass 56 (TEST ONLY).

Each round test checks one fresh guard in the BETA source and checks the map copy is
byte-identical. The helper is imported by the 20 round test files.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"

ROUNDS = {
    1: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "title": "PickaxeJuiceClient.clearLook guards a malformed spark list and slot",
        "fault": "PickaxeJuiceClient.clearLook walked p.sparks and indexed each spark slot without checking they were tables, so a malformed spark list or slot errored the look reset.",
        "fix": "PickaxeJuiceClient.clearLook now replaces a non-table p.sparks with an empty list and skips non-table spark slots before touching tokens and tweens.",
        "snippets": [
            "if type(p.sparks) ~= \"table\" then",
            "p.sparks = {}",
            "for _, slot in ipairs(p.sparks or {}) do",
            "-- Pass 56 round 01: a malformed spark slot must not be indexed by the look reset.",
        ],
        "order": [
            ("-- Pass 56 round 01: a malformed spark list must not be walked by the look reset.", "for _, slot in ipairs(p.sparks or {}) do"),
            ("p.sparks = {}", "for _, slot in ipairs(p.sparks or {}) do"),
            ("for _, slot in ipairs(p.sparks or {}) do", "-- Pass 56 round 01: a malformed spark slot must not be indexed by the look reset."),
        ],
    },
    2: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "title": "PickaxeJuiceClient.clearLook guards a malformed star list, slot and tween/part lists",
        "fault": "PickaxeJuiceClient.clearLook walked p.stars and each star slot.tweens and slot.parts without checking they were tables, so a malformed star list or slot errored the look reset.",
        "fix": "PickaxeJuiceClient.clearLook now replaces a non-table p.stars with an empty list, skips non-table star slots and normalizes non-table tweens and parts lists before walking them.",
        "snippets": [
            "if type(p.stars) ~= \"table\" then",
            "p.stars = {}",
            "for _, slot in ipairs(p.stars or {}) do",
            "-- Pass 56 round 02: a malformed star slot or tween/part list must not be read.",
            "if type(slot.tweens) ~= \"table\" then",
            "slot.tweens = {}",
            "if type(slot.parts) ~= \"table\" then",
            "slot.parts = {}",
        ],
        "order": [
            ("-- Pass 56 round 02: a malformed star list must not be walked by the look reset.", "for _, slot in ipairs(p.stars or {}) do"),
            ("if type(slot.tweens) ~= \"table\" then", "for _, tween in ipairs(slot.tweens) do"),
            ("if type(slot.parts) ~= \"table\" then", "for _, bar in ipairs(slot.parts) do"),
        ],
    },
    3: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "title": "PickaxeJuiceClient.clearLook guards malformed dust and break dust lists and slots",
        "fault": "PickaxeJuiceClient.clearLook walked p.dust and p.breakDust and indexed each slot without checking they were tables, so a malformed dust list or slot errored the look reset.",
        "fix": "PickaxeJuiceClient.clearLook now replaces non-table p.dust and p.breakDust with empty lists and skips non-table dust slots before touching tokens and tweens.",
        "snippets": [
            "if type(p.dust) ~= \"table\" then",
            "p.dust = {}",
            "if type(p.breakDust) ~= \"table\" then",
            "p.breakDust = {}",
            "-- Pass 56 round 03: a malformed dust slot must not be indexed.",
            "-- Pass 56 round 03: a malformed break dust slot must not be indexed.",
        ],
        "order": [
            ("p.dust = {}", "for _, slot in ipairs(p.dust or {}) do"),
            ("-- Pass 56 round 03: a malformed dust slot must not be indexed.", "for _, slot in ipairs(p.breakDust or {}) do"),
            ("p.breakDust = {}", "for _, slot in ipairs(p.breakDust or {}) do"),
            ("-- Pass 56 round 03: a malformed break dust slot must not be indexed.", "for _, slot in ipairs(p.rings or {}) do"),
        ],
    },
    4: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "title": "PickaxeJuiceClient.clearLook guards a malformed ring list and slot",
        "fault": "PickaxeJuiceClient.clearLook walked p.rings and indexed each ring slot without checking they were tables, so a malformed ring list or slot errored the look reset.",
        "fix": "PickaxeJuiceClient.clearLook now replaces a non-table p.rings with an empty list and skips non-table ring slots before touching tokens and tweens.",
        "snippets": [
            "if type(p.rings) ~= \"table\" then",
            "p.rings = {}",
            "for _, slot in ipairs(p.rings or {}) do",
            "-- Pass 56 round 04: a malformed ring slot must not be indexed by the look reset.",
        ],
        "order": [
            ("-- Pass 56 round 04: a malformed ring list must not be walked by the look reset.", "for _, slot in ipairs(p.rings or {}) do"),
            ("p.rings = {}", "for _, slot in ipairs(p.rings or {}) do"),
            ("for _, slot in ipairs(p.rings or {}) do", "-- Pass 56 round 04: a malformed ring slot must not be indexed by the look reset."),
        ],
    },
    5: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "title": "PickaxeJuiceClient.clearLook guards malformed crack slots and tween/part lists",
        "fault": "PickaxeJuiceClient.clearLook walked p.cracks and each crack slot.tweens and slot.parts without checking they were tables, so a malformed crack list or slot errored the look reset.",
        "fix": "PickaxeJuiceClient.clearLook now replaces a non-table p.cracks with an empty list, skips non-table crack slots and normalizes non-table tweens and parts lists before walking them.",
        "snippets": [
            "if type(p.cracks) ~= \"table\" then",
            "p.cracks = {}",
            "for _, slot in ipairs(p.cracks or {}) do",
            "-- Pass 56 round 05: a malformed crack slot or tween/part list must not be read.",
            "if type(slot.tweens) ~= \"table\" then",
            "if type(slot.parts) ~= \"table\" then",
        ],
        "order": [
            ("-- Pass 56 round 05: a malformed crack list must not be walked by the look reset.", "for _, slot in ipairs(p.cracks or {}) do"),
            ("if type(slot.tweens) ~= \"table\" then", "for _, tween in ipairs(slot.tweens) do"),
            ("if type(slot.parts) ~= \"table\" then", "for _, bar in ipairs(slot.parts) do"),
        ],
    },
    6: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "title": "PickaxeJuiceClient.clearLook guards a malformed weak-spot list and slot",
        "fault": "PickaxeJuiceClient.clearLook walked p.weakSpots and indexed each weak-spot slot without checking they were tables, so a malformed weak-spot list or slot errored the look reset.",
        "fix": "PickaxeJuiceClient.clearLook now replaces a non-table p.weakSpots with an empty list and skips non-table weak-spot slots before touching tokens and tweens.",
        "snippets": [
            "if type(p.weakSpots) ~= \"table\" then",
            "p.weakSpots = {}",
            "for _, slot in ipairs(p.weakSpots or {}) do",
            "-- Pass 56 round 06: a malformed weak-spot slot must not be indexed by the look reset.",
        ],
        "order": [
            ("-- Pass 56 round 06: a malformed weak-spot list must not be walked by the look reset.", "for _, slot in ipairs(p.weakSpots or {}) do"),
            ("p.weakSpots = {}", "for _, slot in ipairs(p.weakSpots or {}) do"),
            ("for _, slot in ipairs(p.weakSpots or {}) do", "-- Pass 56 round 06: a malformed weak-spot slot must not be indexed by the look reset."),
        ],
    },
    7: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function coreNear(at: Vector3)",
        "end": "local function onCorePop",
        "title": "PickaxeJuiceClient.coreNear guards a non-Instance tagged core key",
        "fault": "PickaxeJuiceClient.coreNear read inst.Parent and called IsA for every key in taggedCores without checking the key was an Instance, so a non-Instance key errored the nearest-core scan.",
        "fix": "PickaxeJuiceClient.coreNear now removes a non-Instance tagged core key and skips it before reading Parent or calling IsA.",
        "snippets": [
            'if typeof(inst) ~= "Instance" then',
            "taggedCores[inst] = nil",
            "continue",
        ],
        "order": [
            ("for inst in pairs(taggedCores) do", 'if typeof(inst) ~= "Instance" then'),
            ('if typeof(inst) ~= "Instance" then', "if not inst.Parent then"),
        ],
    },
    8: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function showBannerNow(text: string)",
        "end": "local function showBanner(text: string)",
        "title": "PickaxeJuiceClient.showBannerNow guards a non-table CONFIG",
        "fault": "PickaxeJuiceClient.showBannerNow read and wrote CONFIG.bannerSeconds without checking CONFIG was a table, so a non-table CONFIG errored the banner timer.",
        "fix": "PickaxeJuiceClient.showBannerNow now replaces a non-table CONFIG with an empty table before reading bannerSeconds.",
        "snippets": [
            'if type(CONFIG) ~= "table" then',
            "CONFIG = {}",
            "local bannerSeconds = tonumber(CONFIG.bannerSeconds) or 2.4",
        ],
        "order": [
            ("-- Pass 56 round 08: a non-table CONFIG must not be indexed for banner seconds.", "local bannerSeconds = tonumber(CONFIG.bannerSeconds) or 2.4"),
            ("CONFIG = {}", "local bannerSeconds = tonumber(CONFIG.bannerSeconds) or 2.4"),
        ],
    },
    9: {
        "file": "client/PickaxeCarry.luau",
        "map": "Client/PickaxeCarry.luau",
        "start": "function PickaxeCarry.targetFor(tool, character): number",
        "end": "local state = nil",
        "title": "PickaxeCarry.targetFor guards a non-Instance Handle child",
        "fault": "PickaxeCarry.targetFor called IsA on the Handle child from FindFirstChild without checking it was an Instance, so a non-Instance handle errored the carry target check.",
        "fix": "PickaxeCarry.targetFor now clears a non-Instance Handle child to nil before IsA.",
        "snippets": [
            'local handle = tool:FindFirstChild("Handle")',
            'if handle ~= nil and typeof(handle) ~= "Instance" then',
            "handle = nil",
            'if not handle or not handle:IsA("BasePart") then',
        ],
        "order": [
            ('local handle = tool:FindFirstChild("Handle")', 'if handle ~= nil and typeof(handle) ~= "Instance" then'),
            ('if handle ~= nil and typeof(handle) ~= "Instance" then', 'if not handle or not handle:IsA("BasePart") then'),
        ],
    },
    10: {
        "file": "client/PickaxeCarry.luau",
        "map": "Client/PickaxeCarry.luau",
        "start": "function PickaxeCarry.targetFor(tool, character): number",
        "end": "local state = nil",
        "title": "PickaxeCarry.targetFor guards a non-Instance Humanoid child",
        "fault": "PickaxeCarry.targetFor read hum.Health after only a truthy check on the Humanoid from FindFirstChildOfClass, so a non-Instance Humanoid errored the carry target check.",
        "fix": "PickaxeCarry.targetFor now clears a non-Instance Humanoid child to nil before reading health or seat state.",
        "snippets": [
            'local hum = character:FindFirstChildOfClass("Humanoid")',
            "-- Pass 56 round 10: a non-Instance Humanoid child must not be read for health.",
            "if hum ~= nil and typeof(hum) ~= \"Instance\" then",
            "hum = nil",
            "local health = hum.Health",
        ],
        "order": [
            ('local hum = character:FindFirstChildOfClass("Humanoid")', "-- Pass 56 round 10: a non-Instance Humanoid child must not be read for health."),
            ("hum = nil", "local health = hum.Health"),
        ],
    },
    11: {
        "file": "client/PickaxeCarry.luau",
        "map": "Client/PickaxeCarry.luau",
        "start": "local function resolve(st)",
        "end": "local function dropDiedConn(st)",
        "title": "PickaxeCarry.resolve guards a non-Instance Handle child",
        "fault": "PickaxeCarry.resolve called IsA on the Handle child from FindFirstChild without checking it was an Instance, so a non-Instance handle errored the carry resolve.",
        "fix": "PickaxeCarry.resolve now clears a non-Instance Handle child to nil before IsA.",
        "snippets": [
            'local handle = tool:FindFirstChild("Handle")',
            'if handle ~= nil and typeof(handle) ~= "Instance" then',
            "handle = nil",
            'if not handle or not handle:IsA("BasePart") then',
        ],
        "order": [
            ('if handle ~= nil and typeof(handle) ~= "Instance" then', 'if not handle or not handle:IsA("BasePart") then'),
        ],
    },
    12: {
        "file": "client/PickaxeCarry.luau",
        "map": "Client/PickaxeCarry.luau",
        "start": "local function resolve(st)",
        "end": "local function dropDiedConn(st)",
        "title": "PickaxeCarry.resolve guards non-Instance arm and torso children",
        "fault": "PickaxeCarry.resolve called IsA on Right Arm and Torso children from FindFirstChild without checking they were Instances, so a non-Instance arm or torso errored the carry resolve.",
        "fix": "PickaxeCarry.resolve now clears non-Instance arm or torso children to nil before the BasePart checks.",
        "snippets": [
            'local arm = st.character:FindFirstChild("Right Arm")',
            'local torso = st.character:FindFirstChild("Torso")',
            'if arm ~= nil and typeof(arm) ~= "Instance" then',
            'if torso ~= nil and typeof(torso) ~= "Instance" then',
            "arm = nil",
            "torso = nil",
        ],
        "order": [
            ('if arm ~= nil and typeof(arm) ~= "Instance" then', 'if not arm or not torso then'),
            ('if torso ~= nil and typeof(torso) ~= "Instance" then', 'if not arm or not torso then'),
            ('if not arm or not torso then', 'if not arm:IsA("BasePart") or not torso:IsA("BasePart") then'),
        ],
    },
    13: {
        "file": "client/PickaxeCarry.luau",
        "map": "Client/PickaxeCarry.luau",
        "start": "local function resolve(st)",
        "end": "local function dropDiedConn(st)",
        "title": "PickaxeCarry.resolve guards a non-Instance HGGrip joint child",
        "fault": "PickaxeCarry.resolve called IsA on the HGGrip child from FindFirstChild without checking it was an Instance, so a non-Instance joint errored the carry resolve.",
        "fix": "PickaxeCarry.resolve now clears a non-Instance joint child to nil before the Motor6D check.",
        "snippets": [
            'local joint = handle:FindFirstChild("HGGrip") or arm:FindFirstChild("HGGrip")',
            'if joint ~= nil and typeof(joint) ~= "Instance" then',
            "joint = nil",
            'if not joint or not joint:IsA("Motor6D") then',
        ],
        "order": [
            ('if joint ~= nil and typeof(joint) ~= "Instance" then', 'if not joint or not joint:IsA("Motor6D") then'),
        ],
    },
    14: {
        "file": "client/PickaxeCarry.luau",
        "map": "Client/PickaxeCarry.luau",
        "start": "local function resolve(st)",
        "end": "local function dropDiedConn(st)",
        "title": "PickaxeCarry.resolve guards a non-Instance shoulder child",
        "fault": "PickaxeCarry.resolve called IsA on the Right Shoulder child from FindFirstChild without checking it was an Instance, so a non-Instance shoulder errored the carry resolve.",
        "fix": "PickaxeCarry.resolve now clears a non-Instance shoulder child to nil before the Motor6D check.",
        "snippets": [
            'local shoulder = torso:FindFirstChild("Right Shoulder")',
            'if shoulder ~= nil and typeof(shoulder) ~= "Instance" then',
            "shoulder = nil",
            'if shoulder and (not shoulder:IsA("Motor6D") or shoulder.Part0 ~= torso or shoulder.Part1 ~= arm) then',
        ],
        "order": [
            ('if shoulder ~= nil and typeof(shoulder) ~= "Instance" then', 'if shoulder and (not shoulder:IsA("Motor6D") or shoulder.Part0 ~= torso or shoulder.Part1 ~= arm) then'),
        ],
    },
    15: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "function PickaxeSwing.faceAim(character, aim): boolean",
        "end": "return PickaxeSwing",
        "title": "PickaxeSwing.faceAim guards a non-Instance Humanoid child",
        "fault": "PickaxeSwing.faceAim read hum.Health after only a truthy check on the Humanoid from FindFirstChildOfClass, so a non-Instance Humanoid errored the aim turn.",
        "fix": "PickaxeSwing.faceAim now clears a non-Instance Humanoid child to nil before reading health or sit state.",
        "snippets": [
            'local hum = character:FindFirstChildOfClass("Humanoid")',
            "-- Pass 56 round 15: a non-Instance Humanoid child must not be read for health in faceAim.",
            "if hum ~= nil and typeof(hum) ~= \"Instance\" then",
            "hum = nil",
            'if hum and type(hum.Health) == "number" and not (hum.Health > 0) then',
        ],
        "order": [
            ('local hum = character:FindFirstChildOfClass("Humanoid")', "-- Pass 56 round 15: a non-Instance Humanoid child must not be read for health in faceAim."),
            ("hum = nil", 'if hum and type(hum.Health) == "number" and not (hum.Health > 0) then'),
        ],
    },
    16: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "function PickaxeSwing.playR6(character, kind, onImpact)",
        "end": "function PickaxeSwing.play(character, kind, onImpact)",
        "title": "PickaxeSwing.playR6 guards a non-Instance Humanoid child",
        "fault": "PickaxeSwing.playR6 read hum.Health after only a truthy check on the Humanoid from FindFirstChildOfClass, so a non-Instance Humanoid errored the swing setup.",
        "fix": "PickaxeSwing.playR6 now clears a non-Instance Humanoid child to nil before reading health.",
        "snippets": [
            'local hum = character:FindFirstChildOfClass("Humanoid")',
            "-- Pass 56 round 16: a non-Instance Humanoid child must not be read for health in playR6.",
            "if hum ~= nil and typeof(hum) ~= \"Instance\" then",
            "hum = nil",
            'if hum and type(hum.Health) ~= "number" then',
        ],
        "order": [
            ('local hum = character:FindFirstChildOfClass("Humanoid")', "-- Pass 56 round 16: a non-Instance Humanoid child must not be read for health in playR6."),
            ("hum = nil", 'if hum and type(hum.Health) ~= "number" then'),
        ],
    },
    17: {
        "file": "server/ToolOwn.luau",
        "map": "Server/ToolOwn.luau",
        "start": "local function gripOnEquip(tool, player)",
        "end": "local function holders(player)",
        "title": "ToolOwn.gripOnEquip guards a non-Instance equipped character",
        "fault": "ToolOwn.gripOnEquip passed player.Character to Pickaxe.grip from the Equipped callback without checking it was an Instance, so a non-Instance character errored the equip grip.",
        "fix": "ToolOwn.gripOnEquip now clears a non-Instance equipped character to nil before saving it or calling Pickaxe.grip.",
        "snippets": [
            "local char = player.Character",
            "-- Pass 56 round 17: a non-Instance equipped character must not reach Pickaxe.grip.",
            "if char ~= nil and typeof(char) ~= \"Instance\" then",
            "char = nil",
            "Pickaxe.grip(tool, char)",
        ],
        "order": [
            ("local char = player.Character", "-- Pass 56 round 17: a non-Instance equipped character must not reach Pickaxe.grip."),
            ("char = nil", "lastChar = char"),
            ("lastChar = char", "Pickaxe.grip(tool, char)"),
        ],
    },
    18: {
        "file": "server/ToolOwn.luau",
        "map": "Server/ToolOwn.luau",
        "start": "local function gripOnEquip(tool, player)",
        "end": "local function holders(player)",
        "title": "ToolOwn.gripOnEquip guards a non-Instance unequipped character",
        "fault": "ToolOwn.gripOnEquip passed lastChar or player.Character to Pickaxe.ungrip from the Unequipped callback without checking it was an Instance, so a non-Instance character errored the unequip ungrip.",
        "fix": "ToolOwn.gripOnEquip now clears a non-Instance unequipped character to nil before calling Pickaxe.ungrip.",
        "snippets": [
            "local char = lastChar or player.Character",
            "-- Pass 56 round 18: a non-Instance unequipped character must not reach Pickaxe.ungrip.",
            "if char ~= nil and typeof(char) ~= \"Instance\" then",
            "char = nil",
            "Pickaxe.ungrip(tool, char)",
        ],
        "order": [
            ("local char = lastChar or player.Character", "-- Pass 56 round 18: a non-Instance unequipped character must not reach Pickaxe.ungrip."),
            ("char = nil", "Pickaxe.ungrip(tool, char)"),
        ],
    },
    19: {
        "file": "client/ToolInput.luau",
        "map": "Client/ToolInput.luau",
        "start": "local function showSpyglass(onNow: boolean)",
        "end": "local function restoreShield()",
        "title": "ToolInput.showSpyglass guards a malformed stored FOV on a camera swap",
        "fault": "ToolInput.showSpyglass wrote spyglassBase into the old camera FieldOfView on a camera swap without checking the stored value was a finite number, so a malformed stored FOV errored the swap.",
        "fix": "ToolInput.showSpyglass now restores the old camera FOV only when spyglassBase is a finite number on a camera swap.",
        "snippets": [
            "-- Pass 56 round 19: a malformed stored FOV must not be restored on a camera swap.",
            'if type(spyglassBase) == "number" and spyglassBase == spyglassBase and math.abs(spyglassBase) ~= math.huge then',
            "spyglassCamera.FieldOfView = spyglassBase",
        ],
        "order": [
            ("if spyglassCamera and spyglassBase then", "-- Pass 56 round 19: a malformed stored FOV must not be restored on a camera swap."),
            ("-- Pass 56 round 19: a malformed stored FOV must not be restored on a camera swap.", "spyglassCamera.FieldOfView = spyglassBase"),
        ],
    },
    20: {
        "file": "server/ToolUse.luau",
        "map": "Server/ToolUse.luau",
        "start": "bandage = function(player, _tool)",
        "end": "pickaxe = function(player, _tool)",
        "title": "ToolUse bandage job guards a non-Instance Humanoid child",
        "fault": "ToolUse JOBS.bandage read hum.Health after only a truthy check on the Humanoid from FindFirstChildOfClass, so a non-Instance Humanoid errored the bandage job.",
        "fix": "ToolUse JOBS.bandage now clears a non-Instance Humanoid child to nil before reading health.",
        "snippets": [
            'local hum = char and char:FindFirstChildOfClass("Humanoid")',
            "-- Pass 56 round 20: a non-Instance Humanoid must not be read for health.",
            "if hum ~= nil and typeof(hum) ~= \"Instance\" then",
            "hum = nil",
            "if not hum then",
        ],
        "order": [
            ('local hum = char and char:FindFirstChildOfClass("Humanoid")', "-- Pass 56 round 20: a non-Instance Humanoid must not be read for health."),
            ("hum = nil", "if not hum then"),
            ("if not hum then", "if type(hum.Health) ~= \"number\" and type(hum.Health) ~= \"string\" then"),
        ],
    },
}


def code_only(text: str) -> str:
    # Keep pass comments so they can anchor each fresh guard in the right loop.
    return text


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
