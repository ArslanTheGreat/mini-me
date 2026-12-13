# Recording motion, pass 175

## What is in the place now

- **One clip stack.** `MovePoseRunner` sets the character's `Animate` script to `Disabled` on every spawn, so
  Roblox's own idle, walk and run no longer play under `HG_idle`, `HG_walk` and `HG_run`. Two blended stacks were
  what made the run fold; one stack reads upright.
- **Sprint reaches 26.** The read after the fix: `speed 25.8 state Running | HG_run w=1.00`. The earlier 0.3 and 15
  came from the proof script setting `WalkSpeed` once and then letting the game write 18 back each frame; the proof
  script now sets it every tick.

## The capture: what works and what does not

- The bridge has a `video_capture` tool. Called with `is_start=True` it answers `Success`; the stop answers empty,
  and no file appears anywhere this machine can read - the video is written on the Studio machine's own disk, which
  is not this VM. **So no moving clip reached this repo this pass.**
- A Studio **plugin cannot read the viewport's pixels**: `writefile` exists for plugins, but there is no API that
  hands a plugin the rendered frame. The plugin route the owner asked for is blocked on that one missing call.
- `screen_capture` works but costs about 1.35 s a frame, which is the stills route already in `captures/p172/`.

## The route that will work

Ask the Studio machine to save the screen recording to a path that is then copied in, or run the whole capture
where Studio runs. The stitch is one line:

    ffmpeg -framerate 30 -pattern_type glob -i 'frames/frame-*.png' -vf "scale=1280:-2" -pix_fmt yuv420p -c:v libx264 captures/walk.mp4

For a recorded video that needs no frames at all:

    ffmpeg -i <recorded file> -vf "scale=1280:-2" -pix_fmt yuv420p -c:v libx264 captures/walk.mp4
