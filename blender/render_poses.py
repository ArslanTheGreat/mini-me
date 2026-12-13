"""The render view of the pose tables: the same keys, in the bone axes this rig actually moves on.

`blender/poses.py` is the canonical table and stays in Roblox terms, because `tools/pose_to_rbxmx.py` converts it
into a KeyframeSequence and `scripts/test/test_pose_to_rbxmx.py` pins those numbers.

A look at a render found three places where the Roblox numbers do not read the same on the Blender rig, and this
file is those numbers measured, not guessed. Headless, pass 163:

  arms   the rig rests in a T-pose, arms out sideways, so the Roblox idle's (0, 0, ±8) leaves the arms out.
         An arm hangs down at rx -88; rz positive swings a hand forward.
  legs   rx negative swings a foot forward (the Roblox table's leg values have the other sign).
  torso  rx positive leans the chest forward (same as Roblox); rz positive turns the chest to the character's
         right, so the Roblox yaw values carry the other sign here.

Nothing else changed: the frames, the keys, the fps and the contact frame are the same as `poses.py`.
"""
D = dict

# plain stand, arms down at the sides: the owner's own words, and the one pose that must not read as a stance
IDLE = D(
    LowerTorso=(0, 0, 0), UpperTorso=(2, 0, 0), Head=(-2, 0, 0),
    LeftUpperArm=(-88, 0, 6), LeftLowerArm=(-4, 0, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(-88, 0, -6), RightLowerArm=(-4, 0, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(0, 0, 0), LeftLowerLeg=(0, 0, 0), LeftFoot=(0, 0, 0),
    RightUpperLeg=(0, 0, 0), RightLowerLeg=(0, 0, 0), RightFoot=(0, 0, 0),
)

WALK_A = D(  # left foot forward, right arm forward, 14 deg of lean
    LowerTorso=(14, 0, 0), UpperTorso=(6, 0, 6), Head=(-16, 0, -6),
    LeftUpperArm=(-70, 0, 22), LeftLowerArm=(-45, 0, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(-70, 0, -30), RightLowerArm=(-45, 0, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(-28, 0, 0), LeftLowerLeg=(18, 0, 0), LeftFoot=(-8, 0, 0),
    RightUpperLeg=(24, 0, 0), RightLowerLeg=(34, 0, 0), RightFoot=(6, 0, 0),
)

WALK_B = D(  # the other half of the step
    LowerTorso=(14, 0, 0), UpperTorso=(6, 0, -6), Head=(-16, 0, 6),
    LeftUpperArm=(-70, 0, -30), LeftLowerArm=(-45, 0, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(-70, 0, 22), RightLowerArm=(-45, 0, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(24, 0, 0), LeftLowerLeg=(34, 0, 0), LeftFoot=(6, 0, 0),
    RightUpperLeg=(-28, 0, 0), RightLowerLeg=(18, 0, 0), RightFoot=(-8, 0, 0),
)

# 20 frames at 30 fps, contact on frame 7 (0.2333 s)
SWING_KEYS = {
    0:  IDLE,
    4:  D(  # chamber: the pick cocked up and behind the right shoulder
        LowerTorso=(0, 0, -14), UpperTorso=(-6, 0, -8), Head=(6, 0, 8),
        LeftUpperArm=(-60, 0, 30), LeftLowerArm=(-35, 0, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(105, 0, -25), RightLowerArm=(-70, 0, 0), RightHand=(-15, 0, 0),
        LeftUpperLeg=(-6, 0, 0), LeftLowerLeg=(8, 0, 0), LeftFoot=(0, 0, 0),
        RightUpperLeg=(6, 0, 0), RightLowerLeg=(10, 0, 0), RightFoot=(0, 0, 0)),
    7:  D(  # contact: arm down and forward, chest turned through the blow
        LowerTorso=(16, 0, 10), UpperTorso=(10, 0, 6), Head=(-20, 0, -8),
        LeftUpperArm=(-100, 0, -10), LeftLowerArm=(-50, 0, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(-35, 0, 30), RightLowerArm=(-20, 0, 0), RightHand=(10, 0, 0),
        LeftUpperLeg=(-14, 0, 0), LeftLowerLeg=(20, 0, 0), LeftFoot=(-6, 0, 0),
        RightUpperLeg=(10, 0, 0), RightLowerLeg=(16, 0, 0), RightFoot=(0, 0, 0)),
    12: D(  # follow through: the arm swings low across the body
        LowerTorso=(22, 0, 14), UpperTorso=(12, 0, 8), Head=(-26, 0, -10),
        LeftUpperArm=(-110, 0, -20), LeftLowerArm=(-60, 0, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(-60, 0, 38), RightLowerArm=(-34, 0, 0), RightHand=(16, 0, 0),
        LeftUpperLeg=(-16, 0, 0), LeftLowerLeg=(26, 0, 0), LeftFoot=(-8, 0, 0),
        RightUpperLeg=(12, 0, 0), RightLowerLeg=(20, 0, 0), RightFoot=(0, 0, 0)),
    20: IDLE,
}
