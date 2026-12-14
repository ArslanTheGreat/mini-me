--!nonstrict
-- ReplicatedStorage/Shared/LocomotionSet
-- Pass 154: one locomotion style for the player, all R15, five clips: idle, walk, run, jump, fall.
--
-- WHICH SET, AND WHY
--   Roblox's own Ninja Animation Package (bundle 75). Pass 144 used Roblox's stock R15 defaults, which are
--   the clips every character already plays, so the run looked like the old run. The asset rule says look
--   before you build: the Ninja pack is Roblox's own, free to use by asset id (no re-upload), and its run
--   reads as a fast, light sprint - low torso, arms trailing, long stride - where the default run uprights
--   the body and pumps the arms.
--   The other official R15 packs were measured the same way and refused: Mage and Vampire keep the feet
--   almost still (stride 0.09 to 0.24 studs, they float), Werewolf lopes, Knight is heavy, Stylish and
--   Superhero read as a confident jog, not a sprint.
--
--   The ids are the ones the Roblox docs list for the pack (create.roblox.com/docs/animation/using):
--     idle 656117400, walk 656121766, run 656118852, jump 656117878, fall 656115606
--
-- PLAYBACK RATE
--   A clip is authored for one speed. If it plays at 1.0 while the character moves at walk 18, the planted
--   foot slides. Measured in Play on the player rig (13 Dec 2026, pass 154), the way pass 144 did: the foot's
--   travel against the body over one loop, so the loop carries twice that.
--     walk clip 0.625 s, one foot travels 1.46 studs (1.34 left, 1.56 right), so a loop carries 2.92 studs
--       and the clip's own ground speed is 2.92 / 0.625 = 4.67 studs/s -> rate 18 / 4.67 = 3.85
--     run clip 0.625 s, one foot travels 2.65 studs (2.69 left, 2.61 right), so a loop carries 5.30 studs
--       and the clip's own ground speed is 5.30 / 0.625 = 8.48 studs/s -> rate 26 / 8.48 = 3.07
--   The run rate is inside a tenth of the stock run's 2.96, so the cadence the owner already had stays;
--   what changes is the pose the limbs make. The walk's shorter step needs a faster cadence to keep the feet
--   planted, which is why its rate is higher than the stock walk's 2.08.
--
--   Drift is measured the same way as pass 144: the body distance per loop divided by the clip's loop length,
--   against the clip's own 2.92 and 5.30 studs. It must stay under 2%.

local LocomotionSet = {}

LocomotionSet.NAME = "Roblox R15 Ninja locomotion"
LocomotionSet.OWNER = "Roblox"
LocomotionSet.LICENCE = "Roblox Terms of Use; used by asset id, not re-uploaded"
LocomotionSet.SOURCE = "https://create.roblox.com/docs/animation/using (Ninja Animation Package, bundle 75)"

LocomotionSet.IDS = {
	-- PASS 173: the Ninja pack's idle (656117400) is a combat-ready stance: knees bent, arms up and forward.
	-- The owner read it as "always in a running pose even at rest". The stock R15 idle is the relaxed stand he
	-- asked for: arms down, body straight, feet flat.
	idle = 507766388,
	-- PASS 174: the Ninja pack's walk and run are a low-torso sprint with the arms trailing behind the body.
	-- Playing that at rate 3.07 is the 60 degree dive the owner saw in captures/p173/run-1.jpg: the pitch is in
	-- the CLIP, not in the pose (the Waist read X -6.2 Y 8.1 Z 1.0 while the dive was on screen). The stock R15
	-- clips are the upright run the stride sheet shows: body vertical, a small lean, elbows bent, arms crossing
	-- the leg line. They are authored at 16 studs/s, so the rate is the speed over 16.
	-- PASS 189: OUR OWN WALK. `art/blender/HG_walk.rbxmx` is the Blender walk translated to a
	-- `KeyframeSequence` (24 frames at 30 fps, 8 keys, loop closed) and uploaded through Open Cloud with
	-- `--asset-type Animation --content-type model/x-rbxm`. The stock clip it replaces is 507777826.
	walk = 136400383016824,
	run = 507767714,
	jump = 507765000,
	fall = 507767968,
}

-- PASS 189: A CLIP THAT LOADS WITH ZERO LENGTH IS NOT A CLIP. Our own walk was uploaded through Open Cloud
-- (`art/blender/HG_walk.rbxmx`, asset 136400383016824, Approved) and the engine loads it with Length 0.000,
-- while the stock walk loads 0.667. The same fault hit the pickaxe swing on four uploads (see ASSET-IDS.md).
-- So a state may name a fallback: if the uploaded clip has no length, the fallback plays and the walk still
-- exists. Remove a row here once its own clip loads with a real length.
LocomotionSet.FALLBACK = {
	walk = 507777826,
}

-- the five states the owner asked for, in the order the log prints them
LocomotionSet.ORDER = { "idle", "walk", "run", "jump", "fall" }

-- playback rate per clip, so the feet meet the ground at the speed the body moves
LocomotionSet.RATE = {
	idle = 1,
	walk = 1.125, -- 18 / 16, the speed the stock clips are authored at
	run = 1.625, -- 26 / 16
	jump = 1,
	fall = 1,
}

-- the clip's own ground speed in studs a second, measured, so a later pass can recheck the rates
LocomotionSet.GROUND_SPEED = {
	idle = 0,
	walk = 4.67,
	run = 8.48,
	jump = 0,
	fall = 0,
}

-- the distance one loop of the clip carries at rate 1.0, measured
LocomotionSet.LOOP_STUDS = {
	walk = 2.92,
	run = 5.30,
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
