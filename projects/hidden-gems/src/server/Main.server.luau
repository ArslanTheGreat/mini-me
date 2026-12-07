--!strict
-- Live-server entry point. Keeping startup in Boot.luau lets the Open Cloud Luau inspector
-- require and run the exact same path headlessly; this script only starts it in a real server.

require(script.Parent:WaitForChild("Boot"))
