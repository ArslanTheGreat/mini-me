"""Shared pin helper for pickaxe audit pass 54 (TEST ONLY).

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
        "file": "shared/PickaxeLadder.luau",
        "map": "Shared/PickaxeLadder.luau",
        "start": "function PickaxeLadder.meshFor(key: string): number?",
        "end": "function PickaxeLadder.metaFor(borrow: string)",
        "snippets": [
            'if row and type(row.borrow) ~= "string" then',
            "return nil",
        ],
        "order": [
            ('if row and type(row.borrow) ~= "string" then', 'if row and type(PickaxeLadder.OWNED_MESHES[row.borrow]) ~= "number" then'),
        ],
    },
    2: {
        "file": "shared/PickaxeJuice.luau",
        "map": "Shared/PickaxeJuice.luau",
        "start": "PickaxeJuice.PROFILES = {}",
        "end": "PickaxeJuice.ORDER =",
        "snippets": [
            'if type(row.key) ~= "string" then',
            'row.key = ""',
        ],
        "order": [
            ('if type(row.key) ~= "string" then', "PickaxeJuice.PROFILES[row.key] = {"),
        ],
    },
    3: {
        "file": "shared/PickaxeTiers.luau",
        "map": "Shared/PickaxeTiers.luau",
        "start": "PickaxeTiers.tiers = {}",
        "end": "PickaxeTiers.TARGET_STUDS",
        "snippets": [
            'if type(row.price) ~= "number" or row.price ~= row.price or math.abs(row.price) == math.huge or row.price < 0 then',
            "row.price = 0",
            'if type(row.glimmer) ~= "number" or row.glimmer ~= row.glimmer or math.abs(row.glimmer) == math.huge or row.glimmer < 0 then',
            "row.glimmer = 0",
        ],
        "order": [
            ("row.price = 0", "PickaxeTiers.tiers[i] = {"),
            ("row.glimmer = 0", "PickaxeTiers.tiers[i] = {"),
        ],
    },
    4: {
        "file": "server/ToolUse.luau",
        "map": "Server/ToolUse.luau",
        "start": "function ToolUse.start()",
        "end": "return ToolUse",
        "snippets": [
            "if Players.PlayerRemoving then",
            "Players.PlayerRemoving:Connect(function(player)",
        ],
        "order": [
            ("if Players.PlayerRemoving then", "Players.PlayerRemoving:Connect(function(player)"),
        ],
    },
    5: {
        "file": "server/ToolUse.luau",
        "map": "Server/ToolUse.luau",
        "start": "local function onUse(player, id)",
        "end": "local started = false",
        "snippets": [
            'if type(job) ~= "function" then',
            "if job(player, tool) then",
        ],
        "order": [
            ("local job = JOBS[id]", 'if type(job) ~= "function" then'),
            ('if type(job) ~= "function" then', "if job(player, tool) then"),
        ],
    },
    6: {
        "file": "client/ToolInput.luau",
        "map": "Client/ToolInput.luau",
        "start": "local function ready(id: string, tool: Tool): boolean",
        "end": "local syncHook",
        "snippets": [
            "local last = lastUse[id]",
            'if type(last) ~= "number" or last ~= last or math.abs(last) == math.huge then',
            "last = -100",
            "lastUse[id] = last",
        ],
        "order": [
            ("local last = lastUse[id]", 'if type(last) ~= "number"'),
            ("lastUse[id] = last", "if now - last < cooldownOf(tool) then"),
        ],
    },
    7: {
        "file": "client/ToolInput.luau",
        "map": "Client/ToolInput.luau",
        "start": "local function useTool(source: string)",
        "end": "local function onAction",
        "snippets": [
            'if use ~= nil and typeof(use) ~= "Instance" then',
            "use = nil",
            'if not (use and use:IsA("RemoteEvent")) then',
        ],
        "order": [
            ('if use ~= nil and typeof(use) ~= "Instance" then', 'if not (use and use:IsA("RemoteEvent")) then'),
        ],
    },
    8: {
        "file": "server/ToolOwn.luau",
        "map": "Server/ToolOwn.luau",
        "start": "function ToolOwn.start()",
        "end": "return ToolOwn",
        "snippets": [
            'if typeof(remotes) ~= "Instance" then',
            "remotes = nil",
            "remotes:Destroy()",
        ],
        "order": [
            ('if typeof(remotes) ~= "Instance" then', "remotes:Destroy()"),
            ("remotes = nil", "remotes:Destroy()"),
        ],
    },
    9: {
        "file": "server/ToolOwn.luau",
        "map": "Server/ToolOwn.luau",
        "start": "local function handPickaxe(player)",
        "end": "local function handBack(player, char)",
        "snippets": [
            'if char ~= nil and typeof(char) ~= "Instance" then',
            "char = nil",
            'local hum = char and char:FindFirstChildOfClass("Humanoid")',
        ],
        "order": [
            ('if char ~= nil and typeof(char) ~= "Instance" then', 'local hum = char and char:FindFirstChildOfClass("Humanoid")'),
        ],
    },
    10: {
        "file": "server/ToolOwn.luau",
        "map": "Server/ToolOwn.luau",
        "start": "local function wantedIds(player)",
        "end": "local gripped = setmetatable",
        "snippets": [
            "if pick and pick == pick and pick >= 1 and math.abs(pick) ~= math.huge then",
        ],
        "order": [
            ("local pick = tonumber(rawPick)", "if pick and pick == pick and pick >= 1 and math.abs(pick) ~= math.huge then"),
        ],
    },
    11: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "function PickaxeSwing.faceAim(character, aim): boolean",
        "end": "PickaxeSwing.Players = Players",
        "snippets": [
            'if align ~= nil and typeof(align) ~= "Instance" then',
            "align = nil",
            'if align and align:IsA("AlignOrientation") then',
        ],
        "order": [
            ('if align ~= nil and typeof(align) ~= "Instance" then', 'if align and align:IsA("AlignOrientation") then'),
        ],
    },
    12: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "function PickaxeSwing.playR6(character, kind, onImpact)",
        "end": "function PickaxeSwing.play(character, kind, onImpact)",
        "snippets": [
            "local strikeDefaults = { frames = 20, contactFrame = 7, contactTime = 7 / 30, followFrame = 12, followTime = 12 / 30, holdFrames = 20, totalFrames = 20 }",
            'if type(strike[field]) ~= "number" or strike[field] ~= strike[field] or math.abs(strike[field]) == math.huge or strike[field] < 0 then',
            "strike[field] = fallback",
            'if type(strike.name) ~= "string" then',
            'strike.name = "swing"',
            'if type(strike.id) ~= "number" then',
            "strike.id = stage",
        ],
        "order": [
            ("local strikeDefaults =", "local startedWall = workspace:GetServerTimeNow()"),
            ('if type(strike.id) ~= "number" then', "local startedWall = workspace:GetServerTimeNow()"),
        ],
    },
    13: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "function PickaxeSwing.idle(character)",
        "end": "PickaxeSwing.Players = Players",
        "snippets": [
            "if Players.PlayerRemoving then",
            "Players.PlayerRemoving:Connect(function(leaving)",
            "end)",
        ],
        "order": [
            ("if Players.PlayerRemoving then", "Players.PlayerRemoving:Connect(function(leaving)"),
        ],
    },
    14: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "snippets": [
            'if p ~= nil and type(p) ~= "table" then',
            "p = nil",
            'if type(p.flash) ~= "table" then',
            "p.flash = nil",
        ],
        "order": [
            ('if p ~= nil and type(p) ~= "table" then', "if p then"),
            ('if type(p.flash) ~= "table" then', "if p.flash.tween then"),
        ],
    },
    15: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "snippets": [
            'if type(p.chips) ~= "table" then',
            "p.chips = {}",
            'if type(slot) ~= "table" then',
            "continue",
        ],
        "order": [
            ('if type(p.chips) ~= "table" then', "for _, slot in ipairs(p.chips) do"),
            ('if type(slot) ~= "table" then', "if slot.tween then"),
        ],
    },
    16: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function floatNumber(at: Vector3, points: number, critical: boolean)",
        "end": "local function bannerWidth(): number",
        "snippets": [
            'if typeof(slot.part) ~= "Instance" or typeof(slot.label) ~= "Instance" then',
            'if slot.billboard ~= nil and typeof(slot.billboard) ~= "Instance" then',
            "slot.billboard = nil",
            "local host, label = slot.part, slot.label",
        ],
        "order": [
            ('if typeof(slot.part) ~= "Instance" or typeof(slot.label) ~= "Instance" then', "local host, label = slot.part, slot.label"),
            ('if slot.billboard ~= nil and typeof(slot.billboard) ~= "Instance" then', "local host, label = slot.part, slot.label"),
        ],
    },
    17: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function seamNear(at: Vector3)",
        "end": "local function criticalColour",
        "snippets": [
            'if type(Seams) ~= "table" or type(Seams.all) ~= "function" then',
            "local entries = Seams.all()",
            'if type(entries) ~= "table" then',
            "for _, entry in ipairs(entries) do",
        ],
        "order": [
            ('if type(Seams) ~= "table" or type(Seams.all) ~= "function" then', "local entries = Seams.all()"),
            ("local entries = Seams.all()", "for _, entry in ipairs(entries) do"),
        ],
    },
    18: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": 'local remotes = ReplicatedStorage:WaitForChild("MineLifeRemotes", 30)',
        "end": "local boundJuiceRemotes = remotes",
        "snippets": [
            'if impact ~= nil and typeof(impact) ~= "Instance" then',
            'if pop ~= nil and typeof(pop) ~= "Instance" then',
        ],
        "order": [
            ('if impact ~= nil and typeof(impact) ~= "Instance" then', 'if impact and impact:IsA("RemoteEvent") then'),
            ('if pop ~= nil and typeof(pop) ~= "Instance" then', 'if pop and pop:IsA("RemoteEvent") then'),
        ],
    },
    19: {
        "file": "client/PickaxeCarry.luau",
        "map": "Client/PickaxeCarry.luau",
        "start": "function PickaxeCarry.attach(tool, character)",
        "end": "function PickaxeCarry.detach(tool, character)",
        "snippets": [
            'if arm ~= nil and typeof(arm) ~= "Instance" then',
            "arm = nil",
            'if torso ~= nil and typeof(torso) ~= "Instance" then',
            "torso = nil",
        ],
        "order": [
            ('if arm ~= nil and typeof(arm) ~= "Instance" then', "local shoulder = if torso then torso:FindFirstChild"),
            ('if torso ~= nil and typeof(torso) ~= "Instance" then', "local shoulder = if torso then torso:FindFirstChild"),
        ],
    },
    20: {
        "file": "client/PickaxeClient.luau",
        "map": "Client/PickaxeClient.luau",
        "start": "local PickaxeCarry = require(script.Parent",
        "end": "local hud = Instance.new(",
        "snippets": [
            'if type(PickaxeTiers.TARGET_STUDS) ~= "number" or PickaxeTiers.TARGET_STUDS ~= PickaxeTiers.TARGET_STUDS or math.abs(PickaxeTiers.TARGET_STUDS) == math.huge or PickaxeTiers.TARGET_STUDS <= 0 then',
            "PickaxeTiers.TARGET_STUDS = 3.3",
            "local TARGET_STUDS = PickaxeTiers.TARGET_STUDS",
        ],
        "order": [
            ("PickaxeTiers.TARGET_STUDS = 3.3", "local TARGET_STUDS = PickaxeTiers.TARGET_STUDS"),
        ],
    },
}


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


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
