local RunService = game:GetService("RunService")
local ch = game.Players.LocalPlayer.Character
local upper = ch.RightUpperArm
local hand = ch.RightHand
local torso = ch.UpperTorso
local joint = upper.RightShoulder
local base = joint.Transform
local function y()
	return torso.CFrame:PointToObjectSpace(hand.Position).Y
end
local y0 = y()
local lo, hi = 9, -9
local r = RunService.RenderStepped:Connect(function()
	local v = y()
	lo = math.min(lo, v)
	hi = math.max(hi, v)
end)
task.wait(0.5)
local idlLo, idlHi = lo, hi
local w
local function run(label, signal, bend)
	lo, hi = 9, -9
	w = signal:Connect(function()
		joint.Transform = bend and joint.Transform * CFrame.Angles(math.rad(-40), 0, 0) or base * CFrame.Angles(math.rad(-70), 0, 0)
	end)
	task.wait(0.7)
	w:Disconnect()
	return string.format("%s y=%.3f..%.3f", label, lo, hi)
end
local out = { string.format("rest y=%.3f idle window %.3f..%.3f", y0, idlLo, idlHi) }
table.insert(out, run("PreSim", RunService.PreSimulation, false))
joint.Transform = base
table.insert(out, run("Heartbeat", RunService.Heartbeat, false))
joint.Transform = base
table.insert(out, run("RenderStepped", RunService.RenderStepped, false))
joint.Transform = base
r:Disconnect()
return table.concat(out, "\n")
