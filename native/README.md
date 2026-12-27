# Skylight Clock — iOS app

The app is the website: `copy-web.js` copies `index.html`, `cities/`, `coast/` and the icon from the repo root into `www/`, and Capacitor bundles that into an Xcode project in `ios/`. Change the website as usual; to update the app, run `npm run sync` and build again in Xcode.

- App name: **Skylight Clock**
- Bundle ID: **com.markmackenzie.skylightclock** (change it in `capacitor.config.json` *and* in Xcode → Signing before the first upload; it can't change after that)
- iPhone only for now (iPad would need its own App Store screenshots). iOS 16 or later.
- Icon and launch screen are generated from `assets/` (`npm run assets`).

## One-time setup on the Mac

1. **Xcode** from the Mac App Store (large download, allow an hour). Open it once and accept the licence; let it install the iOS platform.
2. **Node 24 or later** from nodejs.org (the LTS installer). Check in Terminal: `node -v`.
3. **Get the repo**: in Terminal
   ```
   git clone https://github.com/markmackenzie/skyclock.git
   cd skyclock/native
   npm install
   npm run sync
   npm run open
   ```
   The last line opens the project in Xcode.
4. **Sign in**: Xcode → Settings → Accounts → + → Apple ID. A free Apple ID is enough to run on your own phone; TestFlight and the App Store need the paid Apple Developer Program.
5. **Signing**: in Xcode, click **App** at the top of the left sidebar → target **App** → **Signing & Capabilities** → tick *Automatically manage signing* → choose your Team.

## Run it on your iPhone

1. Plug the iPhone into the Mac with a cable. On the phone, tap *Trust*.
2. First time only: on the phone, Settings → Privacy & Security → **Developer Mode** → On (the phone restarts).
3. In Xcode's top bar, pick your iPhone as the destination, then press ▶ (Run).
4. With a free Apple ID the first launch is blocked: on the phone, Settings → General → VPN & Device Management → trust your developer certificate. (Free-ID builds expire after 7 days; paid ones don't.)

## Updating after a website change

```
cd skyclock/native
git pull
npm run sync
```
then ▶ in Xcode.

## TestFlight (needs the paid developer account)

1. In Xcode: destination **Any iOS Device (arm64)** → Product → **Archive**.
2. In the Organizer window that opens: **Distribute App** → *App Store Connect* → Upload.
3. On appstoreconnect.apple.com the build appears under the app after processing (10–30 min). Add yourself as an internal tester, then install the **TestFlight** app on the iPhone.
4. Each new upload needs a higher build number: Xcode → target App → General → *Build*.

## Things to check on the first run

- **Location**: the app should ask once ("Skylight Clock would like to use your location"). If a second prompt appears naming "localhost", that's the web view asking too — we can remove it with the Capacitor Geolocation plugin.
- **Keep screen awake** (Settings): uses the browser's Wake Lock, which may not work inside the app. If not, it needs a small native plugin.
- Weather, flags, ISS data and the location search all load from the internet as on the website.
- Rotation, the status bar (light text over the sky) and the notch area.
