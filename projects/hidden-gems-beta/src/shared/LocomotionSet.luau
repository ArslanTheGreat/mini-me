--!nonstrict
-- ReplicatedStorage/Shared/LocomotionSet
-- Pass 144: one locomotion style for the player, all R15, five clips: idle, walk, run, jump, fall.
--
-- WHICH SET, AND WHY
--   Roblox's own R15 defaults. The asset rule says look before you build, and the owner's list puts Roblox's
--   packs first. These ids ship inside every R15 character, they resolve for every experience, and there is no
--   upload, no retarget and no licence to chase: Roblox owns them, they are covered by the Roblox Terms of Use,
--   and they are used by id. Re-uploading them is not allowed and is not needed.
--   KayKit Character Animations and Quaternius Universal Animation Library are both CC0 and free, but every
--   clip is authored on their own rigs, so they need Blender retargeting onto R15 and a new animation upload.
--   The upload route already answers "0 keyframes" (see the pickaxe README), so that route is closed here too.
--
--   The five are the owner's states. Idle is the default R15 idle; walk, run, jump and fall are the same pack,
--   so a player sees one style, not five.
--
-- IDS (the default R15 pack, Roblox, Terms of Use, used by id):
--   idle 507766388, walk 507777826, run 507767714, jump 507765000, fall 507767968
--
-- PLAYBACK RATE
--   A clip is authored for one speed. If it plays at 1.0 while the character moves at walk 18, the planted
--   foot slides. Measured in Play on the player rig (5.41 studs tall, hip 2.00): one foot travels 2.89 studs
--   against the body in a walk and 2.85 in a run, so a walk loop (0.667 s) carries 5.78 studs and a run loop
--   (0.650 s) carries 5.70. At rate 1.0 the body covers 12.0 and 16.9 studs in the same loop: the feet slide.
--   The rate below is WalkSpeed / the clip's own ground speed, so the planted foot meets the ground:
--   walk 18 / (5.78 / 0.667) = 2.08, run 26 / (5.70 / 0.650) = 2.96.

local LocomotionSet = {}

LocomotionSet.NAME = "Roblox R15 default locomotion"
LocomotionSet.OWNER = "Roblox"
LocomotionSet.LICENCE = "Roblox Terms of Use; used by asset id, not re-uploaded"
LocomotionSet.SOURCE = "https://create.roblox.com/docs/animation/using"

LocomotionSet.IDS = {
	idle = 507766388,
	walk = 507777826,
	run = 507767714,
	jump = 507765000,
	fall = 507767968,
}

-- the five states the owner asked for, in the order the log prints them
LocomotionSet.ORDER = { "idle", "walk", "run", "jump", "fall" }

-- playback rate per clip, so the feet meet the ground at the speed the body moves
LocomotionSet.RATE = {
	idle = 1,
	walk = 2.08,
	run = 2.96,
	jump = 1,
	fall = 1,
}

-- the priority each clip plays at: the legs own Movement, the jump is an Action, the idle is the floor
LocomotionSet.PRIORITY = {
	idle = Enum.AnimationPriority.Idle,
	walk = Enum.AnimationPriority.Movement,
	run = Enum.AnimationPriority.Movement,
	jump = Enum.AnimationPriority.Action,
	fall = Enum.AnimationPriority.Movement,
}

LocomotionSet.LOOPED = {
	idle = true,
	walk = true,
	run = true,
	jump = false,
	fall = true,
}

return LocomotionSet
