# Sky Clock — Feature wish list

_This file (WISHLIST.md in the repo) is **the wish list**: "put it on the wish list", "what's on the wish list" and messages that start with "backlog" all mean this file. It lives in the repo so every Claude session can read and edit it (some sessions can't see project docs). Moved here from the project doc claude/sky-clock-features.md on 2026-12-18; that doc now just points here. Commit changes to it like any other repo file._

_Started 2026-12-16 (build 8.01) by merging the old backlog, design doc roadmap and planning notes. One place for every new feature or improvement Marco wants to get to someday. **Not prioritized.** An item here isn't scheduled until Marco moves it into `TODO.md` (queued fixes, built in batches) or `V1-NEXT.md` (V1 items built after the to-dos), both in the repo root, after he triages this list. Wish-list items need definition from Marco before any work: add them, never act on them._

## Needs definition from Marco (raised Dec 16)
- **Style pass:** one look and one shared component for pop-up menus (the vertical lists, some scrollable), then the other control families. Do it with the UI consistency audit from 7.86 (~70 findings, 19 style rules, 12 decisions; project doc claude/sky-clock-ui-consistency.md). Suggested timing: after the native-app work, before the App Store screenshots.
- **Alarms and time zones:** alarms already use floating local time (a noon alarm set in Seattle rings at noon in Boston; 5.85). Open: (a) native app re-schedules dated alarms on app open / time-change notification (needed for V1 — see release plan); (b) the alarm screen says "Rings at 12:00 PM your phone's time — 3:00 PM in Boston" when the clock shows another zone, plus a line in About; (c) optionally pin an alarm to a city's time.
- **Clean up the About page (Marco, Dec 16):** needs Marco's goals (length, order, tone, what to cut). Related: V1 must add a Credits section to About (release plan, item 3) — doing both together saves a pass.

## Trackers
- **Refactor the Solar System tracker (Marco, Dec 22):** four views is too many. Marco has ideas; go into detail when the time comes.
- **Explore replacements for the time travel thumbwheels (Marco, Dec 16):** the horizontal ridged wheels in the time travel Settings panel (date, time, time-lapse speed) are too skeuomorphic — they look like physical objects. Wanted: visual explorations of a more authentically digital control (e.g. a plain scrubbable timeline or tick ruler, a slider with a value readout, drag-on-the-number). Mockups first, then a pick. The shared number wheel (`NumWheel`) used in the alarm and bench may want the same look.

## Clock and sky
- **Watch-style clock face (Marco, Dec 22):** a new clock style that looks like a real physical watch with a clear case, so you can see the gears inside. Needs exploration.
- **Searchlights animation (Marco, Dec 22):** searchlights sweeping the sky, in some places. Needs definition (where, when).
- **Paragliders (Marco, Dec 16):** a rare animation — on a clear day with light to medium wind, 3 or 4 paragliders appear in the sky: small, but recognizable (canopy, lines, pilot). They float and hover for a while (gentle bobbing, slow turns), then drift slowly off screen downwind, following the real wind direction from the weather. Joins the Whimsy animations (hummingbird, UFO and the rest), with a trigger in the Animations menu for testing.
- **Tap a star's name for an info overlay (Marco, Dec 18):** planets open an info panel when you tap their names (Saturn, say), but stars like Sirius do nothing, and people don't know the difference. Wanted: tap a star name, get an overlay with minimal information. What to show is open and needs definition from Marco.
- **Pinch to zoom the sky and clock face, paired with the compass (Marco, Dec 18):** people try to pinch-zoom the astronomy and the clock face and can't. Zooming in and panning means you're no longer facing the original direction, so build it together with bringing the compass back. Compass notes: scroll/lock view; phone-direction needs the native app. The earlier compass/sky-pan view was removed and is being reconsidered (see "Tried, removed, now being reconsidered" at the end).
- **Rain on glass** look based on a photo of a real rainy windshield.
- **"Be the astronaut":** the front camera in the Flip face's visor.
- **Lightning** trigger in the test bench (code kept; how to expose it is open).
- **Meteor shower preview** in the test bench (e.g. "Preview the Geminids") — was in the first bench, taken out.
- **Reduced-motion** support.

## Time tools
- **Stopwatch, timers and a world clock (Marco, Dec 22):** stopwatches and timers, and a way to look at favorite places and their times, matching the World Clock in the iPhone Clock app. The world clock list is the same list as the favorites in the location picker. (The clock-drift item in `TODO.md` already plans for timer and stopwatch icons beside the clock.)

## Platforms
- **iPad** (first of the ambient screens).
- **Android app** (Capacitor): AlarmManager, full-screen alarm, re-register after reboot; widgets.
- **Apple Watch app** — outline and six decisions in project doc claude/sky-clock-apple-watch.md.
- **Widgets** (iPhone Home/Lock Screen, StandBy, Mac) — outline and six decisions in project doc claude/sky-clock-widgets.md.
- **Mac / desktop second monitor**, and **TV** (Apple TV needs a native renderer).
- **Desktop companion clock:** a small floating window via Document Picture-in-Picture (Chrome/Edge) as a first experiment; Übersicht / Rainmeter hosts.
- **Settings sync** across devices in the native app.

## Ambient art / every screen size
- Quality profiles per platform and screen size (building on the 5.72 pixel budget and 5.78 Perf governor), measured on each device.
- Type and layout that scale with screen size and viewing distance.
- Slow drift against burn-in for always-on screens.

## Performance and code quality
- **Performance pass:** glass rework; Safari composite slow paths; skip redrawing still ink; slower background repaint.
- **Finish the consolidation pass:** open items in project doc claude/sky-clock-consolidation-audit.md (network: shared forecast fetch, one geolocation flow; medium risk: one rise/set solver, Escape/overlay stack, shared orthographic projection, label placer, glow helper; low-value helpers), then a second independent audit of the cleaned code.
- Desktop keyboard support and tap-size polish.
- Check whether JPL's Ceres service allows requests from a web page (only matters after 2126).
- _(Done 7.70–7.72: release notes moved out of the page into changes.json; What's new embedded at publish.)_

## Portfolio and presentation
- Update the "Sky Clock: app description" doc (still describes 5.98).
- Data export for exact Dec 10 prompt/word counts.
- Presentation work: project doc claude/sky-clock-presentation-handoff.md (video script, case study, timeline, screenshots).

## Decided against (don't re-propose)
Rainbows, halos and sundogs, aurora in the sky; red/amber night tints; terrain/horizon imagery and city night lights; tick sounds; recent places in the location picker.

## Tried, removed, now being reconsidered
- **Sky panning / the compass scroll view.** The clock face once let you scroll left to right through the sky (the compass); it was taken out and decided against (About stopped listing it in 6.61, "not shown at present"). Marco is now considering bringing it back, paired with pinch-to-zoom (see Clock and sky). Not scheduled; needs definition first.
