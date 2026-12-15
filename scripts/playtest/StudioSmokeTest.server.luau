--!strict
--[[
    StudioSmokeTest.server.luau

    Runs inside Roblox Studio to prove a built place loads and its core loop anchors exist,
    then asks for screenshots. Two contexts:

      * run-in-roblox (headless): the script runs at plugin security in edit mode, so there is
        no player character. It performs structural checks, optionally starts the simulation
        with RunService:Run(), and takes screenshots. Walking a route is skipped.
      * Play mode (operator pressed Play): a real player exists, so the script walks the
        tagged checkpoints with Humanoid:MoveTo and checks arrival.

    The PowerShell wrapper records the Studio window separately. This script's verdict is the
    LEAD_SMOKE_RESULT line, which run_playtest.ps1 parses; run-in-roblox itself exits 0 even
    when checks fail, because failed checks are logged rather than thrown.

    API notes (verified against Roblox docs, not run here):
      * RunService:Run(), Pause(), IsRunning(), IsEdit() — PluginSecurity, Studio only.
      * CaptureService:CaptureScreenshot(callback) — Studio only, capability "Capture";
        guarded with pcall because the capability can be absent in a given context.
      * TakeScreenshotCaptureAsync is newer; used only if present.
]]

local RunService = game:GetService("RunService")
local Players = game:GetService("Players")
local CollectionService = game:GetService("CollectionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local CaptureService = game:GetService("CaptureService")

local CHECKPOINT_TAG = "Checkpoint"
local INTERACTABLE_TAGS = { "Interactable", "MineTrigger" }
local STOP_DISTANCE_STUDS = 6
local MOVE_TIMEOUT_SECONDS = 20
local LOAD_TIMEOUT_SECONDS = 30
local START_SIMULATION = true

type Check = { name: string, ok: boolean, detail: string }

local checks: { Check } = {}
local skipped: { string } = {}
local shots: { string } = {}

local function timestamp(): string
    return string.format("%.3f", os.clock())
end

local function log(message: string)
    print(string.format("[%s] %s", timestamp(), message))
end

local function record(name: string, ok: boolean, detail: string)
    table.insert(checks, { name = name, ok = ok, detail = detail })
    local status = if ok then "PASS" else "FAIL"
    log(string.format("%s %s — %s", status, name, detail))
end

local function skip(name: string, reason: string)
    table.insert(skipped, name)
    log(string.format("SKIP %s — %s", name, reason))
end

local function waitFor(predicate: () -> boolean, timeoutSeconds: number): boolean
    local elapsed = 0
    while elapsed < timeoutSeconds do
        local ok, value = pcall(predicate)
        if ok and value then
            return true
        end
        task.wait(0.25)
        elapsed += 0.25
    end
    return false
end

local function orderedCheckpoints(): { Instance }
    local tagged = CollectionService:GetTagged(CHECKPOINT_TAG)
    local list: { Instance } = {}
    for _, instance in ipairs(tagged) do
        if instance:IsA("BasePart") then
            table.insert(list, instance)
        end
    end
    local function orderOf(instance: Instance): number
        local raw: any = instance:GetAttribute("Order")
        local value = tonumber(raw)
        if value == nil then
            return math.huge
        end
        return value
    end
    table.sort(list, function(a: Instance, b: Instance)
        return orderOf(a) < orderOf(b)
    end)
    return list
end

local function takeScreenshot(label: string)
    local service: any = CaptureService
    local ok = pcall(function()
        if typeof(service.TakeScreenshotCaptureAsync) == "function" then
            local capture = service:TakeScreenshotCaptureAsync()
            table.insert(shots, label .. ":" .. tostring(capture))
        else
            service:CaptureScreenshot(function(contentId: string)
                table.insert(shots, label .. ":" .. tostring(contentId))
                log(string.format("SHOT %s ready (%s)", label, tostring(contentId)))
            end)
        end
    end)
    if not ok then
        log(string.format("SHOT %s unavailable in this context; the screen recording still covers it", label))
    end
end

local function startSimulation()
    if not START_SIMULATION then
        skip("simulation start", "disabled by harness configuration")
        return
    end
    local ok, err = pcall(function()
        RunService:Run()
    end)
    if not ok then
        skip("simulation start", "RunService:Run rejected: " .. tostring(err))
        return
    end
    local running = waitFor(function()
        return RunService:IsRunning()
    end, 10)
    log(string.format("simulation running: %s", tostring(running)))
    if running then
        task.wait(2)
    end
end

local function walkCheckpoints(checkpoints: { Instance })
    -- luau-lsp types the first entry of GetPlayers() as Player, but an empty server returns nil. The
    -- annotation says what the check below actually tests, so the guard is not called a type error.
    local player = Players:GetPlayers()[1] :: Player?
    if player == nil then
        skip("player route", "no player: run-in-roblox runs in edit mode, so press Play for the walking pass")
        return
    end
    local character = player.Character
    if character == nil then
        waitFor(function()
            return player.Character ~= nil
        end, 10)
        character = player.Character
    end
    if character == nil then
        record("player character", false, "no character spawned within 10s")
        return
    end

    local humanoid = character:FindFirstChildOfClass("Humanoid")
    if humanoid == nil then
        record("player character", false, "character has no Humanoid")
        return
    end
    local rootInstance = character:FindFirstChild("HumanoidRootPart")
    if rootInstance == nil or not rootInstance:IsA("BasePart") then
        record("player character", false, "character has no HumanoidRootPart BasePart")
        return
    end
    local root: BasePart = rootInstance

    local reached = 0
    for index, checkpoint in ipairs(checkpoints) do
        if not checkpoint:IsA("BasePart") then
            continue
        end
        local target: BasePart = checkpoint
        humanoid:MoveTo(target.Position)
        local arrived = waitFor(function()
            return (root.Position - target.Position).Magnitude <= STOP_DISTANCE_STUDS
        end, MOVE_TIMEOUT_SECONDS)
        if arrived then
            reached += 1
            log(string.format("checkpoint %d reached", index))
            takeScreenshot(string.format("checkpoint-%d", index))
            task.wait(0.5)
        else
            log(
                string.format(
                    "checkpoint %d not reached within %ss",
                    index,
                    tostring(MOVE_TIMEOUT_SECONDS)
                )
            )
        end
    end
    record(
        "player route",
        reached == #checkpoints and #checkpoints > 0,
        string.format("%d/%d checkpoints reached", reached, #checkpoints)
    )
end

local function runChecks()
    local loaded = waitFor(function()
        return game:IsLoaded()
    end, LOAD_TIMEOUT_SECONDS)
    record("data model loaded", loaded, string.format("game:IsLoaded() within %ss", tostring(LOAD_TIMEOUT_SECONDS)))

    -- Players has no RespawnLocation property: the old fallback read a key that does not exist, so it
    -- always gave nil. A place with no SpawnLocation now reports no spawn, by name, below.
    local spawn: Instance? = workspace:FindFirstChildOfClass("SpawnLocation")
    local spawnName = "no SpawnLocation found"
    if spawn ~= nil then
        spawnName = tostring(spawn:GetFullName())
    end
    record("spawn location", spawn ~= nil, spawnName)

    local checkpoints = orderedCheckpoints()
    record(
        "checkpoints tagged",
        #checkpoints > 0,
        string.format("%d part(s) tagged %q in order", #checkpoints, CHECKPOINT_TAG)
    )

    local interactables = 0
    for _, tag in ipairs(INTERACTABLE_TAGS) do
        interactables += #CollectionService:GetTagged(tag)
    end
    log(string.format("INFO %d interactable part(s) across %s", interactables, table.concat(INTERACTABLE_TAGS, ", ")))

    local remotes = 0
    for _, descendant in ipairs(ReplicatedStorage:GetDescendants()) do
        if descendant:IsA("RemoteEvent") or descendant:IsA("RemoteFunction") then
            remotes += 1
        end
    end
    log(string.format("INFO %d remote(s) under ReplicatedStorage (server validators are checked by the Reviewer)", remotes))

    startSimulation()

    takeScreenshot("spawn")
    walkCheckpoints(checkpoints)
    takeScreenshot("end")
end

local finished = false

local function main()
    log("Studio smoke test starting")
    log(string.format("studio=%s running=%s edit=%s", tostring(RunService:IsStudio()), tostring(RunService:IsRunning()), tostring(RunService:IsEdit())))
    runChecks()
    finished = true

    local passed = 0
    for _, check in ipairs(checks) do
        if check.ok then
            passed += 1
        end
    end

    log(string.format("screenshots requested: %d", #shots))
    log(string.format("%d/%d checks passed, %d skipped", passed, #checks, #skipped))
    for _, name in ipairs(skipped) do
        log("skipped: " .. name)
    end
    if passed == #checks and #checks > 0 then
        print("LEAD_SMOKE_SUMMARY: all checks passed")
        print("LEAD_SMOKE_RESULT: PASS")
    else
        print("LEAD_SMOKE_SUMMARY: one or more checks failed")
        print("LEAD_SMOKE_RESULT: FAIL")
    end
end

local ok, err = pcall(function() return main() end)
if not ok then
    print("LEAD_SMOKE_ERROR: " .. tostring(err))
    if not finished then
        print("LEAD_SMOKE_SUMMARY: harness aborted")
        print("LEAD_SMOKE_RESULT: FAIL")
    end
end
