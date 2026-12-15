--!nocheck
-- scripts/test/move_pose_runner_selftest.luau
-- Pass 162: the runner's wiring, on fake characters, with no character in the place and no Play session.
--
-- How to run it, in one Studio call:
--   local report = dofile is not available; paste this file's body into a module that requires the runner:
--   Place a ModuleScript that returns the body below, or run the body with `MovePoseRunner` already required.
--   It prints one line per case and returns a one-line verdict.
--
-- A fake stands in for the parts and the signals the runner touches, so the four cases run without a rig:
--   withHumanoid  a character with a humanoid, a root and a waist gives a runner
--   noHumanoid    a character without one prints a refusal and gets no runner
--   death         a death disconnects every connection and leaves the list empty
--   respawn       a second attach for the same character binds nothing twice

-- The runner is handed in by the paste site, per the header above. It used to read
-- `local MovePoseRunner = MovePoseRunner`, a self-assignment that left the name nil, so the first case
-- indexed nothing and the whole self-test said nothing true. It is read once here, and a body that runs
-- with no runner says so by name instead of failing on the first index.
local MovePoseRunner = _G.HG_MovePoseRunner
assert(MovePoseRunner ~= nil,
	"move_pose_runner_selftest: set _G.HG_MovePoseRunner to the required MovePoseRunner before running this body")

local function newSignal()
	local s = { handlers = {}, count = 0 }
	function s:Connect(fn)
		table.insert(self.handlers, fn)
		self.count += 1
		local c = { stillConnected = true }
		function c:Disconnect()
			if c.stillConnected then
				c.stillConnected = false
				s.count -= 1
			end
		end
		return c
	end
	function s:Fire(...)
		for _, fn in ipairs(self.handlers) do
			fn(...)
		end
	end
	return s
end

local function newPart(name, children)
	local part = { Name = name, Parent = true, _children = children or {} }
	function part:FindFirstChild(childName)
		for _, c in ipairs(self._children) do
			if c.Name == childName then
				return c
			end
		end
		return nil
	end
	return part
end

local function newCharacter(name, withHumanoid)
	local char = { Name = name, Parent = true, AncestryChanged = newSignal(), _children = {}, _attrs = {} }
	function char:FindFirstChildOfClass(className)
		for _, c in ipairs(self._children) do
			if c.ClassName == className then
				return c
			end
		end
		return nil
	end
	function char:FindFirstChild(childName)
		for _, c in ipairs(self._children) do
			if c.Name == childName then
				return c
			end
		end
		return nil
	end
	function char:SetAttribute(key, value)
		self._attrs[key] = value
	end
	if withHumanoid then
		local humanoid = {
			Name = "Humanoid",
			ClassName = "Humanoid",
			Parent = char,
			Health = 100,
			MoveDirection = Vector3.zero,
			Died = newSignal(),
		}
		local root = { Name = "HumanoidRootPart", Parent = char, AssemblyLinearVelocity = Vector3.zero }
		local upper = newPart("UpperTorso", { newPart("Waist") })
		upper.Parent = char
		table.insert(char._children, humanoid)
		table.insert(char._children, root)
		table.insert(char._children, upper)
		char._humanoid = humanoid
	end
	return char
end

local cases, failed = {}, 0
local function check(name, ok, detail)
	table.insert(cases, string.format("%s=%s%s", name, if ok then "ok" else "FAIL", detail and (" (" .. detail .. ")") or ""))
	if not ok then
		failed += 1
	end
end

-- 1. a character with a humanoid gives a runner
local char = newCharacter("FakeRig", true)
local runner = MovePoseRunner.attach(char)
check("withHumanoid", runner ~= nil and MovePoseRunner.runners[char] == runner,
	runner and string.format("%d connections", #runner.connections) or "got nil")

-- 2. a character without a humanoid prints a refusal and gets no runner
local bare = newCharacter("FakeNoHumanoid", false)
local none = MovePoseRunner.attach(bare)
check("noHumanoid", none == nil and MovePoseRunner.runners[bare] == nil,
	MovePoseRunner.lastRefusal and MovePoseRunner.lastRefusal.reason or "no refusal recorded")

-- 3. a death disconnects every connection and leaves the runner off
local kept = runner.connections
char._humanoid.Died:Fire()
local allOff = true
for _, c in ipairs(kept) do
	if c.stillConnected then
		allOff = false
	end
end
check("death", MovePoseRunner.runners[char] == nil and allOff)
local afterDeath = #runner.connections

-- 4. a second attach for the same character binds nothing twice
local again = newCharacter("FakeRespawn", true)
local first = MovePoseRunner.attach(again)
local firstCount = #first.connections
local second = MovePoseRunner.attach(again)
check("respawn", first == second and #second.connections == firstCount,
	string.format("%d then %d connections", firstCount, #second.connections))

local verdict = string.format("%d of %d cases passed%s", #cases - failed, #cases,
	afterDeath == 0 and "" or ", the death left connections")
print("[Move] selftest: " .. table.concat(cases, " | "))
print("[Move] selftest verdict: " .. verdict)
return table.concat(cases, " | ") .. " || " .. verdict
