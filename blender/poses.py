"""Pose tables for Hidden Gems, matched to Master's clip frames.

Every pose is a dict: bone -> (rx, ry, rz) in degrees, applied as an XYZ euler.
The numbers come from the clip frames (clips/sheets), not from imagination:
  idle  : arms down at the sides, elbows nearly straight, no lean, feet together (8865 at 0.2 s)
  walk  : ~14 deg forward lean, knees bent, elbows bent ~55 deg, torso turned into the step (8865 at 6.5 s)
  swing : wind up over the right shoulder, strike down and forward, follow low (8860)
"""
D = dict

IDLE = D(
    LowerTorso=(0, 0, 0), UpperTorso=(2, 0, 0), Head=(-2, 0, 0),
    LeftUpperArm=(0, 0, 8), LeftLowerArm=(0, -8, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(0, 0, -8), RightLowerArm=(0, 8, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(0, 0, 0), LeftLowerLeg=(0, 0, 0), LeftFoot=(0, 0, 0),
    RightUpperLeg=(0, 0, 0), RightLowerLeg=(0, 0, 0), RightFoot=(0, 0, 0),
)

WALK_A = D(  # left foot forward, right arm forward
    LowerTorso=(14, 0, 0), UpperTorso=(6, -6, 0), Head=(-16, 6, 0),
    LeftUpperArm=(45, 0, 10), LeftLowerArm=(0, -55, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(-50, 0, -10), RightLowerArm=(0, 55, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(-28, 0, 0), LeftLowerLeg=(18, 0, 0), LeftFoot=(-8, 0, 0),
    RightUpperLeg=(24, 0, 0), RightLowerLeg=(34, 0, 0), RightFoot=(6, 0, 0),
)

WALK_B = D(  # the other half of the step
    LowerTorso=(14, 0, 0), UpperTorso=(6, 6, 0), Head=(-16, -6, 0),
    LeftUpperArm=(-50, 0, 10), LeftLowerArm=(0, -55, 0), LeftHand=(0, 0, 0),
    RightUpperArm=(45, 0, -10), RightLowerArm=(0, 55, 0), RightHand=(0, 0, 0),
    LeftUpperLeg=(24, 0, 0), LeftLowerLeg=(34, 0, 0), LeftFoot=(6, 0, 0),
    RightUpperLeg=(-28, 0, 0), RightLowerLeg=(18, 0, 0), RightFoot=(-8, 0, 0),
)

# The swing: 20 frames at 30 fps, contact on frame 7 (Master's spec).
SWING_KEYS = {
    0:  IDLE,
    4:  D(  # chamber: pick cocked up and behind the right shoulder
        LowerTorso=(0, -18, 0), UpperTorso=(-6, -10, 0), Head=(6, 10, 0),
        LeftUpperArm=(10, 0, 20), LeftLowerArm=(0, -35, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(-115, -20, -20), RightLowerArm=(0, 80, 0), RightHand=(-20, 0, 0),
        LeftUpperLeg=(-6, 0, 0), LeftLowerLeg=(8, 0, 0), LeftFoot=(0, 0, 0),
        RightUpperLeg=(6, 0, 0), RightLowerLeg=(10, 0, 0), RightFoot=(0, 0, 0)),
    7:  D(  # contact: arm down and forward, chest turned through the blow
        LowerTorso=(16, 12, 0), UpperTorso=(10, 8, 0), Head=(-20, -8, 0),
        LeftUpperArm=(-20, 0, 24), LeftLowerArm=(0, -50, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(35, 10, -6), RightLowerArm=(0, 20, 0), RightHand=(10, 0, 0),
        LeftUpperLeg=(-14, 0, 0), LeftLowerLeg=(20, 0, 0), LeftFoot=(-6, 0, 0),
        RightUpperLeg=(10, 0, 0), RightLowerLeg=(16, 0, 0), RightFoot=(0, 0, 0)),
    12: D(  # follow through: arm swings low across the body
        LowerTorso=(22, 16, 0), UpperTorso=(12, 10, 0), Head=(-26, -10, 0),
        LeftUpperArm=(-30, 0, 26), LeftLowerArm=(0, -60, 0), LeftHand=(0, 0, 0),
        RightUpperArm=(52, 16, -4), RightLowerArm=(0, 34, 0), RightHand=(16, 0, 0),
        LeftUpperLeg=(-16, 0, 0), LeftLowerLeg=(26, 0, 0), LeftFoot=(-8, 0, 0),
        RightUpperLeg=(12, 0, 0), RightLowerLeg=(20, 0, 0), RightFoot=(0, 0, 0)),
    20: IDLE,
}

# name -> (frames, keys, fps)
CLIPS = {
    "hg-swing": (20, SWING_KEYS, 30),
    "hg-idle": (60, {0: IDLE, 30: D(IDLE, UpperTorso=(3, 0, 0), Head=(-3, 0, 0)), 60: IDLE}, 30),
    "hg-walk": (24, {0: WALK_A, 12: WALK_B, 24: WALK_A}, 30),
}
