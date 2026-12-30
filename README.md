# gladmile.app

Gladmile's website, served by GitHub Pages at https://gladmile.app (the `CNAME` file sets the domain).

Plain HTML and one stylesheet: no cookies, no analytics, no outside fonts or scripts. The structure follows the Gati Labs, Quiet Fitness and Rucktoise sites (dark hero with a gold glow, the run on iPhone and Apple Watch, hairline gold rules, numbered principles, dark footer); colours and type are the app's Open Road look (coach-kit `looks.json`).

The run pictures (`assets/screen-run.jpg`, `assets/screen-watch-run.png`) are real captures of the app from the iPhone and Watch simulators (Dec 4, 2026); the simulator has no GPS, so distance and pace were typed in. `assets/og-image.png` is the 1200×630 link preview; its source is in `~/Documents/Gladmile/Pictures` on Amol's Mac.

- Pages: `index.html`, `privacy.html`, `terms.html`, `consumer-health-data.html`, `support.html`, `404.html`, all written by `python3 build.py`.
- `legal/` holds copies of `Legal/privacy-policy.md` and `Legal/terms-of-use.md` from the app's repository
  (Gati-Labs-LLC/gladmile), the same words the app shows. When those change, copy them here and run the build.
- `legal/consumer-health-data.md` lives only here. Washington's My Health My Data Act wants its own page, linked from the home
  page, with nothing else in it. Change it whenever what the app reads from Apple Health changes.
- The app's name, coach and domain sit at the top of `build.py`.

For App Store Connect and Snap: privacy https://gladmile.app/privacy.html, support https://gladmile.app/support.html,
terms https://gladmile.app/terms.html.
