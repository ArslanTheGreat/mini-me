"""Shared pin helper for pickaxe audit pass 55 (TEST ONLY).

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
        "file": "shared/PickaxeTiers.luau",
        "map": "Shared/PickaxeTiers.luau",
        "start": "PickaxeTiers.tiers = {}",
        "end": "PickaxeTiers.TARGET_STUDS",
        "title": "PickaxeTiers module load guards non-string ladder keys and names",
        "fault": "PickaxeTiers module load copied row.key and row.name into each tier record without checking they were strings, so malformed ladder keys or names escaped into tiers.",
        "fix": "PickaxeTiers module load now resets a non-string row.key or row.name to an empty string before the tier record is written.",
        "snippets": [
            'if type(row.key) ~= "string" then',
            'row.key = ""',
            'if type(row.name) ~= "string" then',
            'row.name = ""',
        ],
        "order": [
            ('if type(row.key) ~= "string" then', "PickaxeTiers.tiers[i] = {"),
            ('if type(row.name) ~= "string" then', "PickaxeTiers.tiers[i] = {"),
        ],
    },
    2: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "function PickaxeSwing.faceAim(character, aim): boolean",
        "end": "return PickaxeSwing",
        "title": "PickaxeSwing.faceAim guards a non-Instance root child",
        "fault": "PickaxeSwing.faceAim called IsA on the HumanoidRootPart child from FindFirstChild without checking it was an Instance, so a non-Instance root errored the aim turn.",
        "fix": "PickaxeSwing.faceAim now clears a non-Instance HumanoidRootPart child to nil before IsA.",
        "snippets": [
            'local root = character:FindFirstChild("HumanoidRootPart")',
            'if root ~= nil and typeof(root) ~= "Instance" then',
            "root = nil",
        ],
        "order": [
            ('if root ~= nil and typeof(root) ~= "Instance" then', 'if not root or not root:IsA("BasePart") then'),
        ],
    },
    3: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "local function holdTime(character): number?",
        "end": "local camShakeToken",
        "title": "PickaxeSwing.holdTime guards malformed contact times on a hold",
        "fault": "PickaxeSwing.holdTime returned state.contactTime directly when hold was true, so a malformed stored contact time or CONTACT_TIME could break the proof hold.",
        "fix": "PickaxeSwing.holdTime now validates the stored contactTime and falls back to PickaxeClip.CONTACT_TIME and then 7 / 30 when either value is malformed.",
        "snippets": [
            "if hold == true then",
            "local contact = state and state.contactTime",
            "PickaxeClip.CONTACT_TIME = 7 / 30",
            "return contact",
        ],
        "order": [
            ("if hold == true then", "local contact = state and state.contactTime"),
            ("local contact = state and state.contactTime", "return contact"),
        ],
    },
    4: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "function PickaxeSwing.playR6(character, kind, onImpact)",
        "end": "function PickaxeSwing.play(character, kind, onImpact)",
        "title": "PickaxeSwing.playR6 guards malformed pattern totals",
        "fault": "PickaxeSwing.playR6 wrote PickaxeClip.PATTERN_TOTAL_FRAMES and PATTERN_TOTAL_SECONDS into character attributes without checking they were numbers, so a malformed total errored the swing setup.",
        "fix": "PickaxeSwing.playR6 now resets malformed pattern totals to 20 and 20 / 30 before the attribute writes.",
        "snippets": [
            'if type(PickaxeClip.PATTERN_TOTAL_FRAMES) ~= "number" or PickaxeClip.PATTERN_TOTAL_FRAMES ~= PickaxeClip.PATTERN_TOTAL_FRAMES or math.abs(PickaxeClip.PATTERN_TOTAL_FRAMES) == math.huge then',
            "PickaxeClip.PATTERN_TOTAL_FRAMES = 20",
            'if type(PickaxeClip.PATTERN_TOTAL_SECONDS) ~= "number" or PickaxeClip.PATTERN_TOTAL_SECONDS ~= PickaxeClip.PATTERN_TOTAL_SECONDS or math.abs(PickaxeClip.PATTERN_TOTAL_SECONDS) == math.huge then',
            "PickaxeClip.PATTERN_TOTAL_SECONDS = 20 / 30",
        ],
        "order": [
            ("PickaxeClip.PATTERN_TOTAL_FRAMES = 20", 'character:SetAttribute("HG_ComboTotalFrames", PickaxeClip.PATTERN_TOTAL_FRAMES)'),
            ("PickaxeClip.PATTERN_TOTAL_SECONDS = 20 / 30", 'character:SetAttribute("HG_ComboTotalSeconds", PickaxeClip.PATTERN_TOTAL_SECONDS)'),
        ],
    },
    5: {
        "file": "shared/PickaxeSwing.luau",
        "map": "Shared/PickaxeSwing.luau",
        "start": "local function fireImpact(character, state)",
        "end": "function PickaxeSwing.release(character)",
        "title": "PickaxeSwing.fireImpact guards malformed source and startedWall",
        "fault": "PickaxeSwing.fireImpact passed state.source to SetAttribute and string.format and subtracted state.startedWall without checking their types, so malformed impact fields errored the contact report.",
        "fix": "PickaxeSwing.fireImpact now resets a non-string source to swing and clears a malformed startedWall before the attribute write and format.",
        "snippets": [
            'if type(state.source) ~= "string" then',
            'state.source = "swing"',
            "if state.startedWall ~= nil and (type(state.startedWall) ~= \"number\" or state.startedWall ~= state.startedWall or math.abs(state.startedWall) == math.huge) then",
            "state.startedWall = nil",
        ],
        "order": [
            ('if type(state.source) ~= "string" then', "local contactAt = state.contactTime or PickaxeClip.CONTACT_TIME"),
            ('if type(state.source) ~= "string" then', 'character:SetAttribute("HG_ImpactSource", state.source)'),
            ("state.startedWall = nil", 'character:SetAttribute("HG_ContactDelay", if state.startedWall then contactWall - state.startedWall else impactAt)'),
        ],
    },
    6: {
        "file": "client/PickaxeClient.luau",
        "map": "Client/PickaxeClient.luau",
        "start": "local function fit(tool)",
        "end": "local KNOWN = {",
        "title": "PickaxeClient.fit guards a non-Instance tool",
        "fault": "PickaxeClient.fit passed the tool straight to Pickaxe.fit and read tool.Name through the fit log without checking it was an Instance, so a non-Instance tool errored the fit path.",
        "fix": "PickaxeClient.fit now returns nil for a non-Instance tool before calling Pickaxe.fit or reading tool.Name.",
        "snippets": [
            'if typeof(tool) ~= "Instance" then',
            "return nil",
            "local after = Pickaxe.fit(tool)",
        ],
        "order": [
            ('if typeof(tool) ~= "Instance" then', "local after = Pickaxe.fit(tool)"),
            ("local after = Pickaxe.fit(tool)", "tool.Name"),
        ],
    },
    7: {
        "file": "client/PickaxeClient.luau",
        "map": "Client/PickaxeClient.luau",
        "start": "local function retryCarry(tool, char)",
        "end": "task.delay(0.05, function()",
        "title": "PickaxeClient.retryCarry guards non-Instance tool and character",
        "fault": "PickaxeClient.retryCarry accepted a truthy non-Instance tool or character and later read tool.Parent and char.Parent, so a non-Instance value errored the carry retry.",
        "fix": "PickaxeClient.retryCarry now clears a non-Instance tool or character to nil before the truthy check and scheduled attach.",
        "snippets": [
            'if tool ~= nil and typeof(tool) ~= "Instance" then',
            "tool = nil",
            'if char ~= nil and typeof(char) ~= "Instance" then',
            "char = nil",
        ],
        "order": [
            ('if tool ~= nil and typeof(tool) ~= "Instance" then', "if not tool or not char then"),
            ('if char ~= nil and typeof(char) ~= "Instance" then', "if not tool or not char then"),
        ],
    },
    8: {
        "file": "server/ToolUse.luau",
        "map": "Server/ToolUse.luau",
        "start": "function ToolUse.start()",
        "end": "return ToolUse",
        "title": "ToolUse.start guards a non-Instance folder child",
        "fault": "ToolUse.start called IsA and Destroy on the remotes folder child from FindFirstChild without checking it was an Instance, so a non-Instance folder errored startup.",
        "fix": "ToolUse.start now clears a non-Instance folder child to nil before the Folder check and rebuilds the folder.",
        "snippets": [
            'if folder ~= nil and typeof(folder) ~= "Instance" then',
            "folder = nil",
            'if folder and not folder:IsA("Folder") then',
        ],
        "order": [
            ('if folder ~= nil and typeof(folder) ~= "Instance" then', 'if not folder then'),
        ],
    },
    9: {
        "file": "server/ToolUse.luau",
        "map": "Server/ToolUse.luau",
        "start": "function ToolUse.start()",
        "end": "return ToolUse",
        "title": "ToolUse.start guards a non-Instance remote child",
        "fault": "ToolUse.start called IsA and Destroy on the remotes event child from FindFirstChild without checking it was an Instance, so a non-Instance remote errored startup.",
        "fix": "ToolUse.start now clears a non-Instance remote child to nil before the RemoteEvent check and rebuilds the remote.",
        "snippets": [
            'if remote ~= nil and typeof(remote) ~= "Instance" then',
            "remote = nil",
            'if remote and not remote:IsA("RemoteEvent") then',
        ],
        "order": [
            ('if remote ~= nil and typeof(remote) ~= "Instance" then', 'if not remote then'),
        ],
    },
    10: {
        "file": "server/ToolOwn.luau",
        "map": "Server/ToolOwn.luau",
        "start": "local function retiredFolder()",
        "end": "local function toolName",
        "title": "ToolOwn.retiredFolder guards a non-Instance folder child",
        "fault": "ToolOwn.retiredFolder called IsA and Destroy on the HG_ToolRetired child from FindFirstChild without checking it was an Instance, so a non-Instance folder errored the retired tool move.",
        "fix": "ToolOwn.retiredFolder now clears a non-Instance folder child to nil before the Folder check and rebuilds the folder.",
        "snippets": [
            'if folder ~= nil and typeof(folder) ~= "Instance" then',
            "folder = nil",
            'if folder and not folder:IsA("Folder") then',
        ],
        "order": [
            ('if folder ~= nil and typeof(folder) ~= "Instance" then', 'if folder and not folder:IsA("Folder") then'),
        ],
    },
    11: {
        "file": "server/ToolOwn.luau",
        "map": "Server/ToolOwn.luau",
        "start": "local function templateKind(name)",
        "end": "local function pickaxeCurrent",
        "title": "ToolOwn.templateKind guards non-Instance template children",
        "fault": "ToolOwn.templateKind called FindFirstChild and IsA on ToolMeshes children without checking they were Instances, so a non-Instance folder or part errored the template check.",
        "fix": "ToolOwn.templateKind now clears a non-Instance ToolMeshes folder or template part to nil before FindFirstChild or IsA.",
        "snippets": [
            'local folder = ReplicatedStorage:FindFirstChild("ToolMeshes")',
            'if folder ~= nil and typeof(folder) ~= "Instance" then',
            'if part ~= nil and typeof(part) ~= "Instance" then',
        ],
        "order": [
            ('if folder ~= nil and typeof(folder) ~= "Instance" then', "local part = folder and folder:FindFirstChild(name)"),
            ('if part ~= nil and typeof(part) ~= "Instance" then', 'if part and part:IsA("MeshPart") then'),
        ],
    },
    12: {
        "file": "client/ToolInput.luau",
        "map": "Client/ToolInput.luau",
        "start": "local function showSpyglass(onNow: boolean)",
        "end": "local function restoreShield()",
        "title": "ToolInput.showSpyglass guards a non-Camera CurrentCamera",
        "fault": "ToolInput.showSpyglass checked only that CurrentCamera was an Instance before reading and writing FieldOfView, so a non-Camera Instance errored the zoom.",
        "fix": "ToolInput.showSpyglass now clears a CurrentCamera that is not a Camera before the zoom branch.",
        "snippets": [
            'if camera ~= nil and typeof(camera) == "Instance" and not camera:IsA("Camera") then',
            "camera = nil",
            "if onNow and camera then",
        ],
        "order": [
            ('if camera ~= nil and typeof(camera) == "Instance" and not camera:IsA("Camera") then', "if onNow and camera then"),
        ],
    },
    13: {
        "file": "client/ToolInput.luau",
        "map": "Client/ToolInput.luau",
        "start": "local function showSpyglass(onNow: boolean)",
        "end": "local function restoreShield()",
        "title": "ToolInput.showSpyglass guards a non-Camera restore camera",
        "fault": "ToolInput.showSpyglass checked only that the stored restore camera was an Instance before restoring FieldOfView, so a non-Camera Instance errored the restore.",
        "fix": "ToolInput.showSpyglass now clears a restore camera that is not a Camera before the FOV restore.",
        "snippets": [
            'if cam ~= nil and typeof(cam) ~= "Instance" then',
            'if cam ~= nil and typeof(cam) == "Instance" and not cam:IsA("Camera") then',
            "cam = nil",
            "cam.FieldOfView = base",
        ],
        "order": [
            ('if cam ~= nil and typeof(cam) ~= "Instance" then', 'if cam ~= nil and typeof(cam) == "Instance" and not cam:IsA("Camera") then'),
            ('if cam ~= nil and typeof(cam) == "Instance" and not cam:IsA("Camera") then', "local base = spyglassBase"),
        ],
    },
    14: {
        "file": "client/PickaxeCarry.luau",
        "map": "Client/PickaxeCarry.luau",
        "start": "function PickaxeCarry.attach(tool, character)",
        "end": "function PickaxeCarry.detach(tool, character)",
        "title": "PickaxeCarry.attach guards a non-Instance Handle child",
        "fault": "PickaxeCarry.attach called IsA on the Handle child from FindFirstChild without checking it was an Instance, so a non-Instance handle errored the shoulder carry attach.",
        "fix": "PickaxeCarry.attach now clears a non-Instance Handle child to nil before IsA.",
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
    15: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function fxFolder(): Folder",
        "end": "local PARK = CFrame.new(0, -500, 0)",
        "title": "PickaxeJuiceClient.fxFolder guards a non-Instance folder child",
        "fault": "PickaxeJuiceClient.fxFolder called IsA and Destroy on the HG_Juice child from FindFirstChild without checking it was an Instance, so a non-Instance folder errored effect pool setup.",
        "fix": "PickaxeJuiceClient.fxFolder now clears a non-Instance HG_Juice child to nil before the Folder check and rebuilds the folder.",
        "snippets": [
            'local folder = workspace:FindFirstChild("HG_Juice")',
            'if folder ~= nil and typeof(folder) ~= "Instance" then',
            "folder = nil",
            'if folder and not folder:IsA("Folder") then',
        ],
        "order": [
            ('if folder ~= nil and typeof(folder) ~= "Instance" then', 'if folder and not folder:IsA("Folder") then'),
        ],
    },
    16: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function ensurePool()",
        "end": "local function clearLook()",
        "title": "PickaxeJuiceClient.ensurePool guards a non-table hit pool",
        "fault": "PickaxeJuiceClient.ensurePool indexed hitPool.folder without checking hitPool was a table, so a non-table stored pool errored pool setup.",
        "fix": "PickaxeJuiceClient.ensurePool now clears a non-table hitPool to nil after finding the folder and before indexing it.",
        "snippets": [
            "local folder = fxFolder()",
            "if hitPool ~= nil and type(hitPool) ~= \"table\" then",
            "hitPool = nil",
            "if hitPool and hitPool.folder == folder and poolIntact() then",
        ],
        "order": [
            ("local folder = fxFolder()", 'if hitPool ~= nil and type(hitPool) ~= "table" then'),
            ('if hitPool ~= nil and type(hitPool) ~= "table" then', "if hitPool and hitPool.folder == folder and poolIntact() then"),
        ],
    },
    17: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "title": "PickaxeJuiceClient.clearLook guards a malformed number list and slot",
        "fault": "PickaxeJuiceClient.clearLook walked p.numbers and indexed each number slot without checking they were tables, so a malformed number list or slot errored the look reset.",
        "fix": "PickaxeJuiceClient.clearLook now replaces a non-table p.numbers with an empty list and skips non-table number slots before touching tweens and tokens.",
        "snippets": [
            'if type(p.numbers) ~= "table" then',
            "p.numbers = {}",
            "for _, slot in ipairs(p.numbers) do",
        ],
        "order": [
            ('if type(p.numbers) ~= "table" then', "for _, slot in ipairs(p.numbers) do"),
            ("p.numbers = {}", "for _, slot in ipairs(p.numbers) do"),
        ],
    },
    18: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function clearLook()",
        "end": "local function pickNow()",
        "title": "PickaxeJuiceClient.clearLook guards malformed slash slots and tween lists",
        "fault": "PickaxeJuiceClient.clearLook walked p.slash and each slash slot.tweens and slot.parts without checking they were tables, so a malformed slash list or slot errored the look reset.",
        "fix": "PickaxeJuiceClient.clearLook now replaces a non-table p.slash with an empty list, skips non-table slash slots and normalizes non-table tweens and parts lists before walking them.",
        "snippets": [
            'if type(p.slash) ~= "table" then',
            "p.slash = {}",
            "for _, slot in ipairs(p.slash or {}) do",
            'if type(slot.tweens) ~= "table" then',
            "slot.tweens = {}",
            'if type(slot.parts) ~= "table" then',
            "slot.parts = {}",
        ],
        "order": [
            ('if type(p.slash) ~= "table" then', "for _, slot in ipairs(p.slash or {}) do"),
            ('if type(slot.tweens) ~= "table" then', "for _, tween in ipairs(slot.tweens) do"),
            ('if type(slot.parts) ~= "table" then', "for _, arc in ipairs(slot.parts) do"),
        ],
    },
    19: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function floatNumber(at: Vector3, points: number, critical: boolean)",
        "end": "task.delay(numberSeconds + 0.1, function()",
        "title": "PickaxeJuiceClient.floatNumber requires an Instance billboard",
        "fault": "PickaxeJuiceClient.floatNumber cleared a malformed billboard to nil but then wrote slot.billboard.Enabled unconditionally, so a missing billboard errored the number popup.",
        "fix": "PickaxeJuiceClient.floatNumber now returns unless slot.billboard is an Instance before writing the billboard or host.",
        "snippets": [
            'if typeof(slot.billboard) ~= "Instance" then',
            "return",
            "slot.billboard.Enabled = true",
        ],
        "order": [
            ('if typeof(slot.billboard) ~= "Instance" then', "slot.billboard.Enabled = true"),
            ("local host, label = slot.part, slot.label", 'if typeof(slot.billboard) ~= "Instance" then'),
        ],
    },
    20: {
        "file": "client/PickaxeJuiceClient.luau",
        "map": "Client/PickaxeJuiceClient.luau",
        "start": "local function bindJuiceRemotes(folder)",
        "end": "ReplicatedStorage.ChildAdded:Connect",
        "title": "PickaxeJuiceClient.bindJuiceRemotes guards non-Instance remote children",
        "fault": "PickaxeJuiceClient.bindJuiceRemotes called IsA on the Impact and CorePop children from WaitForChild without checking they were Instances, so a non-Instance remote child errored the rebind.",
        "fix": "PickaxeJuiceClient.bindJuiceRemotes now clears a non-Instance Impact or CorePop child to nil before IsA.",
        "snippets": [
            'if impact ~= nil and typeof(impact) ~= "Instance" then',
            'if pop ~= nil and typeof(pop) ~= "Instance" then',
        ],
        "order": [
            ('if impact ~= nil and typeof(impact) ~= "Instance" then', 'if impact and impact:IsA("RemoteEvent") then'),
            ('if pop ~= nil and typeof(pop) ~= "Instance" then', 'if pop and pop:IsA("RemoteEvent") then'),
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
