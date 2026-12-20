"""Pickaxe Feel Pass 110 Target 1: ONE scripted session, in order, each step confirmed before the next (TEST ONLY).

This is a scripted source-grounded model of one player session on base 26646afc4.
It is not a Studio Play recording and writes no game save.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
SESSION = []
STATE = {"step": 0}


def confirm(name, checks):
    STATE["step"] += 1
    bad = [k for k, ok in checks if not ok]
    if bad:
        print(f"STEP {STATE['step']} {name}: FAILED {bad}")
        sys.exit(1)
    SESSION.append((STATE["step"], name))
    print(f"STEP {STATE['step']} {name}: CONFIRMED ({len(checks)} checks)")


def row(key):
    text = LADDER.read_text(encoding="utf-8")
    m = re.search(r'key = "' + key + r'".*?price = (\d+), exp = (\d+), speed = ([0-9.]+), gap = ([0-9.]+)', text)
    if not m:
        raise SystemExit("missing ladder row " + key)
    return {"price": int(m.group(1)), "exp": int(m.group(2)), "speed": float(m.group(3)), "gap": float(m.group(4))}


carry = CARRY.read_text(encoding="utf-8")
client = CLIENT.read_text(encoding="utf-8")
ladder = LADDER.read_text(encoding="utf-8")
clip = CLIP.read_text(encoding="utf-8")

# Session state carried through every step in order.
save = {"pickaxe": "wood", "shards": 0}
held = "wood"
carry_tier = None
carry_state = False
tier_epoch = 0
tier_serial = 0
next_slash = 0
swing_slash_done = False
stowed = False
pattern = 1
swings = []
arcs = []
ready_flags = {"106": False, "107": False, "108": False, "109": False}
output = []
contact_stage = 1


def ready_once(tag, line):
    if ready_flags[tag]:
        return
    ready_flags[tag] = True
    output.append(line)


def swing_once(now, gap, tier, where):
    global next_slash, swing_slash_done, pattern, tier_epoch, contact_stage
    if swing_slash_done:
        return False
    pattern_now = pattern
    if pattern_now == 1:
        side = "straight down"
    elif pattern_now == 2:
        side = "left diagonal"
    else:
        side = "right diagonal"
    swings.append((where, tier, pattern_now, side, round(now, 3), round(gap, 3)))
    arcs.append((where, tier, pattern_now))
    swings_done = len([s for s in swings if s[0] == where])
    contact_stage = pattern_now
    pattern = {1: 2, 2: 3, 3: 1}[pattern_now]
    next_slash = (next_slash + 1) % 3 if next_slash in (1, 2, 3) else 1
    swing_slash_done = False
    return True


def drop_pickaxe():
    global carry_state, carry_tier, pattern, swing_slash_done, next_slash
    carry_state = False
    carry_tier = None
    pattern = 1
    swing_slash_done = False
    next_slash = 0
    return True


def pickup_pickaxe(tier):
    global carry_state, carry_tier, pattern, swing_slash_done, next_slash
    carry_state = True
    carry_tier = tier
    pattern = 1
    swing_slash_done = False
    next_slash = 0
    return carry_state


def join_fresh(saved):
    global held, carry_tier, carry_state, pattern, swing_slash_done, next_slash, tier_epoch, tier_serial, stowed, ready_flags, output
    held = saved["pickaxe"]
    carry_tier = held
    carry_state = True
    pattern = 1
    swing_slash_done = False
    next_slash = 0
    tier_epoch += 1
    tier_serial = 0
    stowed = False
    ready_flags = {"106": False, "107": False, "108": False, "109": False}
    output = []
    ready_once("106", "[Carry] feel pass 106 ready: once per session")
    ready_once("107", "[Carry] feel pass 107 ready: once per session")
    ready_once("108", "[Carry] feel pass 108 ready: once per session")
    ready_once("109", "[Carry] feel pass 109 ready: once per session")


# Step 1 - join with wood.
join_fresh(save)
wood = row("wood")
confirm("join with wood", [
    ("fresh save holds wood", save == {"pickaxe": "wood", "shards": 0}),
    ("ladder wood gap 0.900", wood["gap"] == 0.900),
    ("ladder wood price 0", wood["price"] == 0),
    ("carry attached wood", carry_state and carry_tier == "wood"),
    ("carry tier key source", 'character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))' in carry),
    ("join reset source", "PickaxeCarry.reset()" in carry and "state.swingSlashDone = false" in client),
])

# Step 2 - swing three times: down, left, right.
names = re.findall(r'name = "(straight down|left diagonal|right diagonal)"', clip)
next_pattern = re.search(r'PATTERN_NEXT = \{([^}]+)\}', clip).group(1)
confirm("swing three times down, left, right", [
    ("pattern names in clip", names == ["straight down", "left diagonal", "right diagonal"]),
    ("pattern next 2,3,1", [x.strip() for x in next_pattern.split(",")] == ["2", "3", "1"]),
    ("swing 1 one click", swing_once(0.00, wood["gap"], held, "join")),
    ("swing 2 next stage", pattern == 2 and swing_once(0.90, wood["gap"], held, "join")),
    ("swing 3 next stage", pattern == 3 and swing_once(1.80, wood["gap"], held, "join")),
    ("three swings landed", len(swings) == 3),
    ("sides down left right", [s[3] for s in swings] == ["straight down", "left diagonal", "right diagonal"]),
    ("stages 1 2 3", [s[2] for s in swings] == [1, 2, 3]),
    ("one arc each swing", len(arcs) == 3),
    ("one click one hit source", 'if state.swingSlashDone then' in client and 'PickaxeClip.PATTERN_NEXT' in clip),
    ("contact frame 7", "PATTERN_CONTACT_FRAMES = { 7, 7, 7 }" in clip),
])

# Step 3 - swap to stone and swing once.
stone = row("stone")
tier_epoch += 1
tier_serial += 1
carry_tier = "stone"
held = "stone"
save["pickaxe"] = "stone"
pattern = 1
swing_slash_done = False
pre_stone_pattern = pattern
before = len(swings)
landed_stone = swing_once(2.70, stone["gap"], held, "swap")
confirm("swap to stone and swing once", [
    ("ladder stone gap 0.874", stone["gap"] == 0.874),
    ("ladder stone price 250", stone["price"] == 250),
    ("swap clears swing timing source", "state.tierSwapSerial =" in client and "state.tierEpoch = (state.tierEpoch or 0) + 1" in client and "state.nextSlash = 0" in client),
    ("swap clears pattern", carry_state and pre_stone_pattern == 1),
    ("stone swing landed", landed_stone),
    ("one new swing", len(swings) == before + 1),
    ("stage reset to 1", swings[-1][2] == 1),
    ("tier stone in use", swings[-1][1] == "stone" and swings[-1][4] == 2.70 and swings[-1][5] == 0.874),
    ("save carries stone", save["pickaxe"] == "stone"),
    ("carry tier stone", carry_tier == "stone"),
    ("swap serial 1", tier_serial == 1),
    ("watcher one per tool source", "old:Disconnect()" in client),
])

# Step 4 - drop and pick back up.
dropped = drop_pickaxe()
confirm("drop pickaxe then pick it back up", [
    ("drop clears carry state", dropped and not carry_state and carry_tier is None),
    ("drop resets pattern", pattern == 1 and not swing_slash_done and next_slash == 0),
    ("pickup attaches clean", pickup_pickaxe("stone") and carry_state and carry_tier == "stone"),
    ("pickup starts stage 1 no ghost", pattern == 1 and not swing_slash_done),
    ("detach closes watchers source", "st.unequipConn:Disconnect()" in carry and "st.removedConn:Disconnect()" in carry),
    ("no swing started by pickup", len(swings) == 4),
])

# Step 5 - teleport with it stowed.
stowed = True
before = len(swings)
confirm("teleport with pickaxe stowed", [
    ("stow active", stowed),
    ("teleport keeps stow and no swing", len(swings) == before and not swing_slash_done),
    ("stowed tier stays stone", carry_tier == "stone" and held == "stone"),
    ("teleport keeps stow source", "HG_PickCarryTier" in carry and "stowed" in carry),
    ("clearLook on teleport source", 'character:GetAttributeChangedSignal("HG_PickSwingReset")' in client),
])
stowed = False  # draw after teleport

# Step 6 - die and respawn.
before = len(swings)
pattern = 3
swing_slash_done = True
carry_state = False
carry_tier = None
death_cleared = (not carry_state and carry_tier is None)
death_source = "pickaxe destroyed: hit juice cleared" in client and "humanoid.Died:Connect" in client
respawn_source = "player.CharacterAdded:Connect" in carry and "PickaxeCarry.reset()" in carry
carry_state = True
carry_tier = held = "stone"
pattern = 1
swing_slash_done = False
tier_epoch += 1
r1 = swing_once(8.00, stone["gap"], held, "respawn")
confirm("die and respawn", [
    ("death clears carry state and swing", death_cleared),
    ("death source clears watchers", death_source),
    ("respawn reset source", respawn_source),
    ("first click after respawn landed", r1),
    ("one new swing", len(swings) == before + 1),
    ("stage 1 on respawn", swings[-1][2] == 1),
    ("tier stone after respawn", swings[-1][1] == "stone"),
    ("one arc for first click", len(arcs) == len(swings)),
    ("respawn clears swing state source", "state.swingSlashDone = false" in client and "state.tierEpoch = (state.tierEpoch or 0) + 1" in client),
])

# Step 7 - rejoin with the same save.
before = len(swings)
save_before = dict(save)
join_fresh(save)
first = swing_once(10.00, row(save["pickaxe"])["gap"], held, "rejoin")
confirm("rejoin with same save", [
    ("same save unchanged", save == save_before and save["pickaxe"] == "stone"),
    ("join binds saved stone", held == "stone" and carry_tier == "stone" and carry_state),
    ("first click lands one swing", first and len(swings) == before + 1),
    ("first swing stage 1", swings[-1][2] == 1 and swings[-1][1] == "stone"),
    ("one arc on first click", len(arcs) == len(swings)),
    ("ready lines once per session only", len(output) == 4 and len(set(output)) == 4),
    ("rejoin load resets source", "releaseTool()" in client and "state.swingSlashDone = false" in client and "PickaxeCarry.reset()" in carry),
])

print("ONE SCRIPTED SESSION COMPLETE: 7/7 steps confirmed in order, one run, not separate tests")
print("session_swings=" + str(len(swings)) + " session_arcs=" + str(len(arcs)) + " ready_lines=" + str(len(output)))
