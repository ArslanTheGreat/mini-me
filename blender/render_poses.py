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

PASS 164
  Every hand and foot target below was solved against the rig, not typed by eye: a search over the shoulder's
  rx and rz and the elbow's rx, scored on the hand tip's world position. The numbers that came out are in the
  refinement table in `docs/BLENDER-ANIMATIONS.md`. Nothing else changed: the frames, the keys, the fps and the
  contact frame are the same as `poses.py`.
"""
D = dict

# plain stand, arms down at the sides: the owner's own words, and the one pose that must not read as a stance.
# Measured after the render: hands at (±0.39, 0.02, 0.00), feet at ±0.25, head tip level at z 2.00.
IDLE = D(
    LowerTorso=(0, 0, 0), UpperTorso=(2, 0, 0), Head=(-2, 0, 0),
    LeftUpperArm=(-88, 0, 6), LeftLowerArm=(-4, 0, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(-88, 0, -6), RightLowerArm=(-4, 0, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(0, 0, 0), LeftLowerLeg=(0, 0, 0), LeftFoot=(0, 0, 0),
    RightUpperLeg=(0, 0, 0), RightLowerLeg=(0, 0, 0), RightFoot=(0, 0, 0),
)

# A walk step: short step, both feet on the ground, elbows near 90 with the forearms forward, head over the hips.
# Solved hand targets (0.25, -0.40, 0.58) forward and (0.31, +0.25, 0.52) back; feet (0.25, -0.45, -1.93) and
# (-0.25, +0.44, -1.95).
WALK_A = D(  # left foot forward, right arm forward
    LowerTorso=(7, 0, 6), UpperTorso=(2, 0, 2), Head=(-6, 0, -6),
    LeftUpperArm=(-50, 0, 70), LeftLowerArm=(-100, 0, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(-40, 0, 70), RightLowerArm=(-100, 0, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(-30, 0, 0), LeftLowerLeg=(30, 0, 0), LeftFoot=(0, 0, 0),
    RightUpperLeg=(0, 0, 0), RightLowerLeg=(25, 0, 0), RightFoot=(0, 0, 0),
)

WALK_B = D(  # the other half of the step
    LowerTorso=(7, 0, -6), UpperTorso=(2, 0, -2), Head=(-6, 0, 6),
    LeftUpperArm=(-40, 0, -70), LeftLowerArm=(-100, 0, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(-50, 0, -70), RightLowerArm=(-100, 0, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(0, 0, 0), LeftLowerLeg=(25, 0, 0), LeftFoot=(0, 0, 0),
    RightUpperLeg=(-30, 0, 0), RightLowerLeg=(30, 0, 0), RightFoot=(0, 0, 0),
)

# A stance on a stair step, for the foot check only: one knee up on the step, the other leg straight, torso upright.
STAIRS = D(
    LowerTorso=(2, 0, 0), UpperTorso=(2, 0, 0), Head=(-2, 0, 0),
    LeftUpperArm=(-80, 0, 4), LeftLowerArm=(-8, 0, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(-80, 0, -4), RightLowerArm=(-8, 0, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(-55, 0, 0), LeftLowerLeg=(65, 0, 0), LeftFoot=(0, 0, 0),
    RightUpperLeg=(2, 0, 0), RightLowerLeg=(4, 0, 0), RightFoot=(0, 0, 0),
)

# 20 frames at 30 fps, contact on frame 7 (0.2333 s)
SWING_KEYS = {
    0:  IDLE,
    4:  D(  # chamber: the pick cocked up and behind the right shoulder. Hand solved at (-0.49, +0.50, +2.38).
        LowerTorso=(0, 0, -14), UpperTorso=(-6, 0, -8), Head=(6, 0, 8),
        LeftUpperArm=(-60, 0, 30), LeftLowerArm=(-35, 0, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(120, 0, -80), RightLowerArm=(-90, 0, 0), RightHand=(-15, 0, 0),
        LeftUpperLeg=(-6, 0, 0), LeftLowerLeg=(8, 0, 0), LeftFoot=(0, 0, 0),
        RightUpperLeg=(6, 0, 0), RightLowerLeg=(10, 0, 0), RightFoot=(0, 0, 0)),
    7:  D(  # contact: the blade low and forward. Hand solved at (-0.28, -0.66, +0.22).
        LowerTorso=(16, 0, 10), UpperTorso=(10, 0, 6), Head=(-20, 0, -8),
        LeftUpperArm=(-100, 0, -10), LeftLowerArm=(-50, 0, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(-100, 0, -80), RightLowerArm=(-30, 0, 0), RightHand=(10, 0, 0),
        LeftUpperLeg=(-14, 0, 0), LeftLowerLeg=(20, 0, 0), LeftFoot=(-6, 0, 0),
        RightUpperLeg=(10, 0, 0), RightLowerLeg=(16, 0, 0), RightFoot=(0, 0, 0)),
    12: D(  # follow through: the arm passes low across the body. Hand solved at (+0.02, -0.35, +0.13).
        LowerTorso=(14, 0, 14), UpperTorso=(8, 0, 8), Head=(-18, 0, -10),
        LeftUpperArm=(-110, 0, -20), LeftLowerArm=(-60, 0, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(-100, 0, -40), RightLowerArm=(-20, 0, 0), RightHand=(16, 0, 0),
        LeftUpperLeg=(-16, 0, 0), LeftLowerLeg=(26, 0, 0), LeftFoot=(-8, 0, 0),
        RightUpperLeg=(12, 0, 0), RightLowerLeg=(20, 0, 0), RightFoot=(0, 0, 0)),
    20: IDLE,
}
