--!strict
-- Server entry point. The server owns all state: validate every remote payload here.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining")) :: any

local STARTING_POWER = 2

print(string.format(
	"[server] ready: level 1 mining power is %.1f",
	Mining.mining_power(STARTING_POWER, 1)
))
