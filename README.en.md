<div align="center">

<a href="#readme">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/hero-en-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/readme/hero-en-light.svg">
    <img alt="Unsub TV: one screen instead of seven subscriptions" src=".github/readme/hero-en-dark.svg" width="100%">
  </picture>
</a>

[Русский](README.md) · **English**

<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/latest"><img alt="Latest stable version" src="https://img.shields.io/github/v/release/Startupingarage/unsub-tv-releases?style=for-the-badge&label=version&color=3ddc97&labelColor=0d1311"></a>
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/Startupingarage/unsub-tv-releases/total?style=for-the-badge&label=downloads&color=1fb5c9&labelColor=0d1311"></a>
<img alt="Android TV 8.0+" src="https://img.shields.io/badge/Android%20TV-8.0%2B-7b5cff?style=for-the-badge&labelColor=0d1311">
<img alt="Price: free" src="https://img.shields.io/badge/price-%240%20forever-3ddc97?style=for-the-badge&labelColor=0d1311">

<br><br>

<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/latest"><img alt="Download the latest version of Unsub TV" src=".github/readme/btn-latest-en.svg" height="56"></a>

<sub>Install from Android or Windows · the phone or PC and the TV must be on the same home network</sub>

<br>

[**🚀 Quick start**](#quick-start) &nbsp;·&nbsp; [**Why**](#why) &nbsp;·&nbsp; [**Features**](#features) &nbsp;·&nbsp; [**Glass**](#glass) &nbsp;·&nbsp; [**Screensaver**](#screensaver) &nbsp;·&nbsp; [**Remote**](#remote) &nbsp;·&nbsp; [**FAQ**](#faq) &nbsp;·&nbsp; [**Privacy**](#privacy)

<br>

<img alt="Unsub TV home screen: the glass focus flows between cards, then a movie card opens" src=".github/readme/anim/home-ru.webp" width="100%">

<sub>Recorded on an Android TV emulator with demonstration data, Russian interface</sub>

</div>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Quick start

**[Stable release 3.3.12](https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.3.12)** · [Checksums SHA-256](https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.12/SHA256SUMS.txt)

- **Android phone** · [Companion 0.2.76](https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.12/UnsubTV-Companion-0.2.76.apk). Install the APK on your phone and choose **Set up a new TV**.
- **Windows PC** · [Setup 1.1.78](https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.12/UnsubTV-Setup-1.1.78.zip). Extract the entire ZIP, run `UnsubTV-Setup.exe` and choose **New installation**.
- **Manual TV update** · [Unsub TV 3.3.12](https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.12/UnsubTV-3.3.12-192.apk). Skip this download if you use either wizard.

Both installers include the TV app, Fixer TV and Unsub YouTube. Use an Android TV or Google TV device running Android 8.0 or later. Companion requires an Android phone running Android 8.0 or later. Your TV firmware determines whether you can change the default home screen.

**[3.3.13 alpha](https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.3.13)** · Update Unsub TV via the bell and open **All apps → TikTok**. Built-in playback uses the Unsub TV VPN route. If Amnezia already includes Unsub TV, keep your current profile. Network debugging and Android System WebView are required. The site may ask you to sign in or enter a date of birth to continue. Companion 0.2.77 and Setup 1.1.79 also offer a separate OpenTikTok app on Android TV 11+ and open Google Play for Instagram TV. New profiles route installed TikTok, Instagram, YouTube and Unsub TV apps through Amnezia. Fixer TV connects directly.

### Companion 0.2.76 on Android

On Android 13 and later, glass edges refract the mountain backdrop. Older devices use frosted panels. On phones with an accelerometer, tilt the phone to move the scenery under the controls. Clear **⋮ → Tilt to move background** for a static view.

<p align="center">
<img width="29%" alt="My TV" src=".github/readme/3312/en/home.png">
<img width="29%" alt="Reconnecting Wi-Fi" src=".github/readme/3312/en/wifi.png">
<img width="29%" alt="Dedicated Groq key" src=".github/readme/3312/en/groq.png">
</p>

### First installation from a phone

1. **Preparation.** Connect the phone to home Wi-Fi and the TV to the same router over Wi-Fi or Ethernet. Guest networks may isolate devices.
2. **Connection.** On the TV, open Settings → System → About and press the build number seven times. Go back to System → Developer options, enable Wireless debugging and allow your home network. On your phone, tap **Find my TV** and match its IP address. Menu names vary by device.
3. **Apps.** Review the selected TV and apps. Approve requests on the TV and wait for installation to finish.
4. **Home screen.** Follow the prompts on the TV. If Unsub TV asks you to reconnect Wi-Fi, follow the steps below. Once setup succeeds, try the Home button.
5. **Services.** You can skip VPN and Groq. Sign in to Unsub YouTube on the TV for personal recommendations. For a fresh Fixer TV setup without importing a profile, choose **Not needed, start fresh**.

#### Which port do I need?

- **Connection** uses the IP address and port on the main Wireless debugging screen. Enter them manually if discovery misses your TV.
- **Pairing** uses the port and six-digit code in **Pair device with pairing code** on the TV. Enter both on your phone and keep the window open until the TV confirms pairing. Then return to the main address. If the code expires, open the window again.
- If the TV only lists USB debugging, open **Where are Developer options?** in Companion. Network debugging support varies by device.

#### When to forget Wi-Fi on the TV

**Only when Unsub TV reports a network saved during initial Android setup.** For a discovery problem, check your network and the current port first. Leave saved networks alone.

1. Make sure you know the Wi-Fi password. The TV will temporarily lose contact with the phone.
2. On the TV, open Settings → Network & Internet, select the network saved during first setup and choose **Forget network**. Check saved networks out of range as well.
3. Rejoin your home Wi-Fi. In Unsub TV settings, select Unsub TV as the home screen again.
4. On the TV, open Wireless debugging. In Companion, select **My TV is back online** and scan again. Check the current address and port, as both can change. Your apps remain installed.

#### Optional services

- **Groq** finds films from descriptions. Select **Create API Key** to make [a dedicated key for Unsub TV](https://console.groq.com/keys). Paste the full key into the Groq field on your phone. Title search works without it.
- **TMDB** adds recommendations. Connect to the TV and open **⋮ → TMDB key** to see the instructions. Without a key, Similar uses Fixer TV.
- **VPN** uses an Amnezia profile issued by your VPN server. Manage it under **VPN and server**.

### Updates

Open the bell on the TV and select **Check**, or choose **Update Unsub TV** in Companion or Setup. Installing over the existing app preserves settings and lists. To stay on stable builds, select the stable channel in Companion’s ⋮ menu or clear **Include test releases** in Setup.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Why

You pay for five to seven services, then spend the evening jumping between five to seven apps looking for one film. After work you just want to sit down and press play.

**Unsub TV is one home screen for all of it.** YouTube recommendations, films, your apps and your own lists live on one screen you can drive with a plain remote. No Unsub account, no ads, no subscription. It is free and stays free; the project lives on donations only.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Features

<table>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/home-movie.jpg" alt="Home screen with a movie in focus">
      <h3>🏠 One home screen</h3>
      YouTube and film recommendations in one row, Continue and Watch later tabs, your apps below. The focused card is lit by glass, so you see it from the couch.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/movie.jpg" alt="Movie card">
      <h3>🎬 Movie card</h3>
      Watch, save for later, find the trailer, mark as watched, find similar or hide. Hold <kbd>OK</kbd> on any card for the actions.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/lists.jpg" alt="My shelf">
      <h3>🔖 My shelf</h3>
      Watch later, continue watching, watched and “don’t suggest”. Everything stays on the TV.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/voice.jpg" alt="Voice search">
      <h3>🎙️ Just say it</h3>
      Press the mic on the remote and say a title, or describe a mood: <i>“animated dragon movie”</i>, <i>“a comedy for tonight”</i>.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/voice-results.jpg" alt="Search results">
      <h3>🔎 Finds what you meant</h3>
      Results with posters, plus “Did you mean” when the title has a typo.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/en/home-rows.jpg" alt="Lower rows of the home screen">
      <h3>⬇️ One press down</h3>
      Continue watching, Watch later and more recommendations are one <kbd>▼</kbd> away.
    </td>
  </tr>
</table>

<details>
<summary><b>Everything else it does</b></summary>
<br>

- **Search by description.** Add your own Groq key and ask for “space sci-fi from the 70s”. Search by title works without it.
- **Type from your phone.** Scan the QR on the TV and send text from the phone instead of typing with arrows.
- **Updates keep your stuff.** A new version installs over the old one; settings, lists and keys stay.
- **Easy way back.** One switch in settings returns the stock home screen of your TV.
- **Light on old boxes.** On weak hardware the glass simplifies itself, and the background and downloads are limited.
- **Works on its own.** After setup the TV needs neither the phone nor an always-on PC.
- **English and Russian** in the TV app, Companion and Setup.

</details>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Glass

On movie pages, contour lines fade out before they reach the artwork. Glass highlights move with the focus as you use the remote. The focused poster grows a little and casts a soft shadow.

<img alt="Settings: Screen and sound with appearance, glass effects and screensaver preview" src=".github/readme/shots/en/settings.jpg" width="100%">

**Settings → Screen and sound → Glass effects**: Auto, Full, Light or Ultra. In Ultra (Android 13+ with hardware rendering) the background shows through the panels and bends softly at their edges. Light and dark themes live under Appearance.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Screensaver

Glass clock digits over a living Topography relief. When the minute changes, a pulse runs across the relief. Date and local weather sit below.

<img alt="Unsub TV screensaver: glass clock digits over a living relief, a pulse runs across it when the minute changes" src=".github/readme/anim/screensaver.webp" width="100%">

Try it on your TV: **Settings → Screen and sound → Screensaver preview**. Your own photos can be turned on there too.

Choose one of ten palettes under **Settings → Screen and sound → Colour theme**. The four additions are Ultraviolet and Moonlight on the top row, Champagne and Sakura below. The colour applies to interface accents and to the terrain the next time the screensaver starts.

Under **Screensaver quality**, choose Auto, Light, Standard or Ultra. On compatible Android 13+ devices, Ultra targets 1920 × 1080 at 30 fps. A brighter wave passes under the glass clock as the digits change. If playback stutters, switch to Auto. This setting is independent of menu glass effects.

<p align="center">
<img width="49%" src=".github/readme/3312/ultraviolet.png" alt="Ultraviolet">
<img width="49%" src=".github/readme/3312/moonlight.png" alt="Moonlight"><br>
<img width="49%" src=".github/readme/3312/champagne.png" alt="Champagne">
<img width="49%" src=".github/readme/3312/sakura.png" alt="Sakura">
</p>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Remote

| Press | What happens |
| :-- | :-- |
| <kbd>🎤</kbd> | Voice search from anywhere |
| <kbd>OK</kbd> | Open the card |
| <kbd>OK</kbd> *hold* | More actions: later, watched, similar, hide |
| <kbd>▼</kbd> | Scroll down to continue watching and watch later |
| <kbd>Menu</kbd> | Refresh recommendations |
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
    rel -. "new versions" .-> tv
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
No. They are needed for setup. After that the TV works on its own and can update itself from the bell on the home screen.
</details>

<details>
<summary><b>Why doesn't my glass look like the recording?</b></summary>
<br>
On weak boxes Auto picks the light glass so the interface stays smooth. You can switch the mode in <b>Settings → Screen and sound → Glass effects</b>; Ultra needs Android 13+.
</details>

<details>
<summary><b>Do I need a Groq key?</b></summary>
<br>
No. Search by title and voice work without it. The key only enables search by description, and you can add it later during an update.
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
- [x] My shelf: watch later, continue, watched, don’t suggest
- [x] New home screen with a big hero card
- [x] Glass interface and the Ultra mode
- [x] Screensaver with a living relief and a glass clock
- [x] Ten colour themes and guided Wi-Fi recovery in Companion
- [x] Updates right from the TV

<img src=".github/readme/divider.svg" width="100%" alt="">

## Privacy

Unsub TV keeps settings, lists, recently opened titles and cached recommendations on the TV. If you add a Groq key, the app encrypts it with Android Keystore and sends the request text to Groq only when you use search by description. Voice input uses the TV’s system speech recognizer.

## Support

Unsub TV is free and always will be. If it saved you a subscription or two, ⭐ star the repo and tell a friend.

## License and credits

Unsub TV is proprietary. All rights reserved. Third-party components keep their own licenses.

The screensaver background is based on the Topography component from [React Bits](https://github.com/DavidHDev/react-bits) by David Haz (MIT + Commons Clause, [license](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)).

Screenshots and recordings use Android TV and phone emulators with demo data. Showcase posters and stills come from the Blender open movies: Sintel, Big Buck Bunny, Tears of Steel (CC BY 3.0, Blender Foundation), Cosmos Laundromat (CC BY 4.0, Blender Institute), Sprite Fright (CC BY 4.0, Blender Studio), Elephants Dream (CC BY 2.5, Orange Open Movie Project). The YouTube video titles in the showcase are made up. Photographs from Wikimedia Commons: Kevin M. Gill (CC BY 4.0), Giles Laurent (CC BY-SA 4.0).

<div align="center">
<br>
<img src=".github/readme/divider.svg" width="60%" alt="">
<br>
<sub>Made for evenings on the couch · <a href="#readme">back to top ↑</a></sub>
</div>
