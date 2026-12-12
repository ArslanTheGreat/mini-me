local folk = workspace:FindFirstChild("TownFolk")
local out = {}
for _, name in ipairs({ "Person_walker_one", "Person_walker_two" }) do
	local m = folk and folk:FindFirstChild(name)
	if m then
		local a = m:GetPivot().Position
		task.wait(2.5)
		local b = m:GetPivot().Position
		local h = m:FindFirstChildOfClass("Humanoid")
		out[#out + 1] = string.format("%s | from %.1f, %.1f, %.1f to %.1f, %.1f, %.1f | moved %.2f studs | state %s | playing %d tracks",
			name, a.X, a.Y, a.Z, b.X, b.Y, b.Z, (b - a).Magnitude, tostring(h and h:GetState()), (function()
				local n = 0
				local an = h and h:FindFirstChildOfClass("Animator")
				if an then for _, t in ipairs(an:GetPlayingAnimationTracks()) do n += 1 end end
				return n
			end)())
	else
		out[#out + 1] = name .. " : MISSING"
	end
end
return table.concat(out, "\n")
