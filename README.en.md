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
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img alt="Latest version including pre-releases" src="https://img.shields.io/github/v/release/Startupingarage/unsub-tv-releases?include_prereleases&sort=date&style=for-the-badge&label=version&color=92baff&labelColor=131d32"></a>
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/Startupingarage/unsub-tv-releases/total?style=for-the-badge&label=downloads&color=adc8f6&labelColor=131d32"></a>
<img alt="Android TV 8.0+" src="https://img.shields.io/badge/Android%20TV-8.0%2B-a6a8f4?style=for-the-badge&labelColor=131d32">
<img alt="Price: free" src="https://img.shields.io/badge/price-%240%20forever-a2ceff?style=for-the-badge&labelColor=131d32">
</p>

<br><br>

<p align="center">
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-Companion-0.2.80.apk"><img alt="Download for Android phone" src=".github/readme/btn-android-en.svg" height="56"></a>&nbsp;
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-Setup-1.1.82.zip"><img alt="Download for Windows PC" src=".github/readme/btn-windows-en.svg" height="56"></a>&nbsp;
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-3.3.16-196.apk"><img alt="Download the TV APK" src=".github/readme/btn-tv-en.svg" height="56"></a>
</p>

<sub><a href="https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.3.16"><b>3.3.16 · alpha</b></a> &nbsp;·&nbsp; <a href="https://github.com/Startupingarage/unsub-tv-releases/releases/latest">Stable release</a></sub>

<br>

[**🚀 Quick start (install)**](#quick-start) &nbsp;·&nbsp; [**Why**](#why) &nbsp;·&nbsp; [**Features**](#features) &nbsp;·&nbsp; [**Remote**](#remote) &nbsp;·&nbsp; [**How it works**](#how-it-works) &nbsp;·&nbsp; [**FAQ**](#faq) &nbsp;·&nbsp; [**Privacy**](#privacy)

<br>

<img alt="Unsub TV on a TV: home screen, focused movie, film details, My shelf, voice search results, more rows" src=".github/readme/tour-en.svg" width="100%">

</div>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Quick start

> [!IMPORTANT]
> **[The latest release][release]** has three installation options. Pick one for your device. For phone or PC setup, connect both devices to the same home network.

### What to download

| Device | File in Releases | What it is |
| :-- | :-- | :-- |
| 📱 **Android phone** | [Companion APK][android] | **Recommended.** Installs and updates Unsub TV and works as a remote. |
| 💻 **Windows PC** | [Setup ZIP][windows] | Installs and updates apps from your PC. |
| 📺 **The TV itself** | [TV APK][tv] | Just the TV app for manual installation or updates. |
| 🔐 **File verification** | [SHA256SUMS.txt][checksums] | Check the SHA-256 of your download before installing. |

> [!TIP]
> Companion and Setup include Unsub TV, Fixer TV and Unsub YouTube. You can skip the separate TV APK.

### Step 1. One network

Connect the phone or PC and the TV to **the same home router**. A guest network or "client isolation" in the router blocks the connection. A VPN on the phone or PC can block the local network too, so turn it off for the setup.

### Step 2. Get the installer

<details open>
<summary><b>📱 From an Android phone</b> &nbsp;<sub>recommended</sub></summary>
<br>

1. Download the [Companion APK][android] on your phone.
2. Open it. If Android asks for permission to install, allow it only for the app you opened the APK with (browser or Files).
3. Launch **Unsub TV Companion** and choose **Set up a new TV**.

</details>

<details>
<summary><b>💻 From a Windows PC</b></summary>
<br>

1. Download the [Setup ZIP][windows] on your PC.
2. Extract the **whole** archive and open the extracted folder.
3. Run `UnsubTV-Setup.exe` and choose **New installation**. If Windows warns about an unknown publisher, check the file against `SHA256SUMS.txt` first.

</details>

### Step 3. Connect the TV

1. On your TV, open **Settings → System → About**. Press the build number seven times. Go back to **System → Developer options**, enable **Wireless debugging** and allow it on your home network.
2. Select your TV in the installer. Check its model and address. The main debugging page shows the **connection port**.
3. If prompted for a code, open **Pair device with pairing code** on the TV. Enter the **pairing port and six-digit code from this dialog**. Leave it open until pairing finishes. Already paired devices only need the connection address.

<details>
<summary><b>Where to find both ports on the TV</b></summary>
<br>

Use the numbers from your own TV. Ports can change after a restart.

![Connection and pairing ports](.github/readme/studio/ports-en.svg)

</details>

> [!IMPORTANT]
> **Forget Wi-Fi only if the installer asks during Home setup.** Make sure you know the password first. If discovery fails, leave the network in place.

<details>
<summary><b>Why does the installer ask me to forget Wi-Fi? How do I reconnect?</b></summary>
<br>

On some TVs Android can remove the network saved during first setup when switching Home. The installer pauses so you can save the network again from TV settings. If discovery alone failed, leave your networks alone.

1. Check that you know the password. If you do not know it, stop here. Your apps will remain on the TV.
2. On the TV, open **Settings → Network and Internet** and choose **Forget network** for the network saved during first setup. Switching Wi-Fi off leaves the saved entry in place. Keep your phone online. The TV will disconnect temporarily.
3. Rejoin your home Wi-Fi. In Unsub TV settings, select Unsub TV as Home again.
4. Open **Wireless debugging** on the TV. On the phone, tap **My TV is back online** and scan again. Check that you selected the same TV. Its IP and port may have changed.

</details>

### Step 4. Done

Choose your apps, confirm the prompts on the TV and wait for each app to finish installing. Set Unsub TV as the Home screen and press <kbd>Home</kbd> on the remote. 🍿

Sign in to your Unsub YouTube profile for personal recommendations. When opening Fixer TV without importing data, choose to start fresh. Groq and VPN can wait.

<details>
<summary><b>🔄 How to update</b></summary>
<br>

Open the **bell → Check** on the TV and confirm the update. Your lists and settings stay in place. Find the release history under **Settings → System → About → What’s new**.

For phone or PC updates, download [Companion][android] or [Setup][windows] and choose **Update Unsub TV**. For stable updates only, select the stable channel in Companion’s **⋮** menu or clear **Include test releases** in Setup. The [stable release][stable] has [its own checksums][sums].

</details>

<details>
<summary><b>🧯 Can't connect?</b></summary>
<br>

- Make sure both devices are on the same home network. The TV can use Ethernet.
- Turn off the VPN on the phone or PC and on the TV while connecting.
- After a TV reboot the debugging port may change. Refresh the search in the wizard or enter the current address from the debugging screen.
- If the devices are already paired, you don't need the code again. Use the connection address.

</details>

**Supported devices** include Android TV and Google TV devices with Android 8.0 or later (API 26). Companion also needs Android 8.0 or later. Home screen replacement depends on the firmware.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Why

You pay for five to seven services, then spend the evening jumping between five to seven apps looking for one film. After work you just want to sit down and press play.

**Unsub TV is one home screen for all of it.** YouTube recommendations, films, your apps and your own lists live on one screen you can drive with a plain remote. No Unsub account, no ads, no subscription. It is free and stays free. The project lives on donations only.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Features

<table>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/home.jpg" alt="Home screen">
      <h3>🏠 One home screen</h3>
      Recommendations from YouTube and films next to your favorite apps. Focus glows, so you see it from the couch.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/voice-results.jpg" alt="Voice search results">
      <h3>🎙️ Just say it</h3>
      Press the mic button and say a title. With a Groq key you can also search by description. Try saying <i>“classic sci-fi”</i>.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/lists.jpg" alt="My shelf">
      <h3>🔖 My shelf</h3>
      Watch later, continue watching, watched and “don’t suggest”. Everything stays on the TV.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/movie.jpg" alt="Movie card actions">
      <h3>⚡ One click actions</h3>
      Watch, save for later, mark as watched, hide, find similar. Hold <kbd>OK</kbd> on any card.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/companion.jpg" alt="Android Companion">
      <h3>📱 Phone as a remote</h3>
      The Companion installs and updates the TV app, types searches for you and opens your lists. You can also change the Groq key from its home screen.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/settings.jpg" alt="Settings">
      <h3>🛠️ Yours to tune</h3>
      Home screen, search, screen and sound, remote and sleep timer. English and Russian out of the box.
    </td>
  </tr>
</table>

<details>
<summary><b>Film details and Ultra glass</b></summary>
<br>

Highlight **Open details** on Home, or hold <kbd>OK</kbd> in Search or My shelf. Unsub TV starts reading the full-size poster from its cache. If it is missing, the app requests it when you open details.

On Ultra, Unsub TV prepares the glass panel and buttons in advance. The update dialog and What’s new refract the blurred Home screen all the way to the edges. [Read the 3.3.16 release notes](https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.3.16).

</details>

<details>
<summary><b>Screensaver and ten colour themes</b></summary>
<br>

When a clock digit changes, a wave of light rolls across the terrain. Pick one of ten palettes under **Settings → Screen and sound → Colour theme**, then open **Screensaver preview** to see it on your TV.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset=".github/readme/shots/en/screensaver.jpg">
  <img src=".github/readme/anim/screensaver-en.webp" width="100%" alt="Glass clock and waves of light across the screensaver">
</picture>

Set **Glass effects** and **Screensaver quality** separately. Start with **Auto**. Try **Light** on slower hardware, or **Full** and **Ultra** on faster devices. Ultra refraction requires Android 13 or later and hardware rendering. You can also use photos as your background.

</details>

<details>
<summary><b>TikTok and VPN</b></summary>
<br>

**Built-in playback in the alpha.** Open **All apps → TikTok** or say “Open TikTok”. The player needs Android System WebView, network debugging and a verified Amnezia route for Unsub TV. If Unsub TV is already in the tunnel, no separate APK is required. The page closes if the route is lost.

**Up / Down** switch clips, **OK** pauses or resumes playback, and **Menu** opens QR sign-in. TikTok may request sign-in or your date of birth.

- **New installation.** Select the apps before importing a profile. Both installers route detected TikTok, Instagram, YouTube and Unsub TV apps through Amnezia. Fixer TV connects directly.
- **Existing profile.** The installer keeps it. Add any missing apps to the list routed through Amnezia, reconnect the VPN and run the check again under **VPN and server**.
- **Standalone apps.** Android TV 11 and later support optional OpenTikTok with an independent route check. The installer opens Google Play on the TV for Instagram TV. If available, install it and return for verification. You can skip this step.

</details>

<details>
<summary><b>Everything else it does</b></summary>
<br>

- **Search by description.** Add your own Groq key and ask for “space sci-fi from the 70s”. Search by title works without it.
- **Type from your phone.** Scan the QR on the TV and send text from the phone instead of typing with arrows.
- **Updates from your remote.** Open the bell and choose Check. Settings, lists and keys stay in place.
- **Easy way back.** One switch in settings returns the stock home screen of your TV.
- **Light on old boxes.** Static background, limited downloads and no focus zoom when RAM is low.
- **Works on its own.** After setup the TV needs neither the phone nor an always-on PC.

</details>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Remote

| Press | What happens |
| :-- | :-- |
| <kbd>🎤</kbd> | Voice search |
| <kbd>OK</kbd> | Select the highlighted item |
| <kbd>OK</kbd> *hold* | Open the actions menu, view details, save for later or find similar titles |
| <kbd>▼</kbd> | Scroll down to continue watching and watch later |
| <kbd>Menu</kbd> | Refresh recommendations on Home |
| <kbd>Home</kbd> | Back to Unsub TV |

<img src=".github/readme/divider.svg" width="100%" alt="">

## How it works

```mermaid
flowchart LR
    phone["📱 Companion<br/>Android phone"] -- "install · update · remote" --> tv
    pc["💻 Windows Setup"] -- "install · update" --> tv
    tv(["📺 Unsub TV<br/>your home screen"])
    yt["▶️ YouTube"] -- "your recommendations" --> tv
    films["🎬 Film catalog"] -- "search · posters" --> tv
    rel[("GitHub Releases")] -. "new versions" .-> phone
    rel -. "new versions" .-> pc
    rel -. "updates from the remote" .-> tv
```

<img src=".github/readme/divider.svg" width="100%" alt="">

## FAQ

<details>
<summary><b>Is it really free?</b></summary>
<br>
Yes. No subscription, no ads, no paid tier. The project lives on donations only.
</details>

<details>
<summary><b>Will I lose my stock TV home screen?</b></summary>
<br>
No. <b>Settings → Home screen → Home display → Factory mode</b> brings it back. To return, open Unsub TV from the app list and switch it back. Apps and accounts stay where they are.
</details>

<details>
<summary><b>Does the TV need my phone or PC to stay on?</b></summary>
<br>
No. They are needed for setup and updates. After that the TV works on its own.
</details>

<details>
<summary><b>Do I need a Groq key and where can I change it?</b></summary>
<br>

No. Title search works without it. For search by description, open **Groq key** on the Companion home screen. [Create a separate key for Unsub TV](https://console.groq.com/keys) with **Create API Key**. Paste the complete key and wait for verification. You can replace it there later. A TMDB key or an Amnezia code will not work here.

</details>

<details>
<summary><b>Which devices are supported?</b></summary>
<br>
Android TV and Google TV boxes and TVs with Android 8.0 or later. The main test device is a Xiaomi TV Box S (3rd gen) with Android 14.
</details>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Roadmap

- [x] English and Russian in the TV app, Android Companion and Windows Setup
- [x] Install and update from a phone or a PC
- [x] Voice search and search by description
- [x] My shelf with watch later, continue, watched, don’t suggest
- [x] New home screen with a big hero card
- [x] Updates from the bell and release history on the TV
- [x] Glass clock, ten palettes and separate screensaver quality controls

<img src=".github/readme/divider.svg" width="100%" alt="">

## Privacy

Unsub TV keeps settings, lists, recently opened titles and cached recommendations on the TV. If you add a Groq key, the app encrypts it with Android Keystore and sends the request text to Groq only when you use search by description. Voice input uses the TV’s system speech recognizer.

## Support

Unsub TV is free and always will be. If it saved you a subscription or two, ⭐ star the repo and tell a friend.

## License and credits

Unsub TV is proprietary. All rights reserved. Third-party components keep their own licenses.

The tour and screensaver show a test build of Unsub TV 3.3.16 on an Android TV emulator with demo data. Wikimedia Commons photographs by Kevin M. Gill, Jakub Hałun (CC BY 4.0), Michal Klajban, Giles Laurent, Gerda Arendt (CC BY-SA 4.0), Sonse (CC BY 2.0), NASA (public domain). The film posters in the tour are in the public domain.

The screensaver background is based on the Topography component from [React Bits](https://github.com/DavidHDev/react-bits) by David Haz (MIT + Commons Clause, [license](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)).

Screenshots and recordings use Android TV and phone emulators with demo data. Showcase posters and stills come from the Blender open movies — Sintel, Big Buck Bunny, Tears of Steel (CC BY 3.0, Blender Foundation), Cosmos Laundromat (CC BY 4.0, Blender Institute), Sprite Fright (CC BY 4.0, Blender Studio), Elephants Dream (CC BY 2.5, Orange Open Movie Project). The YouTube video titles in the showcase are made up. Photographs from Wikimedia Commons — Kevin M. Gill (CC BY 4.0), Giles Laurent (CC BY-SA 4.0).

<div align="center">
<br>
<img src=".github/readme/divider.svg" width="60%" alt="">
<br>
<sub>Made for evenings on the couch · <a href="#readme">back to top ↑</a></sub>
</div>

[release]: https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.3.16
[android]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-Companion-0.2.80.apk
[windows]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-Setup-1.1.82.zip
[tv]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-3.3.16-196.apk
[checksums]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/SHA256SUMS.txt
[stable]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest
[sums]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest/download/SHA256SUMS.txt
