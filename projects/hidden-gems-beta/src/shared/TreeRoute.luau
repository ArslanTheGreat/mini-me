--!nonstrict
-- ReplicatedStorage/Shared/TreeRoute
-- Pass 62: the six stops of the Great Tree route, shared so the builder and the find spots agree.

local TreeRoute = {}

TreeRoute.stops = {
	{ id = "orla", name = "first deck", pos = Vector3.new(4124, 23.0, 786) },
	{ id = "brannoc", name = "rope bridge", pos = Vector3.new(4132.5, 23.0, 786) },
	{ id = "ode", name = "second deck", pos = Vector3.new(4140.5, 23.0, 786) },
	{ id = "sera", name = "bough landing", pos = Vector3.new(4160, 33.8, 786) },
	{ id = "dora", name = "trunk hollow", pos = Vector3.new(4160, 33.8, 776) },
	{ id = "ede", name = "lookout", pos = Vector3.new(4160, 40.4, 762) },
}

function TreeRoute.byId(id)
	if type(id) ~= "string" then
		return nil
	end
	for _, s in ipairs(TreeRoute.stops) do
		if type(s) == "table" and s.id == id then
			return s
		end
	end
	return nil
end

return TreeRoute
