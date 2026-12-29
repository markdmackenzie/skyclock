# Sky Clock — Feature wish list

_This file (WISHLIST.md in the repo) is **the wish list**: "put it on the wish list", "what's on the wish list" and messages that start with "backlog" all mean this file. It lives in the repo so every Claude session can read and edit it (some sessions can't see project docs). Moved here from the project doc claude/sky-clock-features.md on 2026-12-18; that doc now just points here. Commit changes to it like any other repo file._

_Started 2026-12-16 (build 8.01) by merging the old backlog, design doc roadmap and planning notes. One place for every new feature or improvement Marco wants to get to someday. **Not prioritized.** An item here isn't scheduled until Marco moves it into `TODO.md` (queued fixes, built in batches) or `V1-NEXT.md` (V1 items built after the to-dos), both in the repo root. Wish-list items need definition from Marco before any work: add them, never act on them._

_Triaged by Marco on Dec 22: everything he marked V1 moved to `V1-NEXT.md` (items 8–19); what stays here is post V1, postponed, or undecided._

## Post V1
### Clock and sky
- **Pinch to switch clock size** (Marco, Dec 22): pinch and zoom to go between the Small and Large versions of the clock. Related to the pinch-to-zoom sky and clock face item below.
- **ISS tracker: zoom tray on the globe.** Add the location zoom tray, with all its interactivity, to the ISS tracker's globe. (Added Dec 22.)
- **Radar clock style** (spec from Marco, Dec 22; sketches in `tools/style_sketches.html`; **built in 8.61**): black field, one LED-like color (green or red), old-school air traffic radar. Hour (short, fat) and minute (medium) rectangle hands always shown. The second hand is a radar sweep, handled in common with the Gradient style. It brightens the hands to full, they hold a few seconds, then decay over the minute, never hard to read. The sweep also finds things: a red dot, distant objects moving slowly between passes. Revised Dec 22 (replaces the above where they differ): the sky shows faintly through the scope; a stronger crosshair grid; no numbers; green (the conventional radar color); no different-colored intruder, plain targets stay. **Second round (applied to the sketch page Dec 22, waiting for Marco's review):** thinner needle-like hands, not rectangles, joined naturally to the hub; hour hand tip at the second ring, minute hand tip at the third. The sweep lights hands pixel by pixel as it crosses them, not the whole hand at once. Brighter first flash for hands and targets; fast early decay, then a long slow tail: targets down to about 5%, hands further than now, near the limit of legibility. A moved target appears only once, when the sweep reaches its new spot (no draw at the old spot first).
- Third round (Marco, Dec 22, applied to the sketch page): the sweep turns by itself once every 5 seconds, separate from the second hand. Hour and minute hands thicker and bolder, and a second hand in the same style. Then: after the sweep passes, the three hands hold at 100% for 0.75 s, then fade, slowly at first and faster later, to 20% (tried 15%, then 30% with a 1.5 s hold).
- **Watch-style clock face** (spec in progress, Marco, Dec 22): the gears of a watch seen in action, in a beautiful, illustrative, not photorealistic, semi-transparent style, in a clear case. Simulate the real arrangement: the main drivetrain drives the minute hand, a reduction gear drives the hour hand, a second axle with a couple of gears gives the second hand its speed, all stacked and packed as in a watch. Like the other styles, it hovers in space, seen through, with the live sky behind the case and between the gears. Include the balance wheel and escapement, and explore several creative directions for them. Marco's reference illustration: `tools/watch_reference.png`. Claude's notes on it: the three hands should share the center axis (in the picture hour and minute pivot off it, and the second hand sits on the once-an-hour center wheel); real 12:1 takes two stages with the hour wheel around the center axle; the 8 × 7.5 = 60 second-hand train is right; balance wheel and escapement are not shown. **Decided (Marco, Dec 22):** follow real watch mechanics, so every gear visibly drives its hand. Open: hands and the rest of the face.
  - Dec 25 (Marco): the Skeleton trial (9.16, in sandbox git history) is not to be pursued, but may have something to teach when this face is built (running gears, open hands over the sky).
- **Searchlights animation** (spec from Marco, Dec 22; not built): two pairs of searchlights, a pair at each side of the screen, beams with a soft gradient fade reaching toward the very top, slowly and realistically crisscrossing the sky. Ambient, not whimsy for its own sake. Only on a dark, totally clear sky: a 1-in-8 chance for the night; if it comes up, they run for about an hour. Also add it to the Animations menu. No UFO-catching (too rare to be worth code). Decided: if a visible ISS pass happens while they run, all four beams converge on the station and follow it; the station brightens while lit, and the beams' light must not overwhelm its graphic. Must be testable on demand: test bench Next ISS, then Searchlights from the Animations menu (which runs them regardless of the 1-in-8 chance), shows the capture. Open: what time of night the hour falls.
- **Paragliders animation:** a rare animation. On a clear day with light to medium wind, 3 or 4 paragliders appear in the sky: small, but recognizable (canopy, lines, pilot). They float and hover for a while (gentle bobbing, slow turns), then drift slowly off screen downwind, following the real wind direction from the weather. Joins the Whimsy animations, with a trigger in the Animations menu for testing.
- **Pinch to zoom the sky and clock face, paired with the compass:** people try to pinch-zoom the astronomy and the clock face and can't. Zooming in and panning means you're no longer facing the original direction, so build it together with bringing the compass back. Compass notes: scroll/lock view; phone-direction needs the native app. See "Tried, removed, now being reconsidered" below.
- **"Be the astronaut":** the front camera in the Flip face's visor.

### Platforms
- **Apple Watch app** — outline and six decisions in project doc claude/sky-clock-apple-watch.md.
- **Widgets** (iPhone Home/Lock Screen, StandBy, Mac) — outline and six decisions in project doc claude/sky-clock-widgets.md. (The Android app itself is in V1; its widgets are here.)
- **Mac / desktop second monitor**, and **TV** (Apple TV needs a native renderer).
- **Desktop companion clock:** a small floating window via Document Picture-in-Picture (Chrome/Edge) as a first experiment; Übersicht / Rainmeter hosts.
- **Localization** (Marco, Dec 22). Follow the device or OS language (navigator.languages; Intl for dates, times, numbers). String table, one file per language, English fallback. Estimate for 10 languages: about 150–300 KB total (50–100 KB compressed), 15–30 KB per user. Watch: forced 'en-US' and language=en in current code, long strings on small buttons and canvas labels, right-to-left, use device fonts for Chinese and Japanese. Start with a few left-to-right languages.

### Ambient art / every screen size
- Quality profiles per platform and screen size (building on the 5.72 pixel budget and 5.78 Perf governor), measured on each device.
- Type and layout that scale with screen size and viewing distance.

### Performance and code quality
- Desktop keyboard support and tap-size polish.

### Portfolio and presentation
- Presentation work: project doc claude/sky-clock-presentation-handoff.md (video script, case study, timeline, screenshots).

## Postponed (not post V1: set aside for now)
- **Lightning** trigger in the test bench (the code is kept; how to expose it is open).
- **Meteor shower preview** in the test bench (e.g. "Preview the Geminids"); it was in the first bench and taken out.
- **Settings sync** across devices in the native app.
- **Check whether JPL's Ceres service allows requests from a web page** (only matters after 2126).

## Undecided
- **Reduced-motion support.** Marco didn't remember what this is (Dec 22). It is the iPhone's Settings → Accessibility → Motion → Reduce Motion switch (and the web's `prefers-reduced-motion`). An app that honors it calms or stops its motion: for Sky Clock that would mean the ambient animations, weather particles, the floating clock's drift, the time-lapse and the glides between views. The app has no support today. Worth deciding for V1 because the App Store looks at accessibility; needs Marco's choice of what to calm.

## Done (kept for the record)
- Rain on glass look (based on a real windshield photo).
- Slow drift against burn-in for always-on screens (the floating clock, 8.45).
- Release notes moved out of the page into changes.json; What's new embedded at publish (7.70–7.72).

## Decided against (don't re-propose)
Rainbows, halos and sundogs, aurora in the sky; red/amber night tints; terrain/horizon imagery and city night lights; tick sounds; recent places in the location picker.

## Tried, removed, now being reconsidered
- **Sky panning / the compass scroll view.** The clock face once let you scroll left to right through the sky (the compass); it was taken out and decided against (About stopped listing it in 6.61, "not shown at present"). Marco is considering bringing it back, paired with pinch-to-zoom (post V1, see above). Not scheduled; needs definition first. **(Marco, Dec 22: keep on the wish list: reintroduce the compass and work out the interaction model for using it.)**

## Added Dec 28
- **Configure your clock** (Marco; not immediate; V1 or wish list still undecided): go beyond choosing a style, size and second hand. A few presets, then pick the layers and clock pieces you want. Builds on the simple Layers menu (V1-NEXT.md item 30).
