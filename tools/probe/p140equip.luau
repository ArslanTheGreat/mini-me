local Players = game:GetService("Players")
local pl = Players:GetPlayers()[1]
local Server = game:GetService("ServerScriptService"):FindFirstChild("BetaServer")
local ToolOwn = Server and require(Server.ToolOwn)
if not ToolOwn then return "no ToolOwn" end
local ok, err = pcall(ToolOwn.equip, pl, "pickaxe")
task.wait(1.0)
local tools = {}
for _, t in ipairs(pl.Character:GetChildren()) do if t:IsA("Tool") then table.insert(tools, t.Name) end end
return string.format("equip ok=%s err=%s tools=%s", tostring(ok), tostring(err), table.concat(tools, ","))
