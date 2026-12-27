# Skylight Clock

A living-sky clock: the real sky for your place and time (sun, moon, planets, stars, weather) behind a choice of 22 clock faces, with alarms. One self-contained web page.

**Live:** https://markdmackenzie.github.io/skyclock/
© Mark MacKenzie, with help from Claude.

## What's in this repository

| Item | What it is |
|---|---|
| `index.html` | The clock as the website serves it. Built from `skyclock-src.html` by `strip.py` (comments and indentation removed; the code is identical). Don't edit it by hand. |
| `skyclock-src.html` | The clock's source, fully commented. All changes are made here. |
| `strip.py` | Publish step: builds `index.html` and `version.json` from the source. Run `python3 strip.py`. |
| `version.json` | The current build number. Open clocks check it to know a new build is out, so it must change with every publish (`strip.py` does this). |
| `history.json` | Every published build, newest first, grouped by day — shown under What’s new → Full history. Rebuilt by `strip.py` on every publish; don't edit by hand. |
| `WISHLIST.md` | **The wish list**: every feature or improvement for someday, unprioritized. "Put it on the wish list" / "backlog …" add here. Not a schedule. |
| `CHANGELOG.md` | The same list as `history.json`, as a readable document. Rebuilt with every publish. |
| `about.html` | The About this app text. Not in the page: `tools/history.py` puts it in `history.json` (beside the full history), fetched the first time About or History is opened. |
| `changes.json` | The release notes, newest first (one entry per build). Not in the page: `tools/history.py` folds them into `history.json`, which the app fetches only for What’s new and Full history. |
| `tools/history.py` | Builds `history.json`, `tools/recent.json` (the newest 20 builds’ notes, which `strip.py` writes into the page for What’s new) and `CHANGELOG.md` from the git log, `tools/early_history.json`, the notes in `changes.json` and `tools/day_summaries.json`. |
| `tools/early_history.json` | Builds before 3.49 (before this repo), described from three saved snapshots (1.8, 3.13, 3.41). |
| `tools/day_summaries.json` | One plain-language line per day of work, shown above that day's builds in Full history. Add a line for each new day. |
| `grs.json` | Where Jupiter's Great Red Spot is (its latest observed longitude and drift rate). Open clocks read it about once a month so the spot turns with the real planet. Rewritten automatically each month; don't edit by hand. |
| `tools/grs_update.py` | Builds `grs.json` from Project Pluto's table of observed Red Spot longitudes. |
| `.github/workflows/grs.yml` | Runs `tools/grs_update.py` on the 3rd of each month and commits `grs.json` if there's a newer observation. Can also be run by hand from the repo's Actions tab. |
| `apple-touch-icon.png` | The icon used when the clock is added to a home screen. |
| `_config.yml` | GitHub Pages setting that keeps `native/` out of the website. |
| `cities/` | City names for the location picker's zoomed-in map, one small file per map tile, loaded only when needed. |
| `coast/` | Detailed coastlines for the zoomed-in map, also loaded tile by tile. Large lakes (Natural Earth 1:10m, 300 km² and up) are extra rings in each tile's land list, so they draw as holes in the land. |
| `tools/add_lakes.py` | One-time script that put those lakes into `coast/` and cleared the big ones (4,000 km² and up) from the built-in land mask in `skyclock-src.html`. Needs `ne_10m_lakes.geojson` from Natural Earth. Not part of publishing. |
| `native/` | The iPhone app project (Capacitor, Xcode). Not part of the website. Setup steps in `native/README.md`. |
| `archive/` | Earlier builds kept for comparison (`skyclock-5.82.html`: the build before the background-drawing rework). |
| `skyclock-prototype.html` | The original first clock (Dec 4, 2026), kept for the project's history. |
| `contents.html` | A small menu page linking to the clock and the prototype. |

## Publishing a build

1. Edit `skyclock-src.html` and bump `const BUILD = '…'`.
   Add an entry for the build at the top of `changes.json` — testers see it under “What’s new” after updating (the app loads it, via `history.json`, only when asked).
2. `python3 strip.py` (writes `index.html`, `version.json`, `history.json` and `CHANGELOG.md`). On a new day, add its line to `tools/day_summaries.json` first.
3. Commit `skyclock-src.html`, `index.html`, `version.json`, `history.json` and `CHANGELOG.md`, then push. Open clocks find the new build within 10 minutes (or on coming back to the app) and ask before updating; they never update on their own.

## Test bench

Add `?bench` to the address (or Settings → Test bench) for time, place and weather controls and a live performance readout in the top-left corner. Nothing changed there is saved.

## iPhone status bar (6.55)

Skylight Clock no longer uses `apple-mobile-web-app-status-bar-style: black-translucent`. Since iOS 26.1, Home Screen web apps
drawn under the status bar get a grey scrim from iOS that no page code can remove (WebKit bug 317153; Apple has
deprecated the key). The status bar is now solid. WebKit colours it from a fixed bar at the top edge (it does not read
`theme-color` there), so 6.56 adds `#sbTint`: an 11px full-width fixed strip that declares a background colour but paints
nothing (`background-clip: text`). `StatusBarTone` sets that colour to the top row of the sky every 2 s, or to the
location picker's navy while it is open. iOS reads the status-bar style when the
app is added to the Home Screen, so an existing install must be removed and added again to pick up the change.
