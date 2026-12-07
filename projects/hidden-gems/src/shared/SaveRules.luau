--!strict
-- Pure save policy, shared by the server and the headless tests.
-- A session whose save could not be read must never write: that would replace real
-- progress with a fresh state plus one session of play.

local SaveRules = {}

export type Decision = "save" | "skip_clean" | "skip_unreadable"

function SaveRules.decide(dirty: boolean, loadSucceeded: boolean): Decision
	if not loadSucceeded then
		return "skip_unreadable"
	end
	if not dirty then
		return "skip_clean"
	end
	return "save"
end

return SaveRules
