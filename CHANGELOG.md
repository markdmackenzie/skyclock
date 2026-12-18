# Sky Clock — change log

Every published build, newest first. Rebuilt with each publish by `tools/history.py`; shown in the app under Settings → History.

## 2026-12-18

**8.35**
- Alarm editor in landscape: the clock face sits alone on the left, and everything else stacks on the right in the portrait order (label, time, day, repeat, sound, Cancel/Save, Delete). It fits at full size instead of being shrunk.

**8.34**
- Test bench: the time-lapse starts at 1 hour per second each time the bench is entered.
- Alarm editor in landscape: the clock sits on the left with its digital time under it; the label, day, Repeat, Sound and Cancel/Save are on the right, with Delete alarm at the bottom.
- Earth–Moon tracker: the Sun's glow is half as tall in portrait (still centred), and in landscape it sits further left so about half as much of the Sun shows.
- Jupiter's moons tracker: the Sun's glow is pulled down so about half as much of the Sun shows, in portrait and landscape.

**8.33**
- Test bench: the band above the clock (with the TEST BENCH title and the corner buttons) takes the colour of the sky at the top, as the strip below the clock already matches the sky at the bottom.

## 2026-12-17

*Alarm editor fits landscape screens; candy corn 7 in the Candy style; digital time centred and restyled on Sundial and Essential; bench speed kept, ISS button removed, narrow-screen layout.*

**8.32**
- Pop-ups no longer close from Escape or from a tap outside them. They close only with their own buttons or X: the alarm page, update notices, the location picker, the style picker, and the options dialogs.

**8.31**
- Auto dim and wiper options: they close only with Cancel or Save. A tap outside them or Escape no longer dismisses them.

**8.30**
- Solar System Tracker: each visit opens with the whole system in the hero spot (portrait); the last choice is no longer remembered.
- Jupiter's moons tracker, landscape: the sun glow under the Galilean system is narrowed so it fades out before the divider instead of being cut off at it.
- Alarm list, iPhone landscape: the cut now falls into the fourth alarm's time numerals, so it reads as more alarms below.
- Test bench, full screen: the clock stops above the time bar along the bottom, so nothing collides there.
- Auto dim and wiper options: Cancel and Save replace Done; changes apply only on Save.
- Clock style picker: the Choose button is now OK.
- Confirm dialogs: tapping outside does nothing (Cancel or OK only).
- Location picker, favorites and search panels: they start below the page's X, so the favorites Done button no longer overlaps it.

**8.29**
- Test bench: the clock now sits below a band reserved for the TEST BENCH title and the corner buttons, panel open or full screen, so they no longer collide with the clock's own controls.

**8.28**
- Test bench, Weather tab: the weather conditions menu is left-aligned.

**8.27**
- Play and pause buttons (and the ✕ and ‹ › buttons in the time control and test bench) look as they did before 8.24: a plain triangle and two tall thin bars.

**8.26**
- Large text: the notices and the ringing screen stay at their own (already large) size too. The setting only makes small text larger.

**8.25**
- Large text: the alarm list and the alarm editor stay at their fixed size; the notices and the ringing screen still follow it.

**8.24**
- Consistency pass (from the UI audit): sky labels, the time control, its calendar and clock pop-ups, and the whole test bench now use the same condensed font as the rest of the app.
- Every solid button and switch uses the same gold; the style picker's Choose button is gold; the test bench's peach is now gold.
- Settings: the On/Off choices are switches, as in the alarms and the style picker.
- The time control's Settings button is always the gear icon.
- “Style” is the word for a clock's design everywhere (Random style daily, Random clock style, About).
- Large text now reaches the alarms and the notices (update, confirm, missed alarm, alarm ringing).

**8.23**
- Test bench: changes made with the calendar or the time clock apply immediately, as you make them, instead of when you close the control.

**8.22**
- Planets that overlap in the sky are now drawn in true distance order: the nearer planet is always on top (for example Jupiter in front of Saturn at their conjunctions), including Venus and Mercury, whichever is closer.

**8.21**
- Candy clock: the LifeSaver in the centre is 25% larger, matching the creamy part of the caramel in the 9.

**8.19**
- Test bench: the “can’t change the location” message now appears just above the location name you tapped, clear of it, and stays on screen about twice as long.

**8.18**
- Candy clock: the 6 is 20% smaller.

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
