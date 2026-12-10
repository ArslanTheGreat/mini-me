# Pass 22 — the pad owns its spawn (works), and the seat is still refused

## Probe, first line each

```
GaragePad_buggy  by_id=true  prompt=true  at(-129,0,98)
GaragePad_skiff  by_id=true  prompt=true  at(-120,0,98)
GaragePad_rig    by_id=true  prompt=true  at(-111,0,98)
container=Workspace  pads=16  withPrompt=16  installed=0  bay_count=0
```

This answers pass 21's question: `Vehicles.by_id` works for every pad name, the sweep iterates
`Workspace`, there are **16** pads and **all 16 already carry a prompt**. `bay_count=0` was the
legacy table only, and nothing depends on it any more. The pads that pass 21 could not register
were never invisible: they were already spawnable through `add_bay`'s own prompt
(`GaragePrompt_skiff`).

## 1. Pad prompt spawns the boat — summon path proven, key press not

`quick_summon(player)` now returns **true** with **no manual sweep and no bay table**, because it
scans the workspace for pads at call time. So the design change works: the pad is the bay.

I did not prove the keyboard path (walk up, press the prompt). That needs the client prompt UI, and
the run below stopped before it.

## 2. Dock and land — failed, and the reason is not the boat

`seat:Sit(hum)` reported **did not seat** again, and this time the HUD shows why: the frame taken
at the pier carried the **"ABYSSAL FORCE · LIFE SUPPORT · O2 76% · 75s"** panel, so the character
was **underwater** at the pier teleport point. The capture is water only, so I deleted it.

**Also proven:** the player's character really is named `Mundane_Lion`, with `health 100` and
`hrpParent=true`. Pass 20's "lookup grabbed a wildlife model" was wrong — the game itself gives the
player a wildlife-named model. That is a real bug of its own.

No docking, no step-off, no walk ashore, no reboard, no return leg. **The pier frame is still owed.**

## 3 to 6 — not done

Respawn-after-destruction, the sub and its oxygen numbers, the cards and miners, the sea mark, the
clear-line lens helper, the hut and market trim: none attempted.

## Next pass, in this order

1. Find why the player's character is `Mundane_Lion` and why the seat refuses it. That is one
   question and it blocks every boat item.
2. Spawn the test character on dry land at the harbour, not at (22, 6, 314) which is underwater.
3. Then dock, land, reboard, come home, and take the owed frame.
