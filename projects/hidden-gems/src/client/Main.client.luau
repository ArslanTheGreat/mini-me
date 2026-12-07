--!strict
-- Client entry point. Presentation only: the server decides every reward.

local Players = game:GetService("Players")

local player = Players.LocalPlayer

print("[client] ready for " .. player.Name)
