# Sky Clock — native app plan

_Drafted Dec 26, 2026 (app build 9.61). A plan only: nothing in the app has changed. Apple, Google and plugin facts were checked on the web that day; recheck before acting._

## Update, Dec 27 (this overrides anything below that disagrees)
- **Marco's Mac can't do the release build.** Intel (2.9 GHz quad-core i7, 16 GB), macOS Ventura 13.7.8. **Route: build in the cloud** with GitHub Actions macOS runners (free for public repos; Xcode 27 image generally available). He works on Windows and iPhone. A Mac mini (from $899) is the fallback if debugging native features remotely gets painful.
- **Order:** (1) unsigned cloud build to prove `native/` compiles (never built so far), needs no account; (2) signing, with keys stored as GitHub secrets that he enters himself (never in chat or the repo, which is public); (3) TestFlight; (4) submit.
- **Enrollment:** he is doing it himself in the Apple Developer app, as an individual. Seller name is his legal name.
- **Review risks:** guideline 4.2 (more than a repackaged website) and 4.3(b) (crowded categories such as simple timers). Lead with the live sky; real alarms, widgets, nightstand mode and offline behavior help.
- **Before any upload:** settle the bundle ID (permanent afterwards; it need not match the app name). The app name is still open (`NAMES.md`).
- **Testing:** outside TestFlight testers need Beta App Review of the build; builds expire after 90 days.

## Where we start
`native/` already holds a Capacitor project for iPhone (added at build 4.42): bundle ID `com.markmackenzie.skyclock`, iOS 16+, icon, launch screen, location permission text, setup steps in `native/README.md`. I found no record that it has been built or run on a Mac.

## Check first: the Mac
`native/package.json` asks for Capacitor 9, which needs **Xcode 27**. Xcode 27 runs only on **Apple silicon (M1 or later)** with **macOS Tahoe 26.6 or later**.
- Apple menu > About This Mac shows both.
- Intel Mac: we would have to drop to Capacitor 8 and Xcode 26, which Apple is expected to stop accepting for uploads around April 2027. Better to use another Mac or a cloud build service.
- Downloads are large (Xcode about 3 GB, plus the iOS platform, plus any macOS update). Wait for home internet.

## Decisions for Marco
1. **Alarms on older iPhones.** Real alarms (ringing through Silent and Focus) need AlarmKit, iOS 26+. Suggest requiring iOS 26. The alternative is keeping iOS 16+ with weaker notification alarms, which means two code paths.
2. **Free or paid.** Open-Meteo's free weather service is for non-commercial use. A paid app or ads would need its paid plan.
3. **Seller name.** An individual Apple account shows your legal name as the seller, which may not be "Mark MacKenzie".

## Phases

### 0. Now, without the Mac (works over the phone's connection)
- Enroll in the Apple Developer Program in the Apple Developer app on the iPhone ($99 a year).
- Decide the three items above.
- App changes Claude can make in the sandbox when you say go:
  - Bundle the Oswald font (it loads from Google Fonts today, so a first launch offline would lose it).
  - Add `history.json` to `native/copy-web.js` (About and Full history read it).
  - Fix the clone address in `native/README.md` (`markmackenzie` should be `markdmackenzie`).
  - Write a privacy policy page (the App Store requires one).

### 1. First Mac session: run it on your iPhone
Follow `native/README.md`. A free Apple ID is enough. Check: location asked once, keep-screen-awake, rotation and notch, weather, flags and ISS data, saved settings after a restart.

### 2. Make it a real app (the main work)
- **Alarms and timers through AlarmKit.** An existing plugin (`@capawesome/capacitor-alarm`) covers one-time and weekday alarms. Its page shows nothing for specific calendar dates, which Sky Clock offers, so we will likely need a small Swift plugin of our own. Check its license if used.
- Reschedule when the app opens and when the time zone changes (V1 item 9).
- Keep screen awake and location through native plugins if phase 1 shows the web versions fall short.
- Test on the device: Silent, Focus, locked, app closed, after a restart.

### 3. TestFlight
Archive in Xcode, upload, install through TestFlight, live with it for a week or two.

### 4. App Store
Screenshots, description, privacy answers, support and privacy links, review. Main risk: Apple can reject apps that are only a wrapped website. Real alarms are our best answer. The style pass (V1 item 8) fits just before screenshots.

### 5. Android (V1 item 15)
Same web app in Capacitor, with AlarmManager, a full-screen alarm and re-registering after restart. Play account is a one-time $25. A new personal account needs a closed test with **12 testers for 14 days in a row** before release, so line testers up early.

## Sources
- Capacitor setup: https://capacitorjs.com/docs/next/getting-started/environment-setup
- Xcode 27 requirements: https://macyou.co/xcode-system-requirements
- Alarm plugin: https://capawesome.io/docs/sdks/capacitor/alarm/
- AlarmKit: https://developer.apple.com/documentation/alarmkit
- Apple enrollment: https://developer.apple.com/help/account/membership/program-enrollment/
- Google Play testing rule: https://support.google.com/googleplay/android-developer/answer/14151465
