# Sky Clock — V1 items built after the to-dos

_Bucket 2 of 3. These are in V1, and are built after the `TODO.md` batches (all 41 of those are now built and device test done (Marco, Dec 27)). Items 1–7 were here first; items 8–19 were pulled in from the wish list on Dec 22 (Marco's triage). Items marked **needs definition** need Marco's input before any work. The others: `TODO.md` (queued fixes, in batches) and `WISHLIST.md` (triage later). Nothing here gets built until Marco says go. Publishing is off unless Marco asks (see TODO.md)._

**V1 means version 1 of the iPhone app** (Marco, Dec 28). What comes after it goes in `V1.1-NEXT.md`.

## Waves (Marco, Dec 22; item numbers are unchanged)
- **First wave:** 2, 3, 4, 7, 13 (sequence to be agreed)
- **Second wave:** 1, 9, 11, 12, 17
- **Third wave:** 5, 6, 8, 10, 15, 16, 18, 19
- **Done:** 14 (iPad)

1. **Immersive test bench, full screen** **Done (Marco, Dec 28).** (built alone). Marco wanted design ideas from Claude first.
   - Only the clock face, the date and time, and a TEST BENCH label are visible. The label is always present, playing or paused, perhaps in a small semi-transparent box over the sky.
   - Controls (exit full screen, pause, close, speed) fade during time-lapse playback. A tap brings them back for a few seconds. When paused, all controls show.
   - The date and time always show.
   - The sky runs edge to edge, with no mismatched top or bottom banners. The clock fills the screen without colliding with the status bar or the home indicator.

2. **Aviator clock: cruising plane every 15 minutes.** **Built 8.54; see below.** (Changed from 5, Dec 22.)
   - When the second hand passes 3, every 15 minutes, a plane crosses the screen as seen from just above its plane of travel, left to right or right to left, with very little change in altitude. It moves from deep foreground into the far distance, or from the far distance toward the viewer, sometimes vanishing in the distance. One of the four variations at random each time.
   - The topmost point of its path is between 15% and 35% of the way down the screen.
   - If it's on a collision course with the second-hand plane, the second-hand plane slows to a stop, lets it pass, then speeds up to double speed to catch up to where it should be, easing back to normal.
   - Doesn't run while the clock is dimmed.
   - Two images are enough: plane moving forward, plane moving back (flip horizontally if needed). Make them from the existing second-hand plane. The cruising planes carry the same lights: red, green and strobe.
   - Add an airplane entry to the animations menu.

3. **Aviator clock: windsock.** **Built 8.50; see below.** A realistic illustration with a 2- or 3-frame animation showing wind direction and relative speed. The pole extends upward from just above the 6, with the flag blowing comfortably below the watermark text. The flag fully extended is no longer than two thirds of the distance between the numbers on the clock.

4. **Minutes clock face: anemometer.** **Built 8.51; see below.** In the top half of the dial, its pole extending upward from the clock hub. Metallic look, animated.

5. **New clock style: Gradient.** Spec from Marco, Dec 22 (replaces 100% to 20%): three plain line hands and a hub (hour thick and short, minute medium, second thin and long). Each hand fills a disc of its own radius with an angular gradient, 50% to 15% opacity, "wiping it away" as it goes; three colors that work together; decide how overlaps combine. Sketches in `tools/style_sketches.html`. Decided Dec 22: strongest just behind the hand (trail), 50% down to 3%, unstacked (each disc covers the larger one). **No hands** (Dec 22, replaces the three line hands and hub): each sweep's leading edge is the hand, marked by a medium-gray hairline. **Built in 8.61** with the later per-lighting settings from the test bed (TODO 50).

6. **Cursor scrub across the app.** Check every control and make cursor changes consistent (pointing hand, open hand and default arrow are mixed now). The zoom-control cursors are fixed earlier in `TODO.md` item 39.

   - **Audit, Dec 22 (no code changed; from source and a desktop headless check of each screen's first view).** Proposed rules: pointing hand = click; open hand, closed while held = drag or flick; resize arrows = dividers; arrow = nothing to do.
     Mismatches: (1) date, time and speed dials show ew-resize, should be grab/grabbing (do with to-do 47); (2) alarm time dial's draggable hands: no grab; (3) floating clock can be dragged: no grab; (4) number popup wheel and Solar System view: open hand never closes; (5) ISS globe: never closes while dragging, and Passes mode shows an arrow over tappable globe and map; (6) location divider uses row/col-resize, side-panel divider ns/ew-resize: pick one pair; (7) weather sliders have no cursor rule.
     Fine: buttons, rows, chips, toggles, close buttons, location globe. Not checked: menus, stats chart, popups.
   - **BUILT in 9.09 (sandbox, Dec 25); device test done (Marco, Dec 27).** Re-audited headless on desktop. Changed: (1) dividers all use col/row-resize (the info panel's used ew/ns); (2) time-lapse date, time and speed dials: open hand, closed while held (were left-right arrows); (3) number wheel, test-bench weather sliders, favorites rows in edit mode, style picker's swipe area: open hand, closed while held; (4) clock screen: open hand over the draggable clock, closed while dragging; pointing hand over the alarm bell and timer tabs; (5) alarm dial: open hand, closed while dragging, pointing hand on AM/PM; (6) Jupiter's moons: open/closed hand (was up-down arrows); Earth–Moon closes while dragging; Solar System stays open hand after release; (7) ISS tracker: pointing hand on the globe when a click brings you home, open/closed hand with the hand tab, plain arrow elsewhere.
     **Judgment calls:** a drag surface counts as a drag even if only one direction moves it; the performance readout and empty sky keep the plain arrow. Not swept: the update notice, confirm and missed-alarm pop-ups (their buttons get the pointing hand from the global button rule).
7. **Stopwatch, timers and a world clock** (moved from the wish list Dec 22). Stopwatches and timers, and a way to look at favorite places and their times, matching the World Clock in the iPhone Clock app. The world clock list is the same list as the favorites in the location picker. TODO item 23 (floating clock) already plans for timer and stopwatch icons beside the clock.
   - **World clock, decided Dec 22 (not built):** no separate screen or icon. The location picker's favorites are the world clock list: each shows its local time next to the city name, and whether that is today, tomorrow or yesterday. The entry point is the location name. Entry point for timers and stopwatch: still open.

_Pulled in from the wish list, Dec 22:_

8. **Style pass.** **Done (Marco, Dec 27).** One look and one shared component for pop-up menus (the vertical lists, some scrollable), then the other control families. Do it with the UI consistency audit from 7.86 (~70 findings, 19 style rules, 12 decisions; project doc claude/sky-clock-ui-consistency.md). Suggested timing: after the native-app work, before the App Store screenshots. **Needs definition.**

    **Re-check at 9.61 (Dec 26):** (a) pop-up menus come in three designs: value menus (`.spMenu`: 32 px rows, 12 px corners, gold selected), the long-press menu (`#whimMenu`: square full-width rows) and the alarm menu (`#apMenu`: 40 px rows, 10 px corners, another background); (b) the selected choice looks different on alarm tabs (gold tint), style picker segments (white tint) and ISS tabs (gold ring); (c) the About title is white and left-aligned where other page titles are gold and centered; (d) small corner radii vary, 7 to 10 px. Not checked: Settings panel, confirm and update dialogs, alarm editor, date and time pop-ups, landscape.

9. **Alarms and time zones.** Alarms use floating local time (5.85), and the alarm dialog says so (8.59, to-do 48). **Decided Dec 25 (Marco): that is enough; no pinning an alarm to a time zone or city.** Left, with the native app (required for V1, see the release plan): re-schedule dated alarms on app open and on a time-change notification.

10. **About page cleanup, with a Credits section.** **Built 8.97 (Dec 23), approved draft; still to check: license wording and any unlisted source.** Credits fixed and published in 8.98. Still open before any commercial release: Open-Meteo’s free API is non-commercial only. Marco: the art graphics need no credit.
    - A list of everything in the app, each feature with a brief, elegant value line: what's there to check out if you're curious. Not a how-to, no detail.
    - Model: the original entries (a bullet and one sentence, roughly 30–40 words by Marco's guess, consistent length and rhythm). The newer, longer descriptions are unnecessary.
    - Page order: a one-paragraph description of the app at the highest level (shorter than today's), then the features under 5–10 group headings, then Credits at the very bottom.
    - Credits: every source we must or should acknowledge (NASA imagery and maps, map data, the other data sources).
    - Maker's credit: "Mark MacKenzie, with help from Claude" (spelled as elsewhere in the project).
    - Claude's draft is in `ABOUT-DRAFT.md` (Dec 22), waiting for Marco's review; not built.

11. **Refactor the Solar System tracker.** Four views is too many. Marco has ideas; go into detail when the time comes. **Under discussion (spec talk, Dec 22); not ready to build.** Covers the Solar System, Jupiter's moons and Earth–Moon trackers.

   **New direction (Marco, Dec 23): one view, no side view.** Sun alone and big; steady five-second pull-back from overhead, each planet arriving with its label (2 s, then fades), tilting to rest 15–20° above the plane, Pluto's orbit just fitting. **8.70 (branch `sandbox`) is this animation only, for tuning;** interactivity is postponed until the animation is right. It replaces the two-view design below.

   **Jupiter's moons (Marco, Dec 23; not built):** to work exactly like the Solar System tracker as it ends up, except no zooming in or out. Supersedes the "same two views and tilt" note below. Confirmed (Dec 23): no pan and no map inset either; it keeps the opening move, tilt, tap for names, keep-names-up, reset and time travel.

   **Jupiter's moons: BUILT in 8.80 (sandbox, Dec 23), device test done (Marco, Dec 27).** Judgment calls: it replaces both old views (the separate view from Earth is gone; full side tilt is that view); the camera starts 60° round and lands facing from the Earth, so west is right as in the sky; true scale, so Jupiter is small at rest; dragging up/down tilts; in short landscape the scale changes with tilt so Callisto's orbit stays on screen; "To Earth" arrow comes and goes with the controls; names-kept-up is remembered separately; speed stays 2 hours per second. (8.87: what the two pages share now lives in one `Tracker` module in the source: camera pacing and projection, when controls and names show, and the live names including the edge-on layout. Earth–Moon should use it; its opening move and gestures can be its own.) The old centred branch of `galileanSVG` is now unused.

   **Earth–Moon: BUILT in 8.88 (sandbox, Dec 23), device test done (Marco, Dec 27).** His spec: Moon alone, pull back past Earth, rise; then the pair slides down and the phased Moon comes in above or beside, somewhat smaller; tilt, and swing the camera all the way round outside the Moon's orbit, the Sun coming into and out of view; no zoom. Judgment calls: rests 30° above the Moon's orbit; big Moon always shows the view from Earth; a reset button; drag sideways swings, up and down tilts; the facts line stays; bodies not to scale; southern users still see it from the south. Marco wants to judge whether the swing earns its place.

   **8.81 (Marco, Dec 23):** Jupiter's labels differ from the Solar System's: all four show as their moons arrive, stay through the move and fade out together; places are chosen for the resting view so none collide there. Judgment calls: 1 s hold at rest, then 0.8 s fade; names shrink only to the normal tap size.

   **8.76: interactivity built (Marco's spec, Dec 23).** Judgment calls: one finger or mouse drag pans, two fingers up/down (or Ctrl/right drag) tilts; the two tilt buttons sit upper right, zoom, names and reset upper left; a tap (also the skip tap) shows only names that fit, for about 2.5 s; a name needs an orbit of at least 60 px; "keep names up" is remembered; reset returns to the opening move's final view; time travel is back and the old "Fade out labels during playback" switch is gone from this page (the keep-up button does that job); replaying the opening move means reopening the page.

   **Solar System: BUILT in 8.69 (Dec 23; branch `sandbox`, not published), device test done (Marco, Dec 27)ing.** Marco said "go with your picks": distances compressed (square root) in both views; landscape stacks side over overhead like portrait; full-screen button, corner inset and the side views' slide-to-center dropped. Jupiter's moons and Earth–Moon are not built.
   Judgment calls: first-visit entry about 2.7 s, later about 1.4 s; reduced-motion setting skips it; drag up flattens the overhead view and the tilt slider (upper right) goes the same way, flat at the top; reset restores zoom and tilt; the inner-planets view's Moon is gone with that view; in short landscape windows the side view is wider than the overhead view.

   **Marco's description, Solar System:**
   - Opens on the side view of the full system, with labels, centered. It slides to the top, and a copy folds forward and down (opacity 0 to 100) to become the overhead view beneath it. Two views instead of four.
   - One zoom gesture or control drives both views, with a reset.
   - The overhead view tilts on the x-axis, from 90° (overhead) down to about 20°. Tilt doesn't change the side view.
   - The animation reruns on every entry. Using the zoom controls before it ends jumps to the end.

   **Jupiter's moons:** the same two views and tilt; zoom probably not needed.

   **Earth–Moon:** starts on the Moon alone; a copy comes forward and below, and a 3-D move pulls back, shows Earth in the foreground, then tips into the overhead view of Earth, Moon and Sun glow. Tilt works on the final view. Maybe let the user change where the Sun appears.

   **Claude's comments:**
   - The fold is the tilt control running by itself, so the animation explains the control.
   - With the inner views gone, zoom (centered on the Sun) has to show the inner planets: at full scale Earth's orbit is about 2% of the radius. Labels appear as room opens.
   - The side view is a thin band (orbits nearly flat), leaving room for the overhead view.
   - Jupiter's side view is roughly the telescope view.
   - Earth–Moon can be one camera move: start at Earth looking at the Moon, pull back, rise overhead.
   - The date fixes the Sun; instead, let the user swing the viewpoint around Earth and Moon.

   **Open questions for Marco:**
   1. Answered (Dec 22): any touch skips the animation to its end.
   2. Answered (Dec 22): a shorter one after the first visit. The first shouldn't be long either: beautiful, elegant and efficient.
   3. Answered (Dec 22): drag up and down tilts, pinch zooms, the Sun stays centered (no panning), plus visible controls for both tilt and zoom.
   4. Answered (Dec 22): yes, the Moon alone stays on top, showing its current phase.
   5. Answered (Dec 22): stays not to scale.
   6. Answered (Dec 22): yes. With two views on screen, they stay in sync under all circumstances, including time-lapse.
   - Agreed (Dec 22): in Earth–Moon the Sun stays where the date puts it; the user swings the viewpoint around Earth and Moon instead.
   - All questions answered; no build until Marco says go.

12. **Replace the time-travel thumbwheels.** **Done (Marco, Dec 27).** The horizontal ridged wheels in the time travel Settings panel (date, time, time-lapse speed) are too skeuomorphic. Wanted: a more authentically digital control (a plain scrubbable timeline or tick ruler, a slider with a value readout, drag-on-the-number). Mockups first, then a pick. The shared number wheel (`NumWheel`) used in the alarm and the bench may want the same look.

13. **Tap a star's name for an info overlay.** **Built 8.49; see below.** Planets open an info panel when you tap their names, but stars like Sirius do nothing, and people don't know the difference. Wanted: tap a star name, get an overlay with minimal information. **Defined Dec 22 (first wave):**
    - Name; "Star · in <constellation>" (as the planet panels read, "Planet · in Leo"); brightness (magnitude); distance in light-years; diameter relative to the Sun (as "about 660 million miles – 760 × the Sun" (km when units are metric). No "up now" line.
    - A small to-scale drawing of the Sun beside the star.
    - One decimal under 10, round numbers above. Double stars give the main star's size.
    - Facts built in (95 named stars), no network; check against a reliable catalog when building.

14. **iPad** (first of the ambient screens). **Done** (Marco, Dec 22).

15. **Android app:** moved to V1.1 (Marco, Dec 28); see `V1.1-NEXT.md`.

16. **Performance pass.** Glass rework; Safari composite slow paths; skip redrawing still ink; slower background repaint.

17. **Finish the consolidation pass.** Open items in project doc claude/sky-clock-consolidation-audit.md (network: shared forecast fetch, one geolocation flow; medium risk: one rise/set solver, Escape/overlay stack, shared orthographic projection, label placer, glow helper; low-value helpers), then a second independent audit of the cleaned code.

18. **Update the "Sky Clock: app description" doc** (it still describes 5.98).

19. **Data export** for exact Dec 10 prompt and word counts.

20. **ISS tracker: landscape layout tweak.** **Closed Dec 25:** Marco looked and it looks good; no change.
21. **Tap targets (audit, Dec 22). BUILT in 9.01 (larger invisible tap areas); nothing left unless Marco finds one.** Phone-size headless check (390×844, portrait; HTML controls only, not canvas-drawn ones or landscape) against Apple's 44×44 pt guide: close X and heart 32×28; play and full-screen 34×32 or 34×34; test bench chips about 28 tall, toggles 20; alarm day buttons 17 tall; alarm switches 30 tall. Proposal: enlarge the touch area without changing the look, alarm day buttons first; design to-do 46 to 44 pt. **Built in sandbox 9.01 (Dec 23); needs Marco's device test.** The panel drag handle (24 tall) was left alone.
22. **Offline and failed data (audit, Dec 22, source only).** Weather, About and History show a message. Gap: ISS orbit data falls back to saved or built-in elements with no note found, so passes could be wrong when stale. Small: location search offline says "(online search unavailable here)"; "here" reads oddly. **9.01: the city-search message is reworded.**
    - **Decided (Marco, Dec 22):** yes, when fresh orbit data can't be fetched, the ISS passes list says the times may be off, with a short line showing how old the data is.
23. **Saved settings and wording (audit, Dec 22, source only).** Most choices are saved. No saved key found for time-lapse speed or zoom levels (may be intended; Marco to say). One British spelling in a style note, "Primary colours, geometric" (not seen displayed). "click" appears only in desktop location help. **9.01: the spelling is fixed.** Time-lapse speed and zoom saving still for Marco to say. **Decided Dec 26 (Marco): do not save time-lapse speed or zoom. Closed.**
    **Closing behavior passed** (source only): the outside-tap closers found are the number wheel, dropdown menus and the knob long-press menu; decide whether the knob menu counts as a value menu.
    - **Decided (Marco, Dec 22):** time-lapse speed and zoom levels are not remembered after a reload. The knob's long-press menu keeps closing on an outside tap.

24. **Repeat dialog: better landscape layout.** (Marco, Dec 22.) **BUILT in 9.51 (sandbox, Dec 26): calendar right, the rest left; Series: how often left, Starts, Ends and summary right. device test done (Marco, Dec 27).**

25. **ISS tracker passes (calendar) tab: better interaction.** **Done (Marco, Dec 27).** (Marco, Dec 22.) **Define the spec before any work.** Zoom the globe, go to a very specific location (search, favorites and the rest), and drag the list of upcoming times out of the way without closing it, to use the other half of the screen. Possibly other refinements.

    - **BUILT in 9.08, published Dec 25; device test done (Marco, Dec 27).** His spec: no flat map on this tab; one globe with the location picker's tools (zoom, search, current location, favorites, shared list); the clock's location centered with a red dot he can't move; a chosen place gets a yellow dot; no station or path; below, the place (name, country, flag, coordinates, heart) and next 5 passes or a message; a tip to select another location.
    - **Judgment calls:** the tab is the location picker itself in a "passes" mode, so choosing a place never moves the clock; a tap on the globe picks the nearest city (as the picker does), no longer any spot on land or sea; titled ISS PASSES; local time and date shown under the name; orbit data more than 3 days old adds a warning (covers item 22 on this tab); the "Under development" banner is gone; the current-location button returns to the clock's location (no new GPS fix); the divider can be dragged and is remembered separately; X closes the whole tracker; reopening the tracker returns to your last other tab.
26. **New clock style: an imaginary planetary system** (Marco, Dec 25; name to be brainstormed; not built). A faraway, made-up star at the center of the clock, orbited by planets of different colors, styles and orbital tilts, moving independently of the hour, minute and second hands. A 3D look, seen across the plane of the orbits rather than from overhead. The system fills the middle; the hands tell the time out toward the edge. It can be a little colorful.
    - Dec 25 (Marco): **not mechanical, no arms**; it should feel out in space. Name: **Orrery** (heard as “Ori”) or **Galaxy**. A mix of regular orbits, one or two highly eccentric ones, and some strongly tilted from the general plane (say one tipped left to right, one right to left). No bodies may ever collide. Orbit lines very, very thin or none: experiment.
    - **CLOSED Dec 25 (Marco): dropped.** Tried in 9.14, removed in 9.15: an invented system conflicts with the real astronomy, looked cartoonish and dilutes the truth of Sky Clock. The code is in git history (9.14 on sandbox).
27. **Getting back to the clock from secondary screens** (Marco, Dec 26; to discuss, not designed or built). A friend chose a place in the location picker and didn't know what to do next: the way back is the small X. Consider going forward with a positive action (Go to clock, Next, Done) in the location picker, style picker, trackers and similar, both for discoverability and so chosen values don't compete with a final OK. **Published in 9.86 (Dec 27)** as a Show clock button on the location picker and trackers; style picker keeps Cancel/OK.
28. **Show the ecliptic?** (Marco, Dec 26; noted only, to discuss right after the style consistency work; not designed or built.) Possibly a very faint line on the sky, perhaps with labels. **BUILT in 9.74 (sandbox, not published) to his spec: faint dotted curve east to west whenever the names show; small, widely spaced ECLIPTIC turned along the line, placed where there is room. No constellation figures, ever. Waiting for his look.**
29. **Set an alarm right on the clock** (Marco, Dec 28, an idea from a day of skiing; **needs definition**: spec it with him before any work).
    - Why: today it takes a tap on the screen, the alarm control, New alarm, then setting a time on a separate dial.
    - Idea: tap the screen, grab a small alarm bell on the outside of the clock and drag it around; it pulls the hour hand. Then set the minute hand, and confirm the alarm right there, without leaving the clock.
    - It should teach people that the bell can be dragged to adjust an alarm.
    - To work out: how it fits with all the existing alarm behavior.
  - **Marco's notes (Dec 30; thinking out loud, nothing to build yet):** hero scenario: tap the screen, and an alarm piece sits outside the dial (there even with no alarm set, including the first time). Tap it: it becomes draggable round the dial, tied to the hour hand; the minute hand fine-tunes. The clock changes to a clear "setting an alarm" look, so it can't be mistaken for changing the time. A digital readout may show, for fine-tuning and AM/PM. Next 12 or 24 hours only; no repeats or far dates (the existing alarm page does those). Example: 9 PM, drop it on the 7, done. The hard part is integration: the existing alarm system, small clock faces, digital faces.
  - **Claude's suggestions (Dec 30, not agreed):** same alarm list, one self-clearing "quick alarm" that the dial owns; next occurrence picks AM/PM; hour drag snaps to 15 min; set mode brings one standard full-size dial on every face (small and digital included), then returns; other alarms' dial bells open the alarm page. Open: readout and AM/PM flip, confirm/cancel, edge clearance at 3 and 9, web alarms ring only while the app is open.
30. **A simple Layers menu** (Marco, Dec 28; start simple; not built).
    - Turn layers on and off: clock, weather, astronomy, sky color; perhaps animations. Down to a blank clock face or a blank canvas if wanted, maybe with a chosen canvas color.
    - App-wide and independent of the clock style: changeable at any time. With the clock layer on (the usual case), Koi is one of the styles to choose from.
    - Why: clock styles such as Koi shouldn't have to assume the astronomy and weather are there. The original prototype had layers.
31. **One home for each kind of setting** (Marco, Dec 28; not built). Quick settings in the long-press menu and full settings elsewhere are getting messy. Settle this before building Layers (item 30).
    - **The real job (Marco):** make it easier for the user to get to the settings they want.
    - **The long-press menu is not a user feature (Marco):** it is his developer shortcut for seeing things, making quick changes and testing animations. When the time comes it will probably be hidden behind something impossible to discover, such as a triple tap on the center of the clock.
    - Claude's proposal, to discuss: a single Customize clock screen (style, size, second hand, later layers), grown from the style picker, and Settings for preferences set once. Users shouldn't need the long press for any of it.
32. **Rationalize getting back from the location picker to the clock** (Marco, Dec 28; follows item 27; not designed or built).
    - The gold Show clock button, upper right, which replaced the X, is better but still not solving it: people struggle with it, and so does he.
    - To weigh: putting the X back as well; the small weather preview in the weather area, which already returns to the clock; and a new way, pulling the divider all the way to the bottom of the screen.
    - Aim: take another look at all of them together and nail it.
    - **Built 10.69 and published (Dec 30), Marco's call:** a close X at the upper right of the picker's details, portrait only (not landscape). Show clock stays; the X does the same thing. Claude's judgment calls: the heart moved left of the X; ISS passes gets it too (same screen); the first-run picker doesn't (it already has an X that returns to the welcome). Checked headless, not on a device.

## Built; device test done (Marco, Dec 27) (sandbox branch, not on main)
- **8.52, Marco's adjustments (Dec 22).** Windsock and anemometer now stand 60% of the way out toward 3 or 9, across from the hour hand, fading over when it passes 12 or 6. Anemometer's cup insides are a mid gray. Hummingbird's automatic visits are a fifth as often (every 4–12½ min; the buddy and UFO/lighthouse visits unchanged).
- **8.53.** Anemometer drawn at 60% of its size.
- **8.54, item 2.** Every 15 minutes at second 15 (`CruisePlane`): a 3-D-drawn airliner, four variations at random, heading 25° off the line of sight, camera 6.5° above, 4.25 s crossing (22 s until 8.55, 5.5 s in 8.55), top of its path 15–35% down; half fade out in the distance, half leave the screen. Since 8.55 the airliner picks a path clear of the second-hand jet: at this speed the jet can't stop in time, so in practice it no longer waits and catches up. Not while dimmed, during test-bench playback, or with Animations off. Long-press menu has Airplane (Aviator only). Tested headless with stills.
- **8.49, item 13.** Only stars brighter than magnitude 1.6 get a name on the sky, so 22 stars have cards (`STAR_FACTS`). The star's dot is tappable too, like a planet's. Distances from the HYG catalog, rounded. Diameters: Canopus, Betelgeuse, Antares, Deneb, Rigel, Aldebaran, Arcturus, Capella and Achernar were checked against web sources; the other 13 are from Claude's own knowledge and need a catalog check before release. Tested headless.
  - **Diameter check, Dec 22 (Wikipedia; app not changed).** Differ: Deneb app 200 vs 138 (the page's figure for an older distance estimate is 203); Adhara 14 vs 10.7; Acrux 7.8 vs 6.8 (component Aa); Rigel 79 vs 74.1. Betelgeuse 760 sits at the top of 640–764. 15 others agree or fall in the quoted range. Not checked: Sirius, Vega, Procyon.
  - **Dec 29 (10.64):** Sirius and Procyon confirmed; Vega, Rigel, Adhara, Acrux and Deneb corrected (Wikipedia), with Deneb's distance. No catalog check remains proposed.
- **8.50, item 3.** Windsock: hangs when calm, straight out at about 17 mph, points downwind relative to the way the sky faces. Hangs limp with no weather reading. Not in the style picker tiles. Tested headless with test-bench wind values.
- **8.51, item 4.** Anemometer: still when calm, up to 2.5 turns a second. Not in the style picker tiles. Tested headless (stills only; motion not watched).
