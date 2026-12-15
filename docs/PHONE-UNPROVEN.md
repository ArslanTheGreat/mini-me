# PHONE-UNPROVEN - what Studio has not proved on a phone

Everything saved tonight (v660, v662, v666) and the footstep work when it lands was measured in Studio on a computer. No number here comes from a phone.

## 1. Proven only in Studio

- **v660 double-jump tuck:** 6 frames at 65°; Studio shows the pose, not whether the tuck reads on a small screen or clips the chase camera.
- **v662 first sprint wind:** 10 streaks, one whoosh, gone under 0.5 s; Studio does not show the phone frame cost or whether 10 thin streaks are visible in bright town light.
- **v666 wind:** 32 streaks, 42-58 speed, 0.42-0.58 s life, +4° FOV push; Studio does not show draw calls, triangles, frame time or whether the FOV push feels bad on a phone.
- **v666 landing mark:** 5.34-stud ring plus 16 pooled chunks, 8 per landing; Studio does not show whether the ring is visible on a small screen or whether a landing drops the frame rate.
- **v666 arm overlay:** 23-26° extra shoulder swing; Studio does not show whether the arm reads clearly at phone size or is cut off by the frame.
- **Footsteps (not saved yet):** contact-frame timing is a Studio number; it does not show whether the sound lands on the step at a low phone frame rate or through a phone speaker.

## 2. Proven only on a keyboard

- Sprint on **Left Shift**, the burst edge and the **W/A/S/D** turn were all pressed on a computer. No touch control has been checked.
- A phone player uses the left thumb stick for move and sprint (stick held 0.4 s), the right thumb for jump, and on-screen buttons for tools and the Shop.
- Check the stick's 0.4 s sprint edge, the burst trigger on touch, and a camera-relative turn on the stick. `plans/SPRINT-WIND.md:16` names the keyboard and stick paths.

## 3. The three numbers from Master's phone

- Take one minute in the live BETA place on the phone. Run one sprint burst so the 32 wind streaks show, and one 20-stud drop so the ring and 8 chunks show.
- Turn on the overlay: open the Roblox menu (top-left Roblox icon), tap **Settings**, then **Performance Stats**, and turn it on. Keep it on for the whole minute.
- Read and send: **draw calls**, **triangles**, and **frame time in ms**. Write the lowest and highest frame time you see during the wind and the landing.

## 4. What could break on a phone

- **32 particles on a small screen:** they may read as fog or vanish. First check one chase-camera frame in bright town light and the draw-call count at the burst.
- **Stamina bar at 720 x 1280:** 4 x 48 px, 2.2 studs right and 0.4 up. First check it at 320 px wide against the HUD edge and the thumb.
- **Footstep timing at low frame rate:** contact-frame sounds may drift or miss. First check one 30 fps run with the overlay on and listen for the step.
- **Field-of-view push:** +4° may feel bad or crop the HUD. First check the peak and the 0.6 s ease-back in one burst at 720 x 1280.

## 5. First thing to do with the numbers

- Compare the three numbers with the phone budget in `RESEARCH.md`: keep under about **1,000 draw calls** and **1,000,000 triangles**; for 60 FPS the tighter line is about **500 draw calls**, **500,000 triangles** and client memory under **1.3 GB**.
- If over, cut the 32 wind streaks to 16 first, then the 8 landing chunks to 4, then merge or hide visible parts. If frame time is over 16.7 ms, repeat with wind off and chunks off one at a time. Do not change the locked movement.
