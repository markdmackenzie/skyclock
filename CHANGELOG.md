# Sky Clock — change log

Every published build, newest first. Rebuilt with each publish by `tools/history.py`; shown in the app under Settings → History.

## 2026-12-22

**8.48**
- Earth–Moon tracker: in the Southern Hemisphere (view from above the South Pole) the small Moon is now the Moon as seen from below its south pole, in the same way, turning once per orbit with one face toward the Earth.

**8.47**
- Earth–Moon tracker: the small Moon in the view from above is now the Moon as seen from above its north pole (a picture cut from NASA's Moon map), lit from the Sun's side, instead of a plain disc. It keeps one face toward the Earth, so it turns once for every trip around the Earth. From the Southern Hemisphere (view from above the South Pole) the Moon is still the plain disc.

**8.46**
- ISS tracker: a fourth tab (a small calendar icon). It shows the Earth and the map with no path and no station, and the time-lapse controls go away (a running time-lapse stops). A message, “Tap anywhere on the globe to see a list of upcoming ISS passes.”, shows for about 8 seconds, or until you touch the screen.
- Tap the globe or the map anywhere, land or sea: a yellow dot with a white ring marks the spot, and a card lists the next visible passes there (up to 5, from the orbit already loaded), in the place's local time, with “All times are local.” If fewer than 5 are found, the card says how many. The X closes the card and removes the dot. Leaving the tab does too.

**8.45**
- Floating clock: drag the large clock, or the small one in the corner, anywhere on the screen (press on the dial and move). Its perimeter stays on the screen; a second hand's tail may go past the edge. The place is remembered for each size. A tap, the long press on the center and the wipe swipe work as before.
- The place and temperature and the alarm bell drift with the clock (not with a drag).
- New Settings item Floating clock, below Keep screen awake: Float (default) — drifts slowly, a few pixels over about half an hour; Move — steps a little every 15 minutes, eased over 3 seconds; Off — stays put. Each has a one-line note.
- New Settings button Center the clock, which puts a dragged clock back in the middle.

**8.44**
- Portrait: the clock is centered on the phone's own screen height (on an iPhone home-screen app the page's reported height ran longer than the screen and the dial sat about 30 pt low), and in the test bench on the whole screen rather than the canvas under the title band. Landscape is unchanged.
- Alarm bell in the lower-right corner: 50 % larger, the same in all four states (none, outline, filled gray, filled gold). The times beside it shift left to make room.
- Twilight only: a light rounded plate behind the place and temperature text and another behind the alarm times, like the plate behind the digital time. It fades in and out as the sky's colors change. The tap-to-show globe sits about 6 px higher so it clears the text with or without the plate.
- Watermark: it does not fade in where a sky label is, and fades out if a tap brings up labels that would touch it, returning when there is room.
- Jupiter on the clock face has its four Galilean moons beside it as small dots at their real places, no names, two thirds as far apart as in the info panel strip. They pass in front of and behind the planet.

**8.43**
- Solar System tracker: each of the four panels has a medium-gray title centered along its top (SOLAR SYSTEM FROM ABOVE, SOLAR SYSTEM SIDE VIEW, INNER SOLAR SYSTEM FROM ABOVE, INNER SOLAR SYSTEM SIDE VIEW), kept clear of the zoom tray, full-screen button and planet names.
- Solar System zoom tray: the reset button is grayed out when the view is fully zoomed out and not panned.
- Solar System and Jupiter's moons: while a time-lapse plays, the names (and the Solar System panel titles) fade out after a few seconds with the other controls, and come back on a tap or mouse move or while the time panel is open. In the two Solar System side views the lineup then slides slowly down to the middle of its panel, and moves back up quickly when the names return. The Jupiter moons strip stays put.
- New last line in the time-travel panel of those two trackers: Fade out labels during playback (on by default, remembered). Off keeps the names and the side views up.
- Solar System tracker: a pointing hand over the zoom tray, the inset map and the small views (an open hand to drag when zoomed in).

**8.42**
- Alarm list: swipe a row to the left, or press and hold it, to edit the list. Each row gets a grip to drag it to a new place and a red − to delete it, and a Done button replaces Add alarm. This replaces the Edit and Delete pop-up.
- Favorites list in the location picker: a swipe to the left starts editing too, the same as a long press, so it works like the alarm list.
- Location picker: the 10-day forecast is gone from the details, which leaves more room. In portrait the globe is bigger (72 % of the screen until you drag the divider; double-click the divider to go back to the default).
- Location picker: the third tray button uses the three-quarter circular-arrow reset icon.
- Location picker: the pointer becomes a pointing hand over every button in the tray (zoom, re-centre, search, favorites, home), and stays an open hand over the globe.
- Location picker: lakes down to about 20 km² now show on the detailed tiles (above 6× zoom), including Lake Washington. Lake Sammamish is not in the Natural Earth data, so it can't appear yet. The detailed tiles grew from 5.07 MB to 5.59 MB (the largest tile 160 KB to 177 KB).

**8.41**
- Info panel: a "Live weather on the clock" switch sits just above the 10-day forecast. It is the same setting as Settings, which is now labeled "Live weather on clock".
- Info panel: the X button lines up with the right edge of the cards below it (it stuck out 6 px).
- 10-day forecast: snow days show a snowflake in place of the cloud; flurry days keep a cloud but with big snow dots, larger than raindrops. The icon beside the chance of precipitation follows the day's most severe kind: a raindrop for rain, a snowflake for snow, three small snowflakes for flurries.
- Info panel: the ISS map preview is the same size as the solar system and Earth and Moon previews, all taking one shared size value.

**8.40**
- Long-press menu: it now opens with Choose clock style, then Choose random style, then Test bench, a divider, and then the animations. Choose clock style opens the style picker over the clock, and closing the picker returns to the clock without going through Settings.
- Settings: the Animations setting's note now reads "See a menu anytime with a long press on the center of a clock face."

**8.39**
- Bauhaus: the hub at the center of the dial takes the numerals' color.
- Deco: the numbers 12, 3, 6 and 9 are redrawn in a thin, even-line Art Deco style (round-topped 2, flat-topped angular 3, ring-and-stem 6 and 9, a 1 with a small flag), drawn from scratch.
- Neon: the moving ball is replaced by 60 lights round the ring, one per second. The current light fires up bright and fades to nothing over the next 5 seconds, leaving a short trail; the rest sit unlit and faint.

**8.38**
- Dimming: coming back to the clock (to the foreground, or the screen waking) while it is dim brightens it and restarts the auto-dim timer. This also covers a clock that was dimmed by the timer while it was in the background.
- Auto-dim: double-tapping to undim a screen that auto-dim dimmed turns auto-dim off for the rest of that night, or until the app is reloaded. A double-tap to dim again returns it to your setting.
- Dimming: the alarm bells (the corner bell and the small bells on the dial) now dim to about an eighth of their brightness, down from half.
- Aviator: the numerals now dim as far as the triangle at 12.
- Candy: the numbers now dim as far as the 6, 7 and 9 pictures.
- Aurora: the hour and minute hands no longer dim.

**8.37**
- Time-lapse: changing the date or time with any control (a calendar day, the clock pop-up, the wheels) pauses it at once. This holds in the time-travel bar and in the test bench. It used to carry on after a calendar or clock change.
- Trackers: after a time-lapse has faded its controls, tapping the faded pause button now pauses as the controls come back. It used to only wake them.
- Trackers: tapping the words TIME TRAVEL opens the time-lapse panel without starting playback. The tap was being ignored.
- Solar system: while a time-lapse plays, zooming the view from the north changes the running speed, and the new speed now appears in white to the left of the date (for example, 2 months/sec) for a few seconds.

**8.36**
- Alarms: fixed a missed alarm that could start sounding when you clicked a button and then wouldn't stop. A browser holds sound back in a hidden tab, and the alarm used to queue every round of its sound and play them all at once on your first click. Now nothing queues while sound is held back, and stopping a ring silences notes already scheduled.
- Alarms: an alarm that came due while the page was hidden, and never made a sound, is now a missed alarm (the notice with its one OK button) when you come back, not a ringing screen with Snooze, Reset and Dismiss.
- Missed-alarm notice: it closes only from OK, not from a tap outside it.
- Alarm editor: the clock face never spills into the controls in a narrow window; it shrinks to its column.
- Repeat pop-up (Dates and Series): it shrinks to fit the screen, so it never needs to scroll.
- Calendar and time pop-ups in the time-travel bar and the test bench: a gold Done button replaces the ✕. It sets the date or time and closes.
- Menus: the time-lapse unit menu (minutes, hours, days) and the other value menus read left to right.

## 2026-12-18

**8.35**
- Alarm editor in landscape: the clock face sits alone on the left, and everything else stacks on the right in the portrait order (label, time, day, repeat, sound, Cancel/Save, Delete). It fits at full size instead of being shrunk.

## 2026-12-01

*Built the first location picker globe, made the sky's bodies tappable for their details, and set up the GitHub repository.*

**3.41**
- Location picker with a globe; the city and a small globe in the corner of the clock.
- Tap the Sun, Moon or a planet for its info card.
- The dial's colours shift between day and night; earthshine on the Moon.
- Labels wake with a tap and fade when left alone.
- This is the build uploaded to the new GitHub repo, where the published history begins.

## 2026-11-29

*Started the rebuild from a blank page: laid out the screen, put the real Sun and sky behind the clock, drew the dial, and added the night sky with the Moon and planets. (Builds before 3.49 are known only from three saved snapshots; these entries describe what each one could do.)*

**3.13**
- The night sky: bright stars and constellations, the planets as small discs (Saturn's rings, Jupiter's belts), even Ceres.
- The Moon in its real phase, with its seas.
- Sky labels that keep out of each other's way.
- An astronomy section in the info panel (rise and set times, planet events), and a test bar for playing time forward.

**1.8**
- The foundations, from a blank page: the clock and an info panel side by side in landscape and stacked in portrait, with a draggable divider.
- The real Sun crossing a sky whose colours follow the time of day.
- The walnut-and-cream dial with hour, minute and sweep second hands under a glass glare.
- Time zones and a list of cities (the location pinned to Venice Beach while testing).
