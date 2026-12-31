# Sky Clock — To-do queue

_Bucket 1 of 3. The other two are `V1-NEXT.md` (V1 items built after these) and `WISHLIST.md` (post V1, postponed and undecided items; triaged Dec 22). Every Claude session can read and edit these files._

## How we work
- Marco tests on his iPhone, reports discrepancies and stacks to-dos here. Claude builds a batch when Marco says "go". "Do it now" means build immediately.
- **Do not publish unless Marco explicitly asks** (changed Dec 22). After each build, give Marco a link to the sandbox build instead. _Open: how the sandbox link is delivered; see the note at the end of this file._
- Build flow: edit `skyclock-src.html`, bump `const BUILD`, add an entry at index 0 of `changes.json`, run `python3 strip.py`, `node --check` the inline scripts, smoke-test with Playwright on `index.html?bench`, commit with the `Co-Authored-By: Claude <noreply@anthropic.com>` trailer.
- American spelling. The X is the convention for closing. No screenshots unless Marco asks (he asked for one before committing a layout change).
- Pop-ups close only from an explicit button, never from Escape or an outside tap. Menus that pick a value (speed, weather, time-lapse unit) keep their outside-tap close.
- Check claims against the source and `changes.json` before saying something is done or open.
- Builds 8.30–8.35 still need Marco's iPhone test.

## Batches, in the order to do them
Each item keeps its number. Batch order is Claude's suggestion: bugs first, then work Marco sees every day, then the bigger layout changes.

### Batch 1 — Alarm bug and pop-ups/menus: BUILT in 8.36 (see "Built, device test done (Marco, Dec 27)")

### Batch 2 — Time-lapse and time travel controls: BUILT in 8.37 (see "Built, device test done (Marco, Dec 27)")
- **9. Changing the date or time, or tapping Now, pauses the time-lapse** at once, from every control (wheels, calendar and time pop-ups, every Now button, time-travel bar, Settings panel, test bench). The folded bar's ↺ already stops the time-lapse (8.03); check the other Now buttons.
- **34. Tracker pause button.** During a time-lapse in a tracker, when the pause button has faded and Marco taps it, the interface returns to full brightness but the animation doesn't pause. It should pause while the interface brightens.
- **12. Tapping the words TIME TRAVEL** at the bottom of a tracker page opens the time-lapse panel without starting playback. The ▶ still starts playback. Marco thought this was done earlier; check what that work covered and test every tracker page.
- **38. Announce speed changes from zooming.** When zooming the solar system view from north during a time-lapse, the speed is normalized at each step. Every time zoom changes the speed, show the new speed in white text to the left of the date at the bottom of the screen.

### Batch 3 — Dimming and auto-dim: BUILT in 8.38 (see "Built, device test done (Marco, Dec 27)")
- **31. Returning to focus from dim.** When the screen is dim and the clock returns to focus, go bright and restart the dim timer. Also check the case where the clock was in the background and comes to the foreground already dimmed: bringing it to the foreground should start the dim timer.
- **40. Double-tap and auto-dim.** If auto dim is on and the screen auto-dims after its timeout, a double tap to undim disables auto dim for the rest of that night or session, whichever comes first. A double tap to dim again returns auto dim to its setting.
- **32. Alarm icon dims more.** It dims a little now; it needs to dim much more.
- **24. Aviator clock, dim.** The triangle at 12 dims far more than the numerals. The numerals should dim as far as the triangle.
- **25. Candy clock, dim.** The 6, 7 and 9 (graphics) dim much further than the numbers. The numbers should dim as far as the 6, 7 and 9.
- **30. Aurora clock, dim.** The hands shouldn't dim (they're faint enough already).

### Batch 4 — Clock style tweaks: BUILT in 8.39 (see "Built, device test done (Marco, Dec 27)")
- **29. Bauhaus clock.** The hub at the center of the dial takes the numerals' color.
- **26. Deco clock numerals.** Redraw the numbers in the style of the photo Marco attached on Dec 22 (a set of "Art Deco Numbers: Aged Gold" from the Second Life Marketplace): thin, geometric, monoline numerals with a round-top 2, flat-topped angular 3, open 4, straight 7, stacked-circle 8, 9 with a straight tail, and a plain ring 0. Draw our own numerals in that style; don't trace the product's artwork.
- **37. Neon second hand.** Replace the smoothly moving ball with 60 unlit lights, one per second. Each second, the current light fires up brightly, then fades steadily to zero over the next 5 seconds, so a trail of lights circles the dial.

### Batch 5 — Animations menu: BUILT in 8.40 (see "Built, device test done (Marco, Dec 27)")
- **27. Animations menu order.** First "Choose clock style", then "Choose random style" (existing), then the test bench, then a divider, then the animations. Choosing "Choose clock style" opens the style picker; closing the picker returns to the clock with no stop at Settings.
- **35. Animations setting subtext.** Replace the current subtext (the sample animation list) with: "See a menu anytime with a long press on the center of a clock face."

### Batch 6 — Weather and info panel: BUILT in 8.41 (see "Built, device test done (Marco, Dec 27)"; item 21 was a guess, see note)
- **19. Live weather on the clock toggle.** Add it in the weather section of the info panel, just above the 10-day forecast. Mirror the same setting in the Settings panel and relabel that one.
- **21. Info weather settings panel.** The X button right-aligns with the other elements in that panel.
- **22. 10-day forecast: rain vs snow.** Snow days now look like rain days (cloud with small dots). If it's actually snowing, replace the cloud with a snowflake. For flurries, keep the cloud but make the snow dots larger than raindrops. On the right, where a raindrop with the % chance shows, use the most severe precipitation that day: raindrop for rain, snowflake for heavy snow, several small snowflakes for flurries. The right icon reinforces what the left shows.
- **10. ISS preview size.** The info panel's ISS preview (live, not static) matches the other three trackers' preview size. Use the shared size value so they can't drift apart.

### Batch 7 — Location picker and lists: BUILT in 8.42 (see "Built, device test done (Marco, Dec 27)")
- **18. Alarm list and favorites list work the same way.** Swipe left or long press an item to get a delete icon and a reorder icon.
- **20. Location picker panel.** Remove the 10-day forecast (not needed there, takes too much space). In portrait, make the globe bigger.
- **5. Picker tray.** The third button (a circle with a dot) uses the three-quarter circular-arrow reset icon used elsewhere.
- **41. Lakes: smaller lakes in the location picker's detailed tiles.** `tools/add_lakes.py` carves Natural Earth 1:10m lakes into the detailed tiles (`coast/a`, `coast/b`) at 300 km² and above, and into the land mask at 4,000 km² and above. Marco wants the cutoff lowered until Lake Washington (about 87 km²) and Lake Sammamish (about 20 km²) show, then to judge whether the level of detail and the drawing cost are right. Tiles load on demand, so size isn't the concern; draw and parse time on a phone is. Needs a lake source that has lakes that small (Natural Earth 1:10m may stop short of them). Measure tile size and draw time before and after.
- **39. Zoom-control cursors (picker part).** A pointing-hand cursor on the zoom controls in the location picker (and the Solar System tracker, see Batch 8). Some controls now show an open hand, some a pointing hand and some the default arrow.

### Batch 8 — Solar System and Jupiter trackers (6) — BUILT in 8.43
- **3. Panel titles.** Four medium-gray all-caps titles, centered at the top of each Solar System panel: SOLAR SYSTEM FROM ABOVE, SOLAR SYSTEM SIDE VIEW, INNER SOLAR SYSTEM FROM ABOVE, INNER SOLAR SYSTEM SIDE VIEW. Clear of the zoom tray, full-screen button and planet names.
- **4. Zoom tray reset** is disabled and grayed when the view is fully zoomed out and not panned.
- **11. Label fade during playback (Solar System and Jupiter moons).** Labels show at first, then fade out with the other interface elements after a few seconds, and return on tap or hover, then fade out again after the timeout. In the two Solar System side views only, once the labels finish fading, the lineup slides down (slow, ease in and out) to vertically center in its panel; when labels return it moves up out of the way much faster, still eased, while the labels fade in. The Jupiter moons strip does not move; only its labels fade.
- **13. Toggle "Fade out labels during playback"** in those two trackers, on by default, as a new bottom line of the time travel panel (panel stays bottom-aligned, so it grows taller and moves up). Off keeps labels visible and the side views in their upper position. Saved between visits. Build with item 11.
- **39. Zoom-control cursors (Solar System part).** See Batch 7.

### Batch 9 — Clock face layout and overlays (5) — BUILT in 8.44
- **8. Portrait: center the clock on the full screen,** not on the canvas below the status bar. Landscape stays as it is. Check what the earlier fix changed.
- **6. Alarm bell: 50% larger, all four states the same size.** The bell just outside the dial is about 50% larger than now in every state: none (no alarms, labels off), outline (no alarms, labels on), filled gray (alarms set, labels off), filled gold (alarms set, labels on). Keep the four states as they are. Check for collisions with numerals and labels.
- **7. Twilight text box.** A box behind the location, temperature and alarm-time text during twilight only, like the digital-time box under the sundial clock. It fades in and out with the sky color change and fits the text. Nudge the tap-to-show globe up a few pixels so it clears the text with or without the box.
- **28. Watermark vs labels.** Don't fade the watermark in when a label is in its way. If it's showing and a tap brings up labels that would collide with it, fade it out until there's room again.
- **15. Galilean moons beside Jupiter** on the clock face. Io, Europa, Ganymede and Callisto as small dots at real positions, spacing about two thirds of the info panel preview's, no labels, shown and hidden with Jupiter, passing in front of or behind it.

### Batch 10 — Floating clock (1, large) — BUILT in 8.45
- **23. Draggable, drifting clocks.**
  - The large center clock and the small upper-right clock can be dragged anywhere. The clock's perimeter can't leave the screen; second-hand elements that stick out past the perimeter may go off screen.
  - Companions (location and temperature, the alarm bell, and later the timer and stopwatch icons) drift with the clock at the same pace.
  - New Settings item "Floating clock", with a subhead per choice, placed low in Settings next to related settings (it's used rarely): **Float** (default) — "Slowly drifts, prevents screen burn-in." **Move** — "Moves every 15 minutes, prevents screen burn-in." (a small move each time) **Off** — "Clock doesn't move, risk of burn-in on some screens." Marco asked for better phrasing if Claude has it.
  - Drift is imperceptibly slow.

### Batch 11 — ISS and Earth–Moon trackers (2, large): BUILT: item 14 in 8.46, item 36 in 8.47 (south view in 8.48)
- **14. ISS passes view.** A fourth tab (simple calendar icon) in the ISS tracker. No ISS path or dot. On opening, the message "Tap anywhere on the globe to see a list of upcoming ISS passes." shows about 8 seconds and fades; any tap hides it. Tapping the globe or map anywhere (land or sea) drops a yellow dot with a white ring (not red) and opens a panel like the one for tapping the ISS on the clock face: the next up to 5 visible passes, in the tapped place's local time, with the line "All times are local." and an X that closes the panel and removes the dot. Fewer than 5: show what's found with a line saying so. Selecting this tab stops a running time-lapse and hides the time-lapse interface; it shows only on the other three tabs. Uses the tracker's existing orbit data (no new network request). Replaces the wish-list line about ISS passes.
- **36. Earth–Moon tracker: north view of the moon,** looking down from above the Moon's north pole. The moon art comes from NASA's CGI Moon Kit color map (https://svs.gsfc.nasa.gov/4720; LRO camera). The map embedded in the app covers only the near side (longitude −105° to +105°), so a view from the north needs the full map. _Blocked: the sandbox can't reach svs.gsfc.nasa.gov. Marco to attach `lroc_color_2k.jpg` from that page, or allow the host._

**8.57 (Dec 22, "do it now"):** the ISS passes message now reads "Tap a location to see a list of upcoming ISS passes.", sits across the globe (the map in landscape) and stays until a place is picked; it returns when the card is closed. It used to sit at the top and fade after 8 s.

## Built in 8.58, device test done (Marco, Dec 27)
- **42. Moon card: too much sun glow.** In the small Earth and Moon diagram on the Moon's card, the glow from the Sun on the left reaches far too far. Scale it back so it doesn't approach the Moon's orbit. (Added Dec 22, from an iPhone landscape screenshot.)
- **43. Snow cover stops short of the screen edges (iPad).** In a snowstorm the twilight color shows as bands above and below the snow. Cover the whole screen; where that isn't possible (likely the system status bar), shift that color toward the snow so it doesn't clash. (Added Dec 22, iPad screenshot.)
- **44. Repeating patterns in snow and rain on the glass.** Snow shows a repeated vertical wave, rain a repeated diagonal. Likely cause (from the source, not yet tested): the unevenness in `Glass` is a fixed sum of sine waves (`stepSnow` and `step`), so the same stripes build up every time. Replace with smooth random noise, new for each accumulation. (Added Dec 22.)

**8.58 notes:** 42: glow radius now ends 8 px short of the Moon's orbit. 43: the page color beyond the canvas blends to snow white as the bottom drift builds; not reproduced on an iPad, so check the top strip there (it may still clash, or the canvas may need to reach further). 44: value noise, reseeded each storm and after each wipe; the packed-snow grain tile is doubled. Snow checked headless; rain stripes not watched long enough to judge.

## Built in 8.59, device test done (Marco, Dec 27)
- **45. World clock in the favorites list** (V1 item 7). Next to each favorite city in the location picker: its local time, and whether that is today, tomorrow or yesterday. No separate world clock screen.
- **46. Timers and stopwatch** (V1 item 7; big). Spec from Marco, Dec 22:
  - **Entry icon, lower right:** with no alarm set, the generic icon: **4, Crown** (a small clock with a stopwatch crown, drawn Dec 22; Marco's pick). With an alarm set, the alarm icon. Either opens one dialog with three tabs: Alarms, Timers, Stopwatch. The lower right icon opens Alarms when an alarm is set, otherwise the last tab used (Alarms the first time). The timer and stopwatch icons on the face open their own tabs.
  - **Timers:** work like alarms: a list, add, delete, name, play/pause in the list, no repeats. They count down. A finished timer offers Dismiss and Reset; Reset starts it over. A timer icon and the time left go in the upper right; more than one is handled like alarms (up to 2 shown, top to bottom; more than 2 shows the first and "+X more").
  - **Stopwatch:** one only; counts up; Stop (holds in place), Reset (to 0), Lap (list with the newest on top). While running, icon and time in the upper left.
  - **On the face:** a running timer or stopwatch stays visible when labels are hidden. A paused timer shows only while labels show (after a tap on the face), as its icon and the unmoving time, with no pause symbol; when labels fade it goes. A stopped stopwatch never shows an icon. Both follow the clock face float setting, like the alarm.
  - **Get back to a paused timer or stopped stopwatch** through the lower right icon and its tab.
  - **Claude's reading, say if wrong:** "elapsed time" on a timer means the time left, since timers count down. Dismiss leaves the timer in the list, not running, at its full length.
- **47. Flat dials: fading dots** (V1 item 12). Replace the ridged thumbwheel drawing on the date, time and time-lapse speed dials (and check the shared number wheel) with treatment 6, Fading dots: a gold dot fixed in the center, white dots shrinking and fading to each side, in the same pill footprint (56 × 18 on the phone). Layout and behavior unchanged: the dots scroll with the thumb, slide continuously in either direction and coast after a flick; **reverse the direction** so drag right means later on the date and time dials and faster on the speed dial, flicks included (undoes 7.98). (Marco's pick and direction change, Dec 22.)
- **48. Alarms and time zones** (V1 item 9). An alarm rings at its set time by the device's own time zone (the OS setting), never the location picker's: in Seattle with Boston picked, a noon alarm rings at noon Seattle time. The app already does this (5.85). To build: a line at the bottom of the alarm dialog, "Alarms ring by your phone's clock, wherever you are."; when the face shows another zone, "Rings at 12:00 PM your time (3:00 PM in Boston)." In the native app, reschedule when the zone changes, also while closed (test on a device). No pinning alarms to a city. (Added Dec 22.)
- **51. Info panel weather: "Update now" link.** To the right of the weather's "last updated … ago" line, add an "Update now" link. Follow it through: tapping it fetches fresh weather at once, shows that it is updating, then refreshes the readings, the clock and the updated time; if the fetch fails, say so and keep the old readings. (Added Dec 22.)
- Judgment calls in 8.59, say if wrong: a finished timer rings with the Classic beep for up to 15 minutes; a timer that ran out while the clock was closed shows its card without sound. Tap a timer row to edit it; swipe left or long-press to delete. A new timer starts stopped, at 5:00 until changed. Timers ring only while the clock is open with the screen on (the dialog says so); native-app notifications for timers are not built.
- 8.60: the Update now link is now on the location picker's weather card too (Marco asked). When the line is long, the link wraps under it.

## Built in 8.61, device test done (Marco, Dec 27)
- **49. Radar sketch, second round** (the sketch page, not the app). The changes listed under "Radar clock style" in WISHLIST.md: needle hands to the second and third rings, pixel-by-pixel lighting, brighter flash, fast then long decay, moved targets appear once. (Added Dec 22. **Applied to the sketch page Dec 22, then built into the app as the Radar style in build 8.61**; device test done (Marco, Dec 27).)
- **50. Gradient test bed** (the sketch page, not the app), to fine-tune a beautiful face; the current version gets muddy. Controls: gradient start and end strength; a slider from linear falloff to a fast drop with a long tail (exponential); 10 three-color palettes, a wide range, to cycle through. Keep the sky switch. (Added Dec 22.) **Built Dec 22 on the sketch page. Tuned by Marco and built into the app as the Gradient style in build 8.61; device test done (Marco, Dec 27).**
  - **Settings per lighting condition (Marco, Dec 22, from four screenshots).** Use the matching set as the light changes and always crossfade gently between sets. Values are Start / End / Curve, then hand lines Hub / Tip:
    - Night: palette 3 Ocean; 50 / 3 / 92; 15 / 15.
    - Twilight: palette 2 Sunset; 72 / 3 / 100; 40 / 40.
    - Day: palette 9 Ice; 92 / 3 / 100; 100 / 100.
    - Overcast day: palette 7 Primaries; 92 / 3 / 100; 100 / 100.
    - Set as the defaults in the sketch test bed, with a 2 s crossfade on switching. Putting the style into the app waits for Marco's go.
    - Claude's reading, say if wrong: overcast has its own set by day only; a cloudy twilight or night uses the Twilight or Night set.
- 8.61 judgment calls: Gradient goes night→twilight with the sun about 10° to 5° below the horizon, twilight→day about 3° to 8° above; overcast colors by day only, fading in from 65% to 90% cloud; no numerals; seconds off removes the outer ring. Radar is green only.
- Also in 8.61: Pebble and Statement are hidden (kept in the code, left out of the picker, All Styles and the daily random pick).

## Queued, not built (wait for Marco's go)
## Queue status (Dec 22)
Items up to 74 are built (8.36–8.64); 69 (built in 8.64) is device tested (Marco, Dec 27). Items up to 51 were built and device test done (Marco, Dec 27). The only open points are the judgment calls and the item 8 uncertainty noted below.

## Built; device test done (Marco, Dec 27)
- **8.36** (branch `sandbox`, commit d5c1118; not published to main): items 33, 16, 17, 1, 2.
  - 33: the alarm sound no longer queues while the browser holds sound back, stopping a ring silences scheduled notes, an alarm that came due while the page was hidden and silent is a missed alarm (OK only) when you return, and the missed notice closes only from OK.
  - 16: the alarm editor's clock shrinks to its column. 17: the Repeat pop-up scales to fit the screen, no scrolling. 1: gold Done buttons replace ✕ on the calendar and time pop-ups (time-travel bar and test bench). 2: value menus (including the time-lapse unit menu) read left to right.
  - Tested in a headless browser at narrow, phone-landscape and phone-portrait sizes. Not yet tested on a device.
- **8.37** (branch `sandbox`; not published to main): items 9, 34, 12, 38.
  - 9: any date or time change (calendar, clock pop-up, wheels, Now) pauses the time-lapse, in the time-travel bar and the bench. 34: the faded pause button now takes the tap, so it pauses while the controls return. 12: the TIME TRAVEL words were `pointer-events:none`; now tappable and open the panel without playing (checked headless on the ISS tracker). 38: a zoom that changes the running speed shows it in white left of the date for about 3 s.
  - Only 12 was exercised headless; 9, 34 and 38 are untested.
- **8.38** (branch `sandbox`; not published to main): items 31, 40, 32, 24, 25, 30.
  - 31: returning to the foreground (or the screen waking) brightens a dim screen and restarts the timer. 40: double-tap undim of an auto-dim turns auto-dim off for the rest of the night or session; a double-tap to dim restores it. Both checked headless with a faked night sun.
  - 32: bells dim to 12 % (was 50 %). 24/25: Aviator and Candy numerals dim further (`dimTo` 0.7 and 0.6, by eye from headless renders; tune if still off). 30: Aurora hour and minute hands ignore the dim.
- **8.39** (branch `sandbox`; not published to main): items 29, 26, 37.
  - 29: Bauhaus hub takes the numerals' colour. 26: Deco 12, 3, 6, 9 are drawn strokes (`decoNum`, our own shapes in the photo's style). 37: Neon second hand is 60 lights, the current one fading over 5 s. Checked in headless renders only.
- **8.40** (branch `sandbox`; not published to main): items 27, 35.
  - 27: the long-press menu is Choose clock style, Choose random style, Test bench, divider, animations (the old "Animations" heading is gone). Choose clock style opens the picker over the clock; closing returns to the clock. 35: new Animations note. Checked headless (menu order, picker opens and closes with the panel staying shut).
- **8.41** (branch `sandbox`; not published to main): items 19, 21, 22, 10.
  - 19: "Live weather on the clock" switch above the forecast, same setting as Settings (relabelled "Live weather on clock"). 22: snow day = snowflake, flurries = cloud with big dots, right icon by most severe kind (drop / snowflake / three small flakes); by weather code only. 10: ISS map is now 220×86 like the solar system and Earth–Moon previews, from one shared `PREVIEW` value; the Jupiter strip (320×60) is not on it.
  - **21 was a guess:** I read "info weather settings panel" as the side panel (INFO + WEATHER / SETTINGS) and lined its X up with the cards' right edge (it stuck out 6 px). Marco to confirm that is the panel he meant.
- **8.42** (branch `sandbox`; not published to main): items 18, 20, 5, 41, 39 (picker part).
  - 18: alarm list edit mode by swipe-left or long press (grip to reorder, − to delete, Done); favorites list also starts editing on a swipe left. Tested headless with the mouse (swipe, drag reorder, delete, long press). 20: no forecast in the picker; portrait globe 72 % until the divider is dragged. 5: tray's third button uses the reset arrow. 39: pointing hand over every tray button (the Solar System tracker's cursors are in batch 8).
  - 41: `tools/add_small_lakes.py` adds lakes of 20–300 km² to `coast/b` from Natural Earth's main, north_america and europe 1:10m files (2,385 lakes, 83k vertices); detailed tiles 5.07 → 5.59 MB, largest tile 160 → 177 KB; picker frames in headless Chrome no slower than before. Lake Washington is in the data and draws (a thin sliver under the Seattle dot at the 36× maximum); **Lake Sammamish is not in Natural Earth**, so it needs another source.

- **8.43** (branch `sandbox`; not published to main): items 3, 4, 11, 13, 39 (Solar System part). Tested headless only.
  - 3: titles drawn centered along each panel's top (shrunk to fit between the zoom tray and the full-screen button, left off if too narrow); the side views start 16 px lower so the title is clear. **Judgment call:** the titles fade with the labels during playback; say if you want them to stay.
  - 4: reset dims at zoom 0 with no pan.
  - 11/13: names fade after 3 s of no touch while playing (¼ s in, ¾ s out); the time panel open or the toggle off keeps them. Side views slide to the middle over 2.5 s once names are gone, back in 0.45 s. Jupiter: names on the canvas and in the view from Earth fade; nothing moves. Toggle is a checkbox line at the bottom of the panel (one shared setting, saved).
  - 39: pointing hand over the zoom tray, inset and the small views; open hand to drag when zoomed in.
- **8.44** (branch `sandbox`; not published to main): items 8, 6, 7, 28, 15. Tested headless only (twilight plate, bell size and the moons were looked at; the watermark collision and a filled-gold bell were not).
  - 8: the earlier fix (6.06) already centered on the screen, but in the test bench the canvas starts below the title band, so the middle of the canvas sat too high. Portrait with the panel shut now centers on `L.vh` (the whole screen). **I could not reproduce a problem outside the bench, so if you saw it on the normal clock, tell me.**
  - 6: the corner bell is drawn at 1.5× in every state; the times beside it moved left to match, and its reserved box for the sky labels grew with it. The little bells on the dial are unchanged.
  - 7: `TwBox` — a light rounded plate (white 14 % like the Arc box, edge follows the ink tone) behind the place and temperature, and one behind the alarm times, fading with sun altitude (−10° to −2° in, +2° to +10° out). The globe moved up 6 px.
  - 28: `LabelLayer.clashes()`; the watermark's own eased fade (0.6 s in, 0.5 s out) is multiplied into its alpha.
  - 15: `jupMoons()` in `drawPlanets`: dots along Jupiter's equator (same orientation as the disc), spacing (5.3/11)·⅔ of Jupiter's radius per radius, dot radius 0.19 r (min 1 px), behind or in front of the disc. **Judgment call:** "two thirds of the preview's" read as relative to Jupiter's drawn size.
- **8.45** (branch `sandbox`; not published to main): item 23. Tested headless with the mouse (drag, clamp to the edge, saved place, Center, modes); not on a touch screen.
  - Drag: a press on the dial (or the digital box) that moves more than 10 px drags the clock; a tap, the long press and the wipe swipe still work (the swipe is skipped after a drag). The place is saved as a fraction of the screen, one for Large and one for Small (`clockOffL`, `clockOffS`). Perimeter = the dial radius (the digital box for digital faces), kept inside the safe stage; it can't go under the status bar or home strip.
  - Drift (`Float` module): Float — a slow loop, amplitude 6 % of the dial radius (about 10 px), periods 30 and 38 min (under 0.04 px/s); Move — a step of about 8 % of the radius every 15 min, eased over 3 s; Off. The place/temperature and the bell drift too, held inside their margins and resting a little higher, so they never reach the INFO tab. A drag moves only the clock; the corner text stays put.
  - Settings: Floating clock (radio with a note per choice) and a Center the clock button, below Keep screen awake. **Wording is mine:** Float "Drifts slowly, to protect the screen from burn-in." Move "Steps a little every 15 minutes, to protect the screen from burn-in." Off "Stays put. Some screens can burn in."
  - Not done: other things tied to the clock (the Frost box, rain wiper arc) simply follow `L.cx`/`L.cy`; I did not check each animation with a moved clock.
- **8.46** (branch `sandbox`; not published to main): item 14 (ISS passes tab).
  - Fourth tab (calendar icon). No path, station or time-lapse bar; a running time-lapse stops and the time is back to now. The 8-second hint fades (or goes at the first touch). A tap on the globe or the map drops a yellow dot with a white ring and opens a card: the next up to 5 visible passes (max altitude 10° or more, next 10 days) with date, time, duration, magnitude, then "All times are local." The X closes the card and removes the dot. Fewer than 5: a line says how many.
  - Uses the orbit already loaded (new `ISS.passesAt`); no network. Tested headless (tap globe and map, X, tab switch back).
  - **Judgment calls:** local time is the nearest listed city's zone if one is within 500 km, otherwise the sun's own hour at that longitude (Etc/GMT zones), because the app has no true place-to-zone lookup, so near a border or in a far-off region it can be an hour off. The card sits at the top when the dot is in the lower half of the screen, otherwise at the bottom. Reopening the tracker returns to your last Earth/ISS/hand tab, not Passes. The wish-list had no ISS-passes line to remove.
- **8.47** (branch `sandbox`; not published to main): item 36 (north view of the Moon).
  - The small Moon in the Earth–Moon "view from above" is a 192 px polar-orthographic grayscale disc (7 KB JPEG, 9.6 KB base64, `MOON_NORTH_B64`/`MoonNorth`) cut from NASA's CGI Moon Kit `lroc_color_2k.jpg` (a GitHub copy, because the sandbox could not reach NASA's asset host; checked against the existing near-side map, 0.92 correlation, brightness matched). Lit from the left (the Sun) with the old night-side tone; eclipse tint kept.
  - It turns once per orbit: longitude 0 always points at the Earth (half-degree steps).
  - **8.48** adds the south view: from the Southern Hemisphere (view from above the South Pole) the Moon is a second 192 px disc (7.7 KB JPEG) seen from below its south pole, longitude 0 to the right and east clockwise, turning once per orbit the other way round, as the orbit is drawn. Tested headless at four angles and with the location set to Sydney.

### Test pass (8.36–8.61), added Dec 22: BUILT in 8.62 (69 partly)
- **52. Gradient style: remove the thin gray hand markers** (the gray hairline on each sweep's leading edge, `sweepRing`).
- **53. Radar style: halve the opacity of the filled black circle** (read as the dark scope disc behind the rings, `radarScope` `veil`: night 0.28, twilight 0.48, day 0.62).

- **54. Star info card: smaller star dot**, about the size of Neptune's dot on its card.
- **55. Stopwatch: lock the digits in position** (they jump; `renderSw`/`frame` write plain text; use fixed digit slots as `fixedDigits` does).
- **56. Stopwatch in landscape: laps beside the rest of the panel**, not below it (they drop off screen).
- **57. New lap animation.** Earlier laps slide down, then the new one pops in on top, so it is clear where it came in and that older ones are going below the fold.
- **58. Running timer/stopwatch readout on the clock screen:** lock the digits and the icons in position.
- **59. New timer/alarm/stopwatch generic icon (lower right): nudge up** so its bottom is on the location text's baseline (far left). The alarm bell, when shown, keeps its current alignment, clapper descending.
- **60. Timer icon, upper right of the clock face: an hourglass** that goes from full on top to full on the bottom over the timer's duration.
- **61. Floating clock: location text and alarm icon stay vertically aligned** as they drift (check; fix if not).
- **62. Edit alarms and edit timers: red circle with a minus, as in favorites** (the earlier trash-can idea is dropped). Cause found: `.apDelBtn` has the red circle, but `#alarmPage button{background:none}` overrides it (confirmed by computed style).
- **63. "Alarms ring by your phone's clock" → "your device's clock"**, wherever you are. Check for other "phone" wording.
- **64. Alarm bell (lower right) about 20% smaller.** It is 1.5x now (item 6), so about 1.2x.
- **65. Weather download alert:** after OK, don't show it again for an hour.
- **66. Solar System overhead view, new speed readout:** bottom-align it with the date and left-align it on the page. The smaller font is fine.
- **67. Tracker "fade out labels" setting:** make it a toggle, left-aligned on its line.
- **68. Dimmed pause button must pause on the first tap,** in the test bench full screen and in the Solar System tracker. Reported still failing after item 34 (8.37). Unconfirmed guess: iOS treats the first tap as hover because the controls change during the touch (see the 4.25 comment at `UI`). Check every tracker.
- **69. Clock to test bench and back: smooth transition,** the clock squeezing up to make room for the panel, no cut to black. Today `Bench.enter`/`exit` reload the page.

- **70. Alarm list in landscape with exactly 3 alarms: show there is more below.** Lay it out as with 4 or more: the first three rows, then a good part of the next item (here the Add alarm button), so it's clear the list scrolls. (Added Dec 22. Built in 8.63.)

- **71. Timer hourglass: restyle as a board-game sand timer** (like Boggle's). Two glass tubes of even width, straight sides, curved top and bottom, joined in the middle. As simple as possible at that size. Still empties top to bottom. (Built in 8.63.)
- **72. Timer hourglass goes to the right of the digits,** as the alarm bell does. (Built in 8.63.)
- **73. Solar System time-lapse speed: lock the digits** as the speed changes with zoom. (Built in 8.63.)
- **74. "Fade out labels" switch: to the right of the text** (8.62 put it on the left). The line stays left-aligned. (Built in 8.63.)
- **69 again (reported after 8.62):** still a black flash and an ugly redraw going to and from the test bench. Covering the reload with a picture is not enough; open and close the bench without reloading the page. (Not built. Marco: do it after 8.63 is stable.)

- **75. (BUILT in 8.83, sandbox, Dec 23; device test done (Marco, Dec 27))** Galilean moons on the clock face: compress their left-to-right spread. Cut the range in half, so the moons sit much closer to Jupiter.

- **76. (BUILT in 8.83, sandbox, Dec 23; device test done (Marco, Dec 27))** Settings, "Live weather on clock": remove the added subtext "Also in the info panel, above the forecast" (and the like). Not needed.

- **77. (BUILT in 8.77, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System: orbit paths a tiny bit dimmer.

- **78. (BUILT in 8.77, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System: the map inset fades off whenever the UI controls fade off, paused or playing (widened from “during time travel only”).

- **79. (BUILT in 8.77, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System: when the opening move finishes, wait 2 s, fade the UI controls in over 0.5 s, hold 5 s, then fade them off. Assumed until he says otherwise: the Time Travel control fades with them; after a skip tap they come in at once; later wake-ups keep today's timing.

- **80. (BUILT in 8.77, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System close X shows a blue highlight until the screen is tapped; it shouldn't. Likely cause (not confirmed on device): the shared tracker page code (`makePage`) focuses the X on opening, and the browser draws its focus ring. Keep the focus for keyboard users, show no ring after a tap or click; check the other tracker pages.

- **81. (BUILT in 8.77, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System: label by actual room, not a fixed cutoff. Today `liveNames` skips any planet whose orbit is within `ROOM` = 60 px of the Sun, even if a label would fit (at the end of the opening on his iPhone, Earth and Venus look like they have room). Drop or relax that rule and let the collision test decide, keeping labels clear of planets, Sun, controls and each other; hide only what doesn't fit.

**Decided (Marco, Dec 22):** no double-click reset on the location picker divider; the user picks the spot. Removed in 8.62.

**Published:** 8.36–8.65 went to main on Dec 22, about 10 p.m. 8.66–8.67 went to main about 10:12 p.m. (the "not published to main" notes below are from before that). What's new now carries 40 builds' notes (was 20).

### After publishing: test reminders (cleared, device test done Dec 27)
- The Update now link in Weather (can't be tested in the sandbox).
- The new mixed weather icons in the weather panel.
- The "Live weather on clock" toggle in the info panel.

- **8.62** (branch `sandbox`; not published to main): items 52–69, divider double-click removed. Headless checks only.
  - **69 is partial:** the page still reloads; a picture of the clock covers the load and fades. A true squeeze-up needs the bench to open without a reload (separate build).
  - **68:** play/pause now acts on the finger lifting; the iOS cause is still unconfirmed.
  - **62:** same cause would have hidden the red circles in both alarm and timer edit lists. **61:** no change; both already share one baseline in the code.
  - **Judgment calls:** the no-alarm icon shrank 20% along with the bell (64); 53 halved the scope disc, not the hub dot; the landscape stopwatch box is wider than the other tabs.

- **8.63** (branch `sandbox`; not published to main): items 70–74. Headless checks only.
  - **70:** with the screen-lock warning showing (Keep screen awake off), the list is taller than the space and is cut higher up, so the button isn't what peeks.
- **8.64** (branch `sandbox`; not published to main): item 69. The bench opens and closes in place; the panel slides (0.45 s) as the clock makes room. The 8.62 picture-over-reload is removed. Headless checks only.
  - A page loaded as the bench (`?bench`, or reloaded while in it) still leaves by reloading.
  - Judgment call: the night-dimming tip is now hidden while in the bench.
  - Possible edge: view choices changed inside a tracker while in the bench are not saved, but may linger until the next reload.
- **8.65** (branch `sandbox`; not published to main): timer hourglass narrower (asked Dec 22, about 9:50 p.m.). Glass width cut by about 18 %. Headless check only.
- **8.66** (branch `sandbox`; not published to main): Airplane is in the long-press animation menu on every face. Headless checks only.
  - Judgment calls: the quarter-hour flights stay Aviator only; on other faces the plane flies over the clock, in the same green.
- **8.67** (branch `sandbox`; not published to main): "Under development" banner on the ISS tracker's calendar tab (Marco: not working right, not fixing now; see V1 item 25). The tab still works as before. Headless check only.
- **8.68** (branch `sandbox`; not published to main): Animations setting note reworded to "Also trigger manually with a long press on the center of a clock face."

- **9.89–9.91** (published Dec 27 as 9.91; Marco, Dec 27): the favorites list (location picker and ISS passes tab) starts with "Add selected location to favorites", with the place's name under it. Passes tab: the yellow-dot place, or the clock's location (red dot) until another is chosen. Headless checks only.
  - Judgment calls: the row sits at the top of the list; the list stays open after adding; for a place already saved the row is grayed and reads "Selected location is a favorite" (Marco's wording, 9.91) (removing stays with the heart and the list's edit mode); it is hidden in edit mode; 9.90 (Marco): the empty list shows only the add row, with no "No favorites yet" line.

- **9.92** (published Dec 27; Marco, Dec 27): the ecliptic was nearly invisible in a Seattle twilight with thin cloud. It is now drawn on the sky (under the dial and hands), each stretch and the word taking walnut or cream from the sky right behind it; with the sun between about -6 and +3 degrees (easing to -10 and +7) dots go from about 34% to 80% and the word from 55% to 95%. Headless checks only (cloud bands did not render there).
  - Judgment calls: day and night strength unchanged; in twilight walnut takes over on a dimmer sky than for planet names, so the line can be dark low down and cream higher up.

- **9.93** (published Dec 27 in 9.96; Marco, Dec 27): drag to reorder favorites. Press and hold lifts a ghost of the row (45%), its place stays empty, the other rows part where it can be dropped, and it glides into the gap or back. Follows `lift`/`aim`/`openGap`/`release` in markdmackenzie/mbta-live-map (preview, 18411ea). Headless mouse and touch checks only.
  - Judgment calls: the add row now stays visible in edit mode (hiding it shifted the rows under the finger); 450 ms hold to start, 150 ms or a 4 px move once editing, as on the map.

- **9.94** (published Dec 27 in 9.96; Marco, Dec 27): the favorites add row is one line naming the place, "Add Lisbon to favorites".
  - Judgment call: a saved place reads "Lisbon is a favorite" (was "Selected location is a favorite"); long names wrap.

- **9.95** (published Dec 27 in 9.96; Marco, Dec 27): a close X in the upper right of the favorites list; Done replaces it while editing.

- **9.96** (published Dec 27 in 9.96; Marco, Dec 27): favorites list: right-click starts editing; Escape closes the list (the picker stays). Headless checks only.

- **Built 9.97 and published (Dec 27), closes TODO 102:** picked values, tabs and on switches show a 2px gold outline with no fill and white text, in place of gold fills; action buttons (Done, OK, Save) stay solid gold. Marco chose this over an 80%-strength fill and a gold-knob switch. Radio buttons keep a white center dot.

- **Built 9.98 and published (Dec 27):** two- and three-way settings have rounded corners inside their frame, so the gold outline is no longer cut off at the ends (Marco screenshot).

- **Built 9.99 and published (Dec 27):** the Time format row keeps room for its second line whether or not it shows, so its height and the label don’t move (Marco).

- **Built 10.00 and published (Dec 27):** the hour and minute pickers when setting a time (trackers and alarms) use the same pop-up menu as the time-lapse number. Also fixes a 9.97 bug, live in 9.97–9.99: the chosen number in those menus was dark text on no fill. The year and timer-length wheels keep the old wheel style (ask Marco).

- **Built 10.01 and published (Dec 27):** alarm editor had no clock or digits after a tracker was left (Show clock, Escape) with its time picker open; the alarm now takes them back when it opens. The bug is older than today (also in 9.92).

- **Built 10.02 and published (Dec 27):** Aurora: a gold dot at the tip of the hour and minute hands, as wide as each hand (Marco).

- **Built 10.03 and published (Dec 27):** the anemometer’s cups were drawn hollow side leading; they now travel rounded side first, as wind would drive them (Marco).

- **Built 10.04 and published (Dec 27):** Nixie: the seconds’ tubes and digits are the same size as the other four, keeping their pale color (Marco).

- **Built 10.05 and published (Dec 27):** Nixie: the seconds are white with a dark green outline, so they look the same size as the blue-outlined digits (Marco).

- **Built 10.06 and published (Dec 27):** Nixie: the seconds are white with a soft ice-blue outline, picked from ten options (Marco).

- **Built 10.07 and published (Dec 27):** Saturn (rings) and Jupiter (belts and moons) are turned to the ecliptic line as drawn, keeping their true angle to it, not to the horizon (Marco). Mars’s polar cap is still set against the horizon (judgment call: not asked for).

- **Built 10.08 and published (Dec 27):** the ecliptic’s dots and name are stronger in a dark sky, and the dots a little closer and larger; day and twilight unchanged (Marco).

- **Built 10.09 and published (Dec 27):** the dark-sky ecliptic of 10.08 pulled back a bit, about halfway (Marco).

- **Built 10.10 and published (Dec 27):** the dark-sky ecliptic one step fainter than 10.09 (Marco: “a little bit lighter”, read as less strong).

## Sandbox builds (agreed Dec 22)
The sandbox link is a private artifact, "Sky Clock sandbox build" (slug `446ac823-6733-4d75-8f9f-881262e9cc1a`, https://claude.ai/artifact/9T1YUroUdhvstiatvNhZMb). To update it: copy `index.html` from the sandbox branch to a working folder, add `<meta name="claude:search" content="...">` right after `<title>`, and republish with `publish_files` using the current `base_version` from `get_artifact`. Builds live on the `sandbox` branch; main only changes when Marco asks to publish.
Builds are committed to a branch other than main and delivered as a sandbox link. Not publishing keeps cost down. A sandboxed page may block weather and ISS network fetches (the CSP `fetch()` limit), so it shows layout and look, not live data. When Marco needs the full behavior he asks for a publish.


Judgment calls in 8.77: the Time Travel bar fades with the controls only while it just offers Time Travel (it keeps showing the date while playing or paused); the title and close X never fade; a skip tap brings the controls in at once; touching anything cancels the timed first showing and uses the usual 3 s. Names: in the headless test at his phone’s size Earth and Mercury now show, Venus and Mars don’t fit.

- **82. (BUILT in 8.78, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System: when the UI controls fade out, the orbit paths fade to about half their brightness; when the controls come back, they return to today's (8.77) brightness. Assumed until he says otherwise: the opening move and the 2 s before the controls first appear stay at today's brightness.

- **83. (BUILT in 8.78, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System: names that are showing don't start to fade while he is zooming, tilting, panning or otherwise interacting; the fade countdown starts after he stops. (Today `namesA` runs on a fixed timer from the tap: 2.5 s on, then 0.8 s out.) Assumed: it only holds names already showing; interacting doesn't bring up hidden ones. A name that no longer fits as the view changes still goes.

- **84. (BUILT in 8.79, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System: during time-lapse, names that are up (tag on, or after a tap) jump from one side of their planet to the other to avoid each other. Make it graceful: fade out where it is (still following its planet), then fade in at the new spot, about 0.4 s each way; no instant jumps. Same soft fade when a name has no room and drops out or returns. Add a short hold before it may move again, so it can't flicker back and forth. Cause: `liveNames` changes `st.side` and draws at the new side in the same frame.
  - Flicker report (Marco, Dec 23, names on): flickering once a second. Headless, pinned names: no changes at all over 5 s idle; during time-lapse at 1 year/s the inner names jump or blink many times a second (Earth laps the Sun once a second), so a cross-fade alone would still pulse. Waiting on him: playing or paused?

- **85. (BUILT in 8.79, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System, names kept on: after the opening, names flicker about once a second (his iPhone). Likely cause (found in code, the visible flicker not reproduced headless): in `liveNames` a name already at full (`want == st.a == 1`) takes the fade-OUT branch, so it dips every other draw and never settles (the page also never goes idle); a slow frame makes the dip up to 40%. Fix: change nothing when `st.a == want`. Same line shape in the controls' `ctrlA` and in `lblA` on another tracker (in main too): fix those as well.
  - 8.79 result (headless): paused, names and controls hold still and the page goes idle. During time-lapse at 1 year/s no name jumps; inner names that can't stay clear (Mercury, Venus, Earth at phone size) sit out until pause. Jupiter's moons `lblA` fix is in sandbox only; main still has it.

- **86. (BUILT in 8.82, sandbox, Dec 23; device test done (Marco, Dec 27))** Jupiter's moons: remove the reset button.
- **87. (BUILT in 8.82, sandbox, Dec 23; device test done (Marco, Dec 27))** Jupiter's moons and Solar System: move the names (tag) button to the right side, with the tilt buttons. (Solar System keeps zoom and reset on the left.)
- **88. (BUILT in 8.82, sandbox, Dec 23; device test done (Marco, Dec 27))** Jupiter's moons, opening move: a late name (Callisto) appears large, then snaps to a smaller size. It should appear at one size, shrink a little smoothly as the camera finishes, rest, then fade. Cause (8.81): the size shrinks with the zoom left since the name arrived, so a late one is still at the opening size when the after-opening drawing takes over at the smaller size. Fix: ease every name from its arrival size to the resting size by the end of the move.
- **89. (BUILT in 8.82, sandbox, Dec 23; device test done (Marco, Dec 27))** Solar System and Jupiter's moons: hide the orbit paths within 5% of edge-on. Read as: tilt of 4.5 degrees or less (5% of the 0-90 range). Proposed: fade them out over a couple of degrees rather than snap.
- **90. (BUILT in 8.82, sandbox, Dec 23; device test done (Marco, Dec 27))** Jupiter's moons: the Sun's glow at the foot of the page recedes as the tilt goes from overhead (90) to edge-on (0): only a tiny bit left near edge-on, none at all edge-on.
- **91. (BUILT in 8.82, sandbox, Dec 23; device test done (Marco, Dec 27))** Jupiter's moons tracker: Jupiter a solid color, no bands ("too cartoonish"). Assumed: the Red Spot goes too; moon shadows and Jupiter's shadow stay; Jupiter elsewhere (sky, cards) unchanged.
- **92. (BUILT in 8.83, sandbox, Dec 23; device test done (Marco, Dec 27))** Trackers, within 8% of edge-on (read as 7.2 degrees or less): when names are showing, show ALL of them, each centered below its own planet or moon, on its own row further down where needed so none collide. Assumed: both Jupiter's moons and Solar System; only when names are up; names ease into place (no jumps). Revised in 8.84 (Marco: stacked names too tight): names now sit well above and below the system with faint leader lines.
- **93. (BUILT in 9.03, sandbox, Dec 24; device test done (Marco, Dec 27))** Burn-in drift: up and down only, never left or right, for the clock and for the location text and alarm icon that drift with it (Marco, Dec 23: it doesn't look right when the clock isn't horizontally centered). The clock drifts between just below the middle of the screen and about a third of the way down, "because those compositionally look good." Source today: `Float.drift()` moves x and y in both `float` and `move` modes by only about 6% of the dial radius, so the new range is much larger. To settle before building: whether a spot the person dragged the clock to still applies (today `Float.user()` keeps x and y), and what happens in landscape and with the small clock.
- **94. (BUILT in 9.03, sandbox, Dec 24; device test done (Marco, Dec 27))** Recenter the clock at the moment the device switches between portrait and landscape, or the desktop window is resized (Marco, Dec 23; same area as 93). Note for the build: the clock's kept offset is `Float.user()` (`clockOffL` / `clockOffS`); `Float.center()` clears the current size's. Don't treat the small height changes from a phone browser's toolbars showing or hiding as a resize.
- **95. (BUILT in 9.03, sandbox, Dec 24; device test done (Marco, Dec 27))** The two faces with wind instruments (Aviator's windsock, Minutes' anemometer): keep each one always directly opposite the hour hand, traveling round the dial with it (Marco, Dec 23). Today `acrossFromHour()` (8.52) only picks the 9 or 3 side and fades across at 12 and 6. Read as: the object stays upright while its position circles; check it clears the numerals, the watermark and the hub at every hour.
- **96. (BUILT in 9.03, sandbox, Dec 24; device test done (Marco, Dec 27))** Earth and Moon tracker: cut the Sun's glow off at the divider line so it doesn't spill into the other half of the screen (Marco, Dec 23, iPhone screenshot, portrait). Read as: the glow stays below the divider, in the orbit view, and none shows behind the big Moon above. Check landscape too.
- **97. (BUILT in 9.03, sandbox, Dec 24; device test done (Marco, Dec 27))** Earth and Moon tracker: the small Moon on the orbit ring shows odd concentric rings and a notch at the top (seen on Marco's iPhone, portrait, full moon, Dec 23). Make it render cleanly. Cause not yet investigated.
- **98. (BUILT in 9.03, sandbox, Dec 24; device test done (Marco, Dec 27))** Aviator: make the big airplane about 20% faster (Marco, Dec 23). Read as the passing airliner (`CruisePlane`), not the second-hand jet, which has to keep time: its flight `DUR` goes from 4.25 s to about 3.5 s. Re-check that the second-hand jet still stops and catches up without the two touching.
- **99. (BUILT in 9.04, published Dec 24; device test done (Marco, Dec 27))** Radar face: the targets the sweep finds should visibly but very slowly move in some direction from pass to pass (Marco, Dec 24: they seem to be found in the same places). Today `BLIPS` only circle the center, at `v` = 0.0009–0.0021 rad/s at a fixed radius. Proposed: give each its own slow straight course across the scope, a few scope-pixels per pass, coming back in at the edge.
- **100.** (Marco, Dec 25; to-do, not to be built yet) First run: don't ask for device location until the app has explained why. Flow: splash, welcome, **Choose your clock**, picker, OK, daily-style question (Yes/No; its button no longer reads **Open the clock**), then a new location dialog: give permission so Sky Clock can show the live sky where you are, with OK/Next. Only then request location, so the system prompt appears for the first time. Open: whether the dialog is just information with OK/Next (Marco's placeholder for now) or asks Yes/No; if No, don't request location and use a pre-set place, implications still to be worked out. Then, on arriving at the clock, make a grand moment of the sky changing to the current location.
  - BUILT in 9.23 (sandbox, Dec 25): location is requested only after a heads-up card. Not built: the card for a declined prompt, and the “grand moment” sky change.
  - Today `Location.init()` requests location at first launch, so the system prompt can appear over the splash; until then the clock shows the time zone's city.
- **101.** (Marco, Dec 25; to-do, not to be built yet) Regent face: needs some pizzazz. Replace the second hand (the short gold arc riding the minute ring) with a more interesting orbiting object in the Regent style: gold, Roman numerals, old-time sophistication. Candidates sketched Dec 25: crown, fleur-de-lis, sun with a face, sapphire in gold, gold coin with an invented monarch’s head. Marco chose the coin. BUILT in 9.14 (sandbox): coin centred on the dial edge as second hand, smaller second coin at the hub; awaiting his review.
- **102.** (Marco, Dec 27; to-do, not to be built yet: first finish and publish what's already asked for) Soften the gold on secondary controls. Toggles, two- and three-way segmented settings (settings panel and elsewhere), tab controls and radio buttons use the same strong gold as the primary action buttons and compete with them (Done, and the like). Do a pass over all of them with a quieter gold, perhaps with some opacity. **DONE in 9.97.**
- **103. DONE in 10.13 (Dec 27).** (Marco, Dec 27) Escape closes dialogs throughout the app, as is conventional. Replaces his earlier "never Escape" rule. Today the `Esc` module swallows the key for everything registered with it (8.32). Done so far: the favorites list (9.96). Outside taps are a separate rule and unchanged.

- **Built 10.12 and published (Dec 27, from the transit map chat, at Marco's request):** the splash card no longer jumps after it appears (`window.introUp`: hidden until its font and the screen size settle, 800 ms at most, then pinned); the first run's card opens at full size. **Live 10.12 is 10.10 plus this fix only; 10.11 is not in it.** The `sandbox` branch has both, also numbered 10.12, so **its next build must be 10.13 or later** or devices on the live 10.12 won't see an update. The sandbox page was not updated.
- **Built 10.11, sandbox only (Dec 27):** Aurora’s gold hand tips are twice as wide (hour and minute); Mars’s polar cap is turned to the ecliptic line, like Saturn and Jupiter. Judgment call: the cap keeps Mars’s real axial tilt to the line, so it can lean from square by about 25°. Headless checks only (Mars itself not seen close up).

- **Device tests (Marco, Dec 27):** everything built through 10.12 that was waiting is marked device tested.

- **Built 10.13 and published (Dec 27), closes TODO 103:** Escape does what Cancel, X, Done or Show clock does, one layer at a time (menus, pop-ups, settings drawer, then the screen under them); unsaved changes are dropped with no prompt; an offered update counts as Later; ringing alarm, ringing timer and missed-alarm notice ignore it. Publishes 10.11 too. Headless checks only.

- **Built 10.14, published in 10.15 (Dec 27):** faint made-up stars in the upper corners, where no point of the real sky projects (Marco). Judgment calls: fainter and smaller than real stars, thinning out over the edge of the real sky; fixed places; no names, taps or twinkle; they come out as the sky darkens, a little after the bright stars. Headless checks only.
- **Built 10.15, published in 10.15 (Dec 28):** (1) Corner stars turn with the sky, when the view swings round and as time passes (Marco: still ones looked broken). Judgment call: each moves sideways as a real star at its height does, a little faster than that right at the top, fading at the inner edge of its corner. (2) First run: "Yes" on the once-a-day question is solid gold again (Marco); 9.97's outline rule had caught it. Headless checks only.
- **Built 10.16, sandbox only (Dec 28):** five new faces (Marco picked them from six ideas, all but Thread): Cast, Fireflies, Mist, Prism, Ripple. Mist is wiped by the second hand (Marco). Judgment calls: Cast's shadows come from the sun, else the Moon, else none; Prism's spectrum likewise and it has a thin second hand; Fireflies has no second hand; Ripple drops a small ring each second and a lasting one every fifth. Headless checks only.
- **Built 10.17, sandbox only (Dec 28), Marco's notes:** Fireflies: the circling firefly is the second hand (he is not sold on the face). Mist: beads clear between twilight and night so they don't pass for stars. Prism: glass hands with thin white edges, rainbows leaving them away from the sun. Ripple: no second hand, softer rings, a small leading dot. Cast: lit from behind, shadows fall forward onto a glass pane. Also: the corner temperature uses the font's natural digit spacing (no fixed slots).
- **Built 10.18, sandbox only (Dec 28), Marco's notes:** Fireflies dropped (removed). He wants another face with moving, perhaps biological, elements; four ideas shown as mockups, none built (ants, amoeba, koi, paramecia). Prism: only the hour hand is glass, longer rainbow, no incoming white beam, plain minute hand. Ripple: leading dot removed. Cast: restored to the 10.16 version (shadows behind the hands).
- **Built 10.19, sandbox only (Dec 28), Marco's calls:** Mist's drops slide slowly down, each at its own speed (still clearing away by night). The lab (in the build, `hidden:true`, for further development): Folio, Forum (`regent`), Rose Window, Spotlight, Station, plus Pebble and Statement. 27 faces in the picker.
- **Built 10.20, sandbox only (Dec 28):** secret switches, both three quick taps: the word SIZE in the style picker shows or hides the lab faces (saved as `labStyles`; they join the daily random style while shown); the build line replays the first run (was five). Keep them out of public release notes.
- **Built 10.21, sandbox only (Dec 28):** Mist's second hand reaches the fog's edge.
- **Built 10.22, sandbox only (Dec 28):** the triple tap on SIZE now cycles three lists: faces in (27), all (34), lab only (7); `labStyles` 0/1/2.
- **Built 10.23, sandbox only (Dec 28):** new lab face `pure` (name is a placeholder; he may pick a better word): white hour and minute hands with rounded ends and a hairline black edge, a dot for the seconds, no marks, dial or signature. Lab now holds 8.
- **Built 10.24, sandbox only (Dec 28):** Pure's edge is a faint gray, and the two hands are one shape with one edge (he said it looks great before these two refinements).
- **10.25, published (Dec 28):** 10.16 to 10.25 went live together. The minimal face is named Zen (id `pure`), in the lab.
- **Built 10.26, sandbox only (Dec 28):** Ripple's hands and marks are a light silvery blue. New lab face `koi`: one koi swims the seconds beneath the hands, four fainter ones drift slowly under the water (not photo-real, not cartoony: his words).
- **Built 10.27, sandbox only (Dec 28):** Marco called Koi gorgeous. Drop shadow removed (didn't work for him); a gently shimmering surface with slow rings, and a wake behind the seconds koi. To watch: drawing cost on the phone (about 6x Bubble's in a headless test).
- **Built 10.28, sandbox only (Dec 28), his notes on Koi:** no hour marks, a hairline circle; wake only astern; lighter shimmer; one edge round both hands; deeper koi swim long straight runs; they keep their see-through look but an upper one now hides a lower one (fins stay gauzy). He calls it "a really lovely clock".
- **Built 10.29, sandbox only (Dec 28):** Koi's water is flat to the white line (it looked like a crystal ball); dark blue hands with a white edge; Koi moved out of the lab into the picker (28 faces, 36 with the lab).
- **Built 10.30, sandbox only (Dec 28):** Koi's hand edge now matches the rim (fine, faint). Flagged to him: dark blue hands are hard to read on the night pond.
- **Built 10.31, sandbox only (Dec 28):** Koi's hands are a deep aquamarine matching the water, a step lighter at night so they stay readable.
- **Built 10.32, sandbox only (Dec 28):** Zen has a very thin, faint white rim for structure (his ask).
- **Built 10.33, sandbox only (Dec 28):** Koi: a tap on the pond sprinkles flakes; all the koi come up to eat, then go back (the second's koi is off its mark for about ten seconds). A tap on the pond no longer wakes the labels on Koi (judgment call). Ripple: one outline round both hands.
- **Built 10.34, sandbox only (Dec 28):** Koi rise to the surface (larger, clearer) and open their mouths to eat (his ask). Fixed his bug: fish broke apart after eating (the body folded where the head backed up); bodies are now jointed chains.
- **Built 10.35, sandbox only (Dec 28):** Feeding koi stay inside the rim (he likes the thrashing; bodies went outside the clock). Food lands further in, heads turn back early, tails slide along the edge, and fish drawing is clipped at the rim.
- **Built 10.36, sandbox only (Dec 28):** Lots of surface splashing while the koi feed (his ask): spray, broken foam and rings at each bite and around thrashing tails. Some drops fly past the rim (his follow-up); fish, rings and foam stay inside.
- **Built 10.37, sandbox only (Dec 28), his notes:** splashing was too heavy, too white, too round and built into a crescendo. Now one splash per sharp turn or tail swipe (the tail visibly flicks), drawn as flung ropes of water and slim drops. Added four little koi (about a quarter to a third size) that feed too. To watch: drawing cost on the phone with nine fish.
- **Built 10.38, sandbox only (Dec 28):** Koi: ripples where splash drops land, where fish break and leave the surface and while they stir it; splashes one notch up; one big and one little fish removed; calm pond draws 20 frames a second (10 dimmed), shimmer redrawn 10 a second.
- **Built 10.39, sandbox only (Dec 28):** Port Ludlow, Washington added to the built-in city list (CITIES).
- **Published 10.39 (Dec 28):** builds 10.26–10.39 are live.
- **To-do 104 (Marco, Dec 28; BUILT in 10.40, sandbox only):** In the long-press menu at the center of the clock, add a third item directly under Random (after Choose clock style and Random): Large, a two-way arrow, Small. One tap immediately switches the current clock between large and small (ClockSize).
- **To-do 105 (Layers menu): moved to V1** (Marco, Dec 28): see V1-NEXT.md item 30.
- **Built 10.41, sandbox only (Dec 28), bug he reported:** after picking a style in View all, OK kept the old clock. Found: the tile tap's click fell through to the style picker underneath (‹ ›, Size, Seconds, Cancel). Fixed with Ghost.arm in AllStyles. His exact symptom (new style shown, OK restores the old) was not reproduced; watch for it.
- **Published 10.41 (Dec 28):** builds 10.40 and 10.41 are live.
- **Built 10.42, sandbox only (Dec 28):** Koi: the fish at the surface pushes a ripple ahead of its nose and leaves a wake as it swims. Checked in stills only; motion needs his eye.
- **Built 10.43, sandbox only (Dec 28):** he found 10.42's wake far too busy ("like radar"): scaled back about 70% to a faint dimple, two soft short lines and a rare ripple. Zen: the minute hand flares, briefly, into the hour hand's width where they meet.
- **Built 10.44, sandbox only (Dec 28):** 10.43's ripples were invisible to him; brought back to about a third of 10.42. Zen joint curve radius 2.2 to 7, both sides (he marked a screenshot).
- **Built 10.45, sandbox only (Dec 28):** he asked for only the minimum curve at the Zen joint (radius 7 to 2.5), and brought Zen out of the lab into the main styles.
- **Built 10.46, sandbox only (Dec 28):** he wants the surface koi to disturb the water continually and smoothly: separate ripple rings replaced by one flowing V wake. Zen joint curve now shrinks at narrow angles (he marked a webbed crotch).
- **Built 10.47, sandbox only (Dec 28):** Zen, his new approach in place of the joint curve: minute hand one width with matching round ends; hour hand tapers from that width at the hub to its old width at the tip.
- **Built 10.48, sandbox only (Dec 28):** surface koi: side lines at about 55% of 10.47, and gentle ripples left by each tail swish.
- **Built 10.49, sandbox only (Dec 28):** Zen: hour hand the same width as the minute hand, ending in a disc the size of its old round end.
- **Published 10.49 (Dec 28):** builds 10.42 to 10.49 are live.
- **Built 10.50, sandbox only (Dec 28):** Folio (day, date) and Pebble (month, date) back in with 3 o'clock windows; 24 Hour shows the date toward the 6; windows turn like a drum from midnight to 00:02; Ripple's hands and hour marks much finer.
- **Built 10.51, sandbox only (Dec 28):** 24 Hour: date the same size as the hour numbers, regular weight.
- **Built 10.52, sandbox only (Dec 28):** figures in the date windows and on 24 Hour centered by their ink (checked with Oswald loaded).
- **Built 10.53, sandbox only (Dec 28):** Arc: the curved box reads day, date, time (TUE 12/29 5:42 AM), pointer at its middle.
- **Built 10.54, sandbox only (Dec 28):** Celestial: the date in gold, unframed, about 60% of the way out toward 3.
- **Published 10.63 (Dec 28):** 10.60–10.63.
- **Built 10.63 and published (Dec 28):** snow lands wherever rain plinks, a standing rule. Fixed the frame error in 10.60-10.62's new rain targets (live was never affected).
- **Built 10.62 and published (Dec 28):** rain splashes off Pebble's and 24 Hour's dates, LED's shuttle, Aviator's plane, Bauhaus's second-hand ball and Odometer's frame.
- **Built 10.61 and published (Dec 28):** some rain and snow lands on the koi pond (ripples, small splashes); rain plinks off Sputnik on LCD.
- **Built 10.60 and published (Dec 28):** rain splashes off Folio's day and date windows (rain only, no snow).
- **Published 10.59 (Dec 28):** 10.58–10.59.
- **Built 10.59 and published (Dec 28):** Prism, Jump Hour and Rotor in the lab (30 faces in; Mist stays). Jump Hour and Rotor are first drafts, to improve or remove later.
- **Built 10.58 and published (Dec 28):** two faces after 1970s watches Marco saw: Jump Hour and Rotor. Awaiting his reaction.
- **Published 10.57 (Dec 28):** 10.50–10.57. Arc is back to showing just the time.
- **Built 10.56 and published (Dec 28):** a tap during the opening jumps to the finished clock; Celestial date in Cormorant Light; Arc day and date on a second line under the time (Marco is trying it before deciding whether to keep Arc's date).
- **Built 10.55, sandbox only (Dec 28):** Arc: day and date the size of AM/PM, no slash (TUE 12 29 5:42 AM).
- **Built 10.64 and published (Dec 29):** no splash or build-out when returning after iOS unloads the app (session marker; to be tested on the iPhone). Star card diameters: Vega 2.6, Rigel 74, Adhara 11, Acrux 6.8, Deneb 140 with distance 2,000 ly. Judgment calls: the splash still shows after tapping Update; in a browser tab, a refresh now skips it. If iOS drops the marker, the fallback is a 12-hour window (not chosen).
- **Device test (Marco, Dec 29):** everything through 10.63 is good. He is watching 10.64's splash fix.
- **Built 10.65 and published (Dec 29):** hummingbirds redrawn (Marco asked for more realism). Judgment calls: five real species replace the random colors; drawn half again as large; wings blur with one visible blade. Checked in headless Chrome; motion not watched on a device.
- **Built 10.66 and published (Dec 29):** swipe up from the bottom center opens the panel in both orientations (Marco agreed to the recommendation). Judgment calls: strip 240 px wide, reaching 90 px above the home indicator; a drag starting there no longer moves the clock; opens on Info + Weather; closing unchanged. Needs his iPhone test for the strip height.
- **Built 10.67 and published (Dec 29):** Koi no longer gets the fog the second hand wipes (Marco: its edge looked like a line the fish pushed). Judgment call: the whole fog layer is off on Koi, not just the wiping; rain and snow on the glass are unchanged.

- **Built 10.68 and published (Dec 30):** a drag or swipe anywhere enlarges the two divider handles (clock/panel; globe/details, which the ISS tracker shares) to 8 x 60 px, then they shrink 1.5 s after the finger lifts. A tap does nothing. Judgment calls: the 60 px length, the brighter color and the 1.5 s. Checked headless in portrait and landscape; not on a device.

- **Built 10.70 and published (Dec 31):** new face **Susan** (Marco): zodiac signs for the hours, a streaking comet for the second hand. Judgment calls: Aries at 12, clockwise (Cancer at 3, Libra at 6, Capricorn at 9); signs drawn as strokes, not emoji; gold wheel with two thin rings; comet rides just outside the wheel with a tail about a third of the way round; listed after Celestial. Checked headless day and night, not on a device.
