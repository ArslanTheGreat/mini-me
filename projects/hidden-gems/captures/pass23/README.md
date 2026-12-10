# Pass 23 — the character name is settled, the seat is fine, the boat stalls at the pier

## 1. `Mundane_Lion` is the player. Dropped.

```
plr=Mundane_Lion  char=Mundane_Lion  rig=Enum.HumanoidRigType.R15  walk=24.0
```

The player's own account name is `Mundane_Lion`, and Roblox names the character model after the
player. No source in the repo sets the name (only `CinderCore.luau:364` names a model, and it is a
lift). So this is a normal player model, not a wildlife NPC. Pass 20 and 22 were chasing a name.

## 2. Seating — the seat is fine, the prompt call is not the player path

* `BoardPrompt:InputHoldBegin(plr)` / `InputHoldEnd(plr)` both returned without error, but
  `seat.Occupant` was **not** the humanoid afterwards. A server-side hold call does not drive the
  client prompt that owns the trigger.
* Placing `HumanoidRootPart` at `seat.CFrame` and calling `seat:Sit(hum)` **did seat**: the run
  passed its own refusal guard and throttled the boat. So `Seat:Sit` works when the character is
  beside the seat, and the pass-19/20/22 refusals came from the character being in water.

## 3. Dry land, found by ray

Under the skiff pad: `ground=0.5`, `floor=Enum.Material.Slate`, character placed at
`(-120, 3.0, 104)`. The hardcoded `y=6` at (22, 314) is what put the character under water in
pass 22; that is gone.

## 4. Dock and land — failed

```
summon=true  promptSeated=false  dock t=43.8s (-149,1,124) remain=703
stood (-148,4.8,124) floor=Enum.Material.Air
```

The boat was summoned on dry ground next to its pad, seated, and throttled for 43.8 s, but it
moved only about 30 studs from the pad and stalled at (-149, 1, 124), 703 studs short of the pier
berth. It is sitting on or against land rather than in open water. The step-off then left the
character in `Air` at (-148, 4.8, 124).

**No docking, no landing, no walk ashore, no reboard, no return leg, and no pier frame.** Nothing
was captured, so there is no frame to view.

## 5 to 8 — not done

Respawn-after-destruction, the sub and its oxygen numbers, the cards and miners, the sea mark, the
clear-line lens helper, the hut and market trim.

## Next pass, first two actions

1. Launch the boat into open water: the pad sits on land, so spawning at `pad + radial*38` puts a
   hull on rock. Spawn it at the pad's water edge, or drive it out of the harbour basin before
   setting a course.
2. Then dock, land, reboard, come home, and take the owed frame.
