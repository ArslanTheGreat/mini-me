-- Unit tests for the adopt-only Nodes module. Run: ../../.tools/luau tests/nodes.spec.luau
-- The Luau CLI has no `workspace` and sandboxes each module, so the spec passes a fake root to
-- `Nodes.build(root)`. The fake folder counts every Destroy call, so the spec can prove none happens.

local Nodes = require("../src/server/Nodes")

local passed, failed = 0, 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		passed += 1
		print(string.format("ok   %s", name))
	else
		failed += 1
		print(string.format("FAIL %s %s", name, detail or ""))
	end
end

local destroyed = 0
local folder = { Name = "BETA_Nodes", children = { { Name = "a" }, { Name = "b" }, { Name = "c" } } }
function folder:GetChildren()
	return self.children
end
function folder:Destroy()
	destroyed += 1
	self.children = {}
end

local root = {
	FindFirstChild = function(_, name)
		return if name == "BETA_Nodes" then folder else nil
	end,
}

-- 1. an existing folder with 3 children: all 3 come back, in order, unchanged
local children, count = Nodes.build(root)
check("build returns 3 children", #children == 3, "got " .. tostring(#children))
check("build returns the count as the second value", count == 3, "got " .. tostring(count))
check("the children are the folder's own", children[1] == folder.children[1] and children[3] == folder.children[3])
check("nothing was destroyed", destroyed == 0, "destroy calls: " .. tostring(destroyed))
check("the folder still has its 3 children", #folder:GetChildren() == 3)

-- 2. no folder: an empty list, a count of 0, and still nothing created or destroyed
local emptyRoot = { FindFirstChild = function() return nil end }
local none, zero = Nodes.build(emptyRoot)
check("no folder gives an empty list", type(none) == "table" and #none == 0)
check("no folder gives a count of 0", zero == 0, "got " .. tostring(zero))
check("no folder, nothing destroyed", destroyed == 0, "destroy calls: " .. tostring(destroyed))

print(string.format("nodes spec: %d passed, %d failed", passed, failed))
if failed > 0 then
	error("nodes spec failed")
end
