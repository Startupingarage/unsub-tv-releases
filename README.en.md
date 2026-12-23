<div align="center">

<a href="#readme">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/hero-en-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/readme/hero-en-light.svg">
    <img alt="Unsub TV: one screen instead of seven subscriptions" src=".github/readme/hero-en-dark.svg" width="100%">
  </picture>
</a>

[Русский](README.md) · **English**

<p align="center">
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img alt="Latest version including pre-releases" src="https://img.shields.io/github/v/release/Startupingarage/unsub-tv-releases?include_prereleases&sort=date&filter=v*&style=for-the-badge&label=version&color=92baff&labelColor=131d32"></a>
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/Startupingarage/unsub-tv-releases/total?style=for-the-badge&label=downloads&color=adc8f6&labelColor=131d32"></a>
<img alt="Android TV 8.0+" src="https://img.shields.io/badge/Android%20TV-8.0%2B-a6a8f4?style=for-the-badge&labelColor=131d32">
<img alt="Price: free" src="https://img.shields.io/badge/price-%240%20forever-a2ceff?style=for-the-badge&labelColor=131d32">
</p>

<br>

<p align="center">
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.5.2/UnsubTV-Companion-0.2.95.apk"><img alt="Download for Android phone" src=".github/readme/btn-android-en.svg" height="56"></a>&nbsp;
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/setup-v1.1.98/UnsubTV-Setup-1.1.98.exe"><img alt="Download for Windows PC" src=".github/readme/btn-windows-en.svg" height="56"></a>&nbsp;
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.5.2/UnsubTV-3.5.2-211.apk"><img alt="Download the TV APK" src=".github/readme/btn-tv-en.svg" height="56"></a>
</p>

<sub><a href="https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.5.2"><b>3.5.2 · alpha</b></a> &nbsp;·&nbsp; <a href="https://github.com/Startupingarage/unsub-tv-releases/releases/latest">Stable release</a> &nbsp;·&nbsp; <a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.5.2/SHA256SUMS.txt">SHA256SUMS</a> &nbsp;·&nbsp; <a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/setup-v1.1.98/SHA256SUMS.txt">SHA256SUMS Setup</a></sub>

<br><br>

[**🚀 Quick start**](#quick-start) &nbsp;·&nbsp; [**✨ What to try**](#what-to-try) &nbsp;·&nbsp; [**Features**](#features) &nbsp;·&nbsp; [**Remote**](#remote) &nbsp;·&nbsp; [**HDMI Bridge**](#hdmi--unsub-tv-bridge) &nbsp;·&nbsp; [**How it works**](#how-it-works) &nbsp;·&nbsp; [**FAQ**](#faq) &nbsp;·&nbsp; [**Privacy**](#privacy)

<br>

<img alt="Unsub TV on a TV: home screen, focused movie, film details, My shelf, voice assistant with an active microphone, search results, more rows" src=".github/readme/tour-en.svg" width="100%">

</div>

<img src=".github/readme/divider.svg" width="100%" alt="">

## What to try

Update via **Bell → Check → Install**. [See the latest changes and downloads][release].

- **Learn the remote.** Open **Settings → Home screen → How to use Unsub TV**. Select one of 12 topics with the arrows and press OK. Practice 33 actions offline without changing your lists or settings.
- **Save a movie.** In the simulated Home screen, hold OK on a cover and save it for later. Find it again in Watch later. Try voice search, rearrange apps, select an HDMI input or start a wave on the clock.
- **Explore Home.** On supported 4K devices running Android 13 or later in **Ultra**, pause on a cover for a couple of seconds. Home switches to 3840 × 2160 and adapts resolution as you scroll. Movie poster and YouTube thumbnail quality depends on the source.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Quick start

> [!IMPORTANT]
> Choose one installer from the table. These links include alpha builds. GitHub marks the [stable release][stable] as **Latest**, which may be older.

### What to download

**[TV release][release]** · [Windows release][windows_release]

| Device | File in Releases | What it is |
| :-- | :-- | :-- |
| 📱 **Android phone** | [Companion APK][android] | **Recommended.** Installs and updates Unsub TV over Wi-Fi ADB and acts as a remote. |
| 💻 **Windows PC** | [Setup EXE 1.1.98][windows] | Installs and updates TV apps. You can update Setup itself from its main window. |
| 📺 **The TV itself** | [TV APK][tv] | Just the TV app for manual installation or updates (bundled inside Companion and Setup). |
| 🔌 **HDMI Bridge (optional)** | [Bridge APK][bridge_apk] · [Bridge EXE][bridge_exe] | Wireless HDMI input switcher for Android TV / YaOS and Windows PC gaming handoff. |
| 🔐 **File verification** | [TV and phone][checksums] · [Windows Setup][windows_checksums] | Verify the SHA-256 of your download before installing. |

> [!TIP]
> Companion and Setup include **Unsub TV**, **Fixer TV**, and **Unsub YouTube**. You can skip the separate TV APK.

### Step 1. One network

Connect your phone or PC and your TV **to the same home router**. Guest Wi-Fi and client isolation prevent discovery. If you use a VPN on your phone or PC, pause it during setup.

### Step 2. Install the setup app

<details open>
<summary><b>📱 From an Android phone</b> &nbsp;<sub>recommended</sub></summary>
<br>

1. Download [Companion APK][android] onto your phone.
2. Open it and allow installation from your browser or Files app if Android prompts you.
3. Launch **Unsub TV Companion** and choose **Set up a new TV**.

</details>

<details>
<summary><b>💻 From a Windows PC</b></summary>
<br>

1. Download [Unsub TV Setup][windows]. Check the file’s SHA-256 against the [Setup checksums][windows_checksums].
2. Run the downloaded EXE. If only a ZIP is available, extract the entire archive and run `UnsubTV-Setup.exe` from that folder.
3. Choose **New installation** for a new TV or **Update Unsub TV** for an existing installation.

**Updating Setup itself.** Starting with version 1.1.98, select **Check now** and confirm the Setup update when offered. Setup downloads and verifies the file, then restarts. If an older version opens a Save ZIP dialog, download the new [Setup][windows] from the link above once.

</details>

### Step 3. Connect your TV

1. On your TV, open **Settings → System → About** and tap the build number seven times. Return to **System → Developer options**, enable **Wireless debugging**, and allow your home network.
2. Pick your TV in the wizard and confirm its model and IP address. Look up the **connection port** on the main Wireless debugging page.
3. When prompted to pair, open **Pair device with pairing code** on the TV and enter its **pairing port and 6-digit code** (keep the TV popup open until confirmed).

<details>
<summary><b>Where to find the two ports on your TV</b></summary>
<br>

Use the values currently shown on your TV. Ports may change after a reboot.

![Connection port and pairing port](.github/readme/studio/ports-en.svg)

</details>

> [!IMPORTANT]
> **Only forget Wi-Fi on your TV if the wizard asks while changing the home screen.** Make sure you know the password first. Leave Wi-Fi alone for normal discovery issues.

<details>
<summary><b>The wizard asked me to forget Wi-Fi — why and how?</b></summary>
<br>

Some Android TV firmwares revoke networks saved during initial setup when changing the default launcher. Forget the initial network under **Settings → Network & Internet**, rejoin Wi-Fi from the remote, re-select Unsub TV as home in Settings, and tap **My TV is back online → Scan again** in Companion.

</details>

### Step 4. Enjoy

Confirm prompts on screen until apps finish installing, set Unsub TV as Home, and press <kbd>Home</kbd>. 🍿 Sign in to Unsub YouTube on your TV for personal recommendations; for a clean Fixer TV start without migration, choose **Not needed, start fresh**.

<details>
<summary><b>🔄 Updating</b></summary>
<br>

On the TV, open the **Bell icon → Check** and confirm the update. Your shelves, keys, and settings remain intact, and you can read past updates in **Settings → System → About → What's new**.

Or run **Update Unsub TV** in [Companion][android] / [Setup][windows]. For stable builds only, switch channels in Companion's **⋮** menu or uncheck **Include test releases** in Setup ([Latest stable][stable] · [Checksums][sums]).

</details>

<details>
<summary><b>🧯 Troubleshooting connection</b></summary>
<br>

- Verify both devices are on the same router/subnet (Ethernet on TV is fine).
- Pause VPNs on your phone, PC, or TV during setup.
- Re-check the Wireless debugging port on the TV if the TV rebooted.
- Once paired, you only need the main connection IP/port.

</details>

**Requirements:** Android TV or Google TV running Android 8.0+ (API 26). Companion requires Android 8.0+.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Why

Paying for five to seven services just to jump between five apps before dinner gets exhausting.

**Unsub TV gives your couch one unified screen.** YouTube search and recommendations, films, your favorite apps, HDMI inputs, and personal watchlists controlled from your TV remote — zero subscriptions, zero ads, zero Unsub account.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Features

<table>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/home.jpg" alt="Home screen">
      <h3>🏠 One home screen</h3>
      YouTube and films beside your pinned apps, framed by a subtle glowing focus contour built for couch distance.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/voice.jpg" alt="Voice search">
      <h3>🎙️ Pick & speak</h3>
      Choose <b>Films</b> or <b>YouTube</b> on glass before speaking, with a relaxed 3.5s pause window. <a href=".github/readme/shots/en/voice-results.jpg">Sample results</a>.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/lists.jpg" alt="My shelf">
      <h3>🔖 Filtered shelves</h3>
      Movies and YouTube videos live together in Continue and Watch later with an inline <b>All · Films · YouTube</b> switch.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/movie.jpg" alt="Film actions">
      <h3>⚡ Everything in one press</h3>
      Watch, save for later, mark watched, hide, jump to related videos, or switch YouTube player by holding <kbd>OK</kbd>.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/companion.jpg" alt="Android Companion">
      <h3>📱 Phone companion</h3>
      Installs updates, types long text via Wi-Fi/QR, opens shelves, and configures Groq, TMDB, and Amnezia VPN.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/settings.jpg" alt="Settings">
      <h3>🛠️ Glass & control</h3>
      Launcher settings, Ultra refraction glass, HDMI switcher, remote keys, 10 palettes, and sleep timer in English and Russian.
    </td>
  </tr>
</table>

<details>
<summary><b>Film sheets & Ultra glass refraction</b></summary>
<br>

Pre-fetches cached artwork cleanly without blocking navigation, while **Ultra** glass bends real backdrop imagery inside panels and applies soft frosted edge glow across top buttons.

</details>

<details>
<summary><b>Screensaver & ten colour palettes</b></summary>
<br>

Waves ripple across the topographic terrain when digits change under **Settings → Screen and sound → Colour theme** and **Screensaver quality**.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset=".github/readme/shots/en/screensaver.jpg">
  <img src=".github/readme/anim/screensaver-en.webp" width="100%" alt="Glass clock and waves on screensaver terrain">
</picture>

</details>

<details>
<summary><b>TikTok & Amnezia VPN</b></summary>
<br>

Launch **All apps → TikTok** (or OpenTikTok on Android TV 11+) routed through your own `vpn://` Amnezia split-tunnel profile, while Fixer TV connects directly.

</details>

<img src=".github/readme/divider.svg" width="100%" alt="">

## HDMI & Unsub TV Bridge

- Press **HDMI** in the top bar (or say *"Open HDMI"*):
  - **HDMI-CEC:** Discovers connected CEC sources, offers *Wait for power-on* for consoles, and alerts clearly if a connected PC lacks CEC.
  - **Wireless [Bridge APK][bridge_apk]:** Sideload onto your TV (including YaOS) and pair via a 1-time TLS code so your box or phone can switch physical HDMI inputs over Wi-Fi.
  - **Windows Gaming Handoff ([Bridge EXE][bridge_exe]):** Routes Windows display & audio to your TV, switches TV HDMI input, launches Steam Big Picture, and restores your desktop monitor setup afterward.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Remote

| Button | Action |
| :-- | :-- |
| <kbd>🎤</kbd> | Opens **Films / YouTube** source picker → starts voice search (3.5s pause); pressing again inside search listens immediately |
| <kbd>OK</kbd> | Open highlighted card, toggle **All · Films · YouTube**, or run action |
| <kbd>OK</kbd> *hold* | Action menu: **Watch**, **Watch later**, **Related videos**, **Other player**, **Watched**, or **Hide** |
| <kbd>▼</kbd> | Move down to app dock, Continue, and Watch later shelves |
| <kbd>Menu</kbd> | Refresh home recommendations or open card menu in YouTube search |
| <kbd>Home</kbd> | Return to Unsub TV |

<img src=".github/readme/divider.svg" width="100%" alt="">

## How it works

```mermaid
flowchart LR
    phone["📱 Companion<br/>Android phone"] -- "install · update · remote" --> tv
    pc["💻 Windows Setup"] -- "install · update" --> tv
    tv(["📺 Unsub TV<br/>your home screen"])
    yt["▶️ YouTube search & feed"] <--> tv
    films["🎬 Catalog · TMDB · Groq"] <--> tv
    bridge["🔌 HDMI Bridge (TV / PC)"] <-- "TLS + PIN · HDMI switch" --> tv
    rel[("GitHub Releases")] -. "new versions" .-> phone
    rel -. "new versions" .-> pc
    rel -. "remote updates" .-> tv
```

<img src=".github/readme/divider.svg" width="100%" alt="">

## FAQ

<details>
<summary><b>Is it really free?</b></summary>
<br>
Yes. No subscriptions, no ads, no paid tiers.
</details>

<details>
<summary><b>Can I restore my factory TV home screen?</b></summary>
<br>
Yes. Open <b>Settings → Home screen → Home display → Factory mode</b> anytime. All apps and accounts remain untouched.
</details>

<details>
<summary><b>Do my phone or PC need to stay on?</b></summary>
<br>
No. They are only needed for setup, updates, or optional PC gaming via Bridge. Your TV runs standalone.
</details>

<details>
<summary><b>Do I need a Groq key?</b></summary>
<br>
No — catalog title search and YouTube search work without one. Add a <a href="https://console.groq.com/keys">Groq API key</a> in Companion only if you want natural-language film recommendations.
</details>

<details>
<summary><b>Which devices are supported?</b></summary>
<br>
Android TV and Google TV boxes and TVs with Android 8.0 or later. Primary test hardware: Xiaomi TV Box S (3rd gen), Android 14.
</details>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Roadmap

- [x] English and Russian across TV app, Android Companion, and Windows Setup
- [x] Install and update from phone, PC, or on-TV Bell
- [x] Voice source picker (**Films / YouTube**), 3.5s pause window, and fast repeat mic
- [x] YouTube videos in Continue & Watch later plus reusable **All · Films · YouTube** filter switch
- [x] Illustrated release history ("What's new") and soft frosted top button glow
- [x] HDMI-CEC switcher and wireless HDMI Bridge (APK + Windows EXE)
- [x] Frosted-glass screensaver clock, 10 palettes, and dark adaptive relief

<img src=".github/readme/divider.svg" width="100%" alt="">

## Privacy

Unsub TV keeps settings, watchlists, recently opened films and YouTube videos, and cached recommendations on your TV. Optional Groq keys are encrypted via Android Keystore and only transmit description queries when used. Voice search uses your TV's system speech recognizer.

## Support

Unsub TV is free and always will be. If it saved you a subscription or two, ⭐ star the repo and tell a friend.

## License and credits

Unsub TV is proprietary. All rights reserved. Third-party components retain their respective licenses.

Tour and screensaver captures reflect demo content; your home screen reflects your installed apps and lists.

Screensaver terrain is based on Topography from [React Bits](https://github.com/DavidHDev/react-bits) by David Haz (MIT + Commons Clause, [license](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)).

The tour features the [Interstellar poster](https://www.impawards.com/2014/interstellar_ver2.html), poster art from Wikipedia film articles, and video thumbnails from [GoPro](https://www.youtube.com/watch?v=wTcNtgA6gHs) and [Costa Rica in 4K](https://www.youtube.com/watch?v=LXb3EKWsInQ). Posters, thumbnails, and icons belong to their respective owners.

<div align="center">
<br>
<img src=".github/readme/divider.svg" width="60%" alt="">
<br>
<sub>Made for evenings on the couch · <a href="#readme">back to top ↑</a></sub>
</div>

[release]: https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.5.2
[android]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.5.2/UnsubTV-Companion-0.2.95.apk
[windows_release]: https://github.com/Startupingarage/unsub-tv-releases/releases/tag/setup-v1.1.98
[windows_checksums]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/setup-v1.1.98/SHA256SUMS.txt
[windows]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/setup-v1.1.98/UnsubTV-Setup-1.1.98.exe
[tv]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.5.2/UnsubTV-3.5.2-211.apk
[bridge_apk]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.5.2/Unsub-TV-Bridge.apk
[bridge_exe]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.5.2/Unsub-TV-Bridge.exe
[checksums]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.5.2/SHA256SUMS.txt
[stable]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest
[sums]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest/download/SHA256SUMS.txt
