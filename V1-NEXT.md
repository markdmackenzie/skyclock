# Sky Clock — V1 items built after the to-dos

_Bucket 2 of 3. These are in V1, and are built after the `TODO.md` batches. The others: `TODO.md` (queued fixes, in batches) and `WISHLIST.md` (triage later). Nothing here gets built until Marco says go. Publishing is off unless Marco asks (see TODO.md)._

1. **Immersive test bench, full screen** (built alone). Marco wanted design ideas from Claude first.
   - Only the clock face, the date and time, and a TEST BENCH label are visible. The label is always present, playing or paused, perhaps in a small semi-transparent box over the sky.
   - Controls (exit full screen, pause, close, speed) fade during time-lapse playback. A tap brings them back for a few seconds. When paused, all controls show.
   - The date and time always show.
   - The sky runs edge to edge, with no mismatched top or bottom banners. The clock fills the screen without colliding with the status bar or the home indicator.

2. **Aviator clock: cruising plane every 5 minutes.**
   - When the second hand passes 3, every 5 minutes, a plane crosses the screen as seen from just above its plane of travel, left to right or right to left, with very little change in altitude. It moves from deep foreground into the far distance, or from the far distance toward the viewer, sometimes vanishing in the distance. One of the four variations at random each time.
   - The topmost point of its path is between 15% and 35% of the way down the screen.
   - If it's on a collision course with the second-hand plane, the second-hand plane slows to a stop, lets it pass, then speeds up to double speed to catch up to where it should be, easing back to normal.
   - Doesn't run while the clock is dimmed.
   - Two images are enough: plane moving forward, plane moving back (flip horizontally if needed). Make them from the existing second-hand plane. The cruising planes carry the same lights: red, green and strobe.
   - Add an airplane entry to the animations menu.

3. **Aviator clock: windsock.** A realistic illustration with a 2- or 3-frame animation showing wind direction and relative speed. The pole extends upward from just above the 6, with the flag blowing comfortably below the watermark text. The flag fully extended is no longer than two thirds of the distance between the numbers on the clock.

4. **Minutes clock face: anemometer.** In the top half of the dial, its pole extending upward from the clock hub. Metallic look, animated.

5. **New clock style: Gradient.** The hour and minute hands sweep out gradients from 100% back to 20%, going counterclockwise.

6. **Cursor scrub across the app.** Check every control and make cursor changes consistent (pointing hand, open hand and default arrow are mixed now). The zoom-control cursors are fixed earlier in `TODO.md` item 39.

7. **Stopwatch, timers and a world clock** (moved from the wish list Dec 22). Stopwatches and timers, and a way to look at favorite places and their times, matching the World Clock in the iPhone Clock app. The world clock list is the same list as the favorites in the location picker. TODO item 23 (floating clock) already plans for timer and stopwatch icons beside the clock.
