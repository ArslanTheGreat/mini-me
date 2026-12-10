# Pass 10 — what the capture actually photographs, and the fog decision shipped

## Capture: outcome (a), with a second fact that changes the method

Test: in **Edit** mode I set `workspace.CurrentCamera` to (0, 140, 430) looking at the origin
and captured. The frame matches that lens exactly — the plate, the props, sky above
(`80-edit-test-1.jpg`). So **the capture photographs the Studio camera, not the client camera.**

Second fact, found by the same test: an Edit-mode capture is almost empty of content, because
`HiddenGemsWorld` is built at **runtime** by Boot. It does not exist in the saved place.

* `81-harbour-1.jpg` — Edit, lens (150, 60, 235) at EmberColumn: sky and haze only. Ember Isle
  is not in the Edit place, so this frame says nothing about the island.
* `82-hut-1.jpg` — Edit, lens (-1453, 334, -66) at the hut wall: one small grey slab and haze.
  The CloudMarket huts are built at runtime too.

So the answer is **(a) for the mechanism and (c) for the method**: stills of this world must be
taken in Play, and there the picture comes from the player camera, so I have to drive the real
player camera — teleport the character, set `CameraSubject` and `CameraType`, and capture the
player's own view.

## Fog: shipped

`DayCycle` day phase FogEnd 1800 (was 1496), noon 1800, dusk 1500 and 1200, night 900 (was
572 to 660). The day and dusk samples now reach past 1100 studs, so a landmark at that range
is no longer inside the fog. `tests/DayCycle.spec.luau` only asserts ordering (noon sees
farther than midnight, deep core closes in), and that still passes.

## Not done

Harbour read, hut trim, boats, sub, cards: all still open. The harbour and hut frames above are
invalid for judging content.
