# 恶魔轮盘 · AI Demon Roulette

A reinforcement-learning (Q-learning) self-play game. Five AIs start knowing
nothing and learn to play Buckshot-Roulette by playing against each other.
You watch the win-rate curve climb from the 20% random baseline as they get smarter,
then play against the trained brains.

**What changed from the original single HTML file:**
- ♾️ **Unlimited training** — the old 40,000-episode cap is gone. Train as long as you want; it never auto-stops.
- 💾 **Save / Load / Export / Import / Reset** the brain, plus auto-save every 2 minutes and on exit, so a long training run is never lost.
- 📦 Packaged so it can ship as a **desktop app** (Mac/Windows/Linux), a **phone app** (iOS App Store / Google Play), or an **installable web app** (PWA).

---

## 0. Just play it right now (no build)

Double-click `index.html` — it opens in any browser and is fully playable. Everything below is only for turning it into an installable/shippable app.

---

## 1. Desktop app (Mac / Windows / Linux) — easiest, fully yours

This uses **Electron**. You need [Node.js](https://nodejs.org) installed (LTS is fine).

```bash
cd demon-roulette-app
npm install          # downloads Electron + the builder (a few minutes, one time)
npm start            # runs the app in a real window to try it
```

Build a downloadable installer you can keep or send to others:

```bash
npm run dist         # builds for the OS you're currently on
# or target one explicitly:
npm run dist:mac     # -> dist/恶魔轮盘-1.0.0.dmg   (must be run ON a Mac)
npm run dist:win     # -> dist/恶魔轮盘 Setup 1.0.0.exe
npm run dist:linux   # -> dist/恶魔轮盘-1.0.0.AppImage
```

Finished installers land in the `dist/` folder. Note: a Mac `.dmg` must be built
on a Mac, a Windows `.exe` is best built on Windows. The `.exe`/`.dmg` are not
"signed", so the OS may show a "developer unverified" warning the first time —
that's normal for self-built apps.

---

## 2. Installable web app (PWA) — works on phone AND computer, no store, free

The project already includes `manifest.webmanifest` + `sw.js`. Serve the folder
over HTTP (a service worker won't run from a raw `file://`):

```bash
cd demon-roulette-app
npx serve .          # or: python3 -m http.server 8080
```

Open the URL it prints. Then:
- **iPhone (Safari):** Share → *Add to Home Screen*.
- **Android / Desktop Chrome / Edge:** address-bar *Install* icon, or menu → *Install app*.

It then launches full-screen like a native app and works offline. To share it with
anyone, host the same files on any static host (GitHub Pages, Netlify, Cloudflare Pages, Vercel — all free).

---

## 3. App Store / Google Play — real native apps

This uses **Capacitor** to wrap the web app in a native shell. Honest heads-up on
what the stores require (these are Apple/Google rules, not something the code can remove):
- **iOS App Store:** a **Mac** with **Xcode**, and an **Apple Developer account ($99/year)**. Apps go through review.
- **Google Play:** a **Google Play Developer account ($25 one-time)**.

Setup:

```bash
cd demon-roulette-app
mkdir -p www
cp index.html manifest.webmanifest sw.js icon-*.png www/   # web assets go in www/

npm install @capacitor/core @capacitor/cli @capacitor/ios @capacitor/android
npx cap init "恶魔轮盘" com.you.demonroulette --web-dir=www   # (already pre-filled in capacitor.config.json)

# iOS  (run on a Mac):
npx cap add ios
npx cap sync ios
npx cap open ios       # opens Xcode -> set your Team/signing -> Product > Archive -> upload to App Store Connect

# Android:
npx cap add android
npx cap sync android
npx cap open android   # opens Android Studio -> Build > Generate Signed Bundle (.aab) -> upload to Play Console
```

App icons: use any icon generator (e.g. `npx @capacitor/assets generate`) pointed at
`icon-1024.png` to fill in every required iOS/Android icon size automatically.

---

## Files

| File | What it is |
|---|---|
| `index.html` | The whole game + RL trainer (unlimited training + save/load). |
| `main.js` | Electron desktop window. |
| `package.json` | Desktop build config (Electron + electron-builder). |
| `manifest.webmanifest`, `sw.js` | PWA install + offline support. |
| `capacitor.config.json` | iOS/Android (App Store / Play) config. |
| `icon*.png`, `icon.ico` | App icons at every size. |
| `make_icon.py` | Regenerates the icons if you want to tweak the art. |
| `game-src.html` | Identical to `index.html` minus the PWA hooks (kept as a clean reference copy). |

## Tips for training

- **Speed pills** (慢/中/极速) control episodes per frame. Use 极速 to train fast.
- Win rate climbs above the **20% baseline** as the AIs learn; ~60–70% vs random is strong.
- Hit **💾 保存** before closing, or rely on the 2-minute auto-save.
- **⬇ 导出文件** gives you a portable `.json` brain you can back up or load on another machine with **⬆ 导入文件**.
