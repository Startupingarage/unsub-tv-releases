<div align="center">

<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/latest">
  <picture>
    <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset=".github/readme/studio/hero-en-mobile-still.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset=".github/readme/studio/hero-en-still.svg">
    <source media="(max-width: 640px)" srcset=".github/readme/studio/hero-en-mobile.svg">
    <img src=".github/readme/studio/hero-en.svg" alt="Unsub TV · Home, search, watchlists and a glass clock on Android TV and Google TV" width="100%">
  </picture>
</a>

[Русский](README.md) · **English** · **Free** · Android 8+

<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/latest"><img src="https://img.shields.io/github/v/release/Startupingarage/unsub-tv-releases?sort=date&amp;style=flat-square&amp;label=Stable&amp;labelColor=202642&amp;color=bed4ff" alt="Latest stable release"></a> <a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img src="https://img.shields.io/github/v/release/Startupingarage/unsub-tv-releases?include_prereleases&amp;sort=date&amp;style=flat-square&amp;label=Preview&amp;labelColor=202642&amp;color=d1bcff" alt="Newest release, including alpha builds"></a> <a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img src="https://img.shields.io/github/downloads/Startupingarage/unsub-tv-releases/total?style=flat-square&amp;label=Downloads&amp;labelColor=202642&amp;color=9fcaff" alt="Total asset downloads"></a>

[**Download stable**][stable] · [**All releases and alphas**][all]

<a href="#android"><img src=".github/readme/studio/android.svg" alt="Install from an Android phone" width="31%"></a> <a href="#windows"><img src=".github/readme/studio/windows.svg" alt="Install from a Windows PC" width="31%"></a> <a href="#tv-apk"><img src=".github/readme/studio/tv.svg" alt="Install directly on your TV" width="31%"></a>

[Setup](#setup) · [Remote](#remote) · [Screensaver](#screensaver) · [Help](#help)

</div>

## Tour

Press <kbd>Home</kbd> to bring up films, YouTube recommendations and your favourite apps. **Unsub TV** remembers where you stopped and keeps titles you saved for later in My lists. You can [bring back the original Home screen](#help) at any time.

![A film in focus on the Unsub TV home screen](.github/readme/shots/en/home-movie.jpg)

**Already using Unsub TV?** On your TV, open the **bell → Check** and confirm the update. Your lists and settings stay in place. Find the release history under **Settings → System → About → What’s new**.

**On the alpha channel**, Unsub TV prepares glass effects and cached posters before the first visit to film details. Open **All apps** to try [built-in TikTok over VPN](#tiktok-and-vpn).

## Setup

Choose the [stable release][stable] for everyday use or [browse alpha releases][all] to try new features early. Expand **Assets** at the bottom of the release. You only need **one file**.

### Android

**The easiest way to get started.** Download `UnsubTV-Companion-*.apk` from [stable release assets][stable] to your Android phone, install Companion and select **Set up a new TV**. You can use the phone as a remote afterwards.

### Windows

Download `UnsubTV-Setup-*.zip` from [stable release assets][stable] to your PC. Extract **the entire archive**, run `UnsubTV-Setup.exe` from the extracted folder and choose **New installation**.

### TV APK

To install just the Home app manually, download `UnsubTV-<version>-<build>.apk` from [stable release assets][stable] on your TV. Look for a number immediately after `UnsubTV-`. The file with `Companion` in its name is for your phone.

> [!TIP]
> Companion and Setup both include Unsub TV, Fixer TV and Unsub YouTube. You can skip the separate TV APK when using either installer. Your TV and Android phone need Android 8.0 or later. Home replacement depends on the TV firmware.

### Connect your TV to the installer

1. **Use one home network.** Connect the phone or PC and the TV to the same router. Ethernet works for the TV. Guest Wi-Fi may prevent your devices from seeing each other.
2. **Enable debugging on the TV.** Open **Settings → System → About** and press the build number seven times. Go back to **System → Developer options**, enable **Wireless debugging** and allow it on your home network.
3. **Pair the devices.** In the installer, check the TV model and address. If prompted for a code, open **Pair device with pairing code** on the TV and leave the dialog open until pairing finishes. Use the port in the code dialog for pairing and the port on the main debugging screen for connecting. Enter the values shown on your TV.

   ![Example. The same IP with port 37211 for connecting and port 39841 for pairing.](.github/readme/studio/ports-en.svg)

4. **Choose apps.** Confirm the prompts on your TV and wait for each app to finish installing. Set Unsub TV as the Home screen and test the <kbd>Home</kbd> button.
5. **Start watching.** Sign in to your Unsub YouTube profile for personal recommendations. When opening Fixer TV without importing data, choose to start fresh. Groq and VPN can wait. You can now turn off your phone or PC.

> [!IMPORTANT]
> **Forget a Wi-Fi network only if the installer explicitly asks during Home setup.** Make sure you know the password first. If discovery fails, leave the network in place. [How to reconnect](#help)

<p align="center">
  <img src=".github/readme/3312/en/home.png" width="31%" alt="Companion home and setup options">
  <img src=".github/readme/3312/en/wifi.png" width="31%" alt="Password check before reconnecting Wi-Fi">
  <img src=".github/readme/3312/en/groq.png" width="31%" alt="Adding a dedicated Groq key">
</p>

## Remote

**Remember the plot but forgot the title?** With Groq connected, press the microphone and ask for “an animated film about a dragon”. Title search works without a key. To type on your phone, scan the QR code on the search screen.

<p align="center">
  <img src=".github/readme/shots/en/voice-results.jpg" width="49%" alt="Voice search results for a film description">
  <img src=".github/readme/shots/en/movie.jpg" width="49%" alt="Film details, playback, lists and trailers">
</p>

- Hold <kbd>OK</kbd> on a recommendation to open details, save it for later, mark it as watched or find similar titles.
- Press <kbd>Menu</kbd> on Home to refresh recommendations.
- Open **My lists** to resume watching or find titles you saved.

<details>
<summary><b>See My lists and the lower rows on Home</b></summary>

<p align="center">
  <img src=".github/readme/shots/en/lists.jpg" width="49%" alt="My lists with saved films">
  <img src=".github/readme/shots/en/home-rows.jpg" width="49%" alt="Continue watching and watch later rows">
</p>

</details>

## Screensaver

When a clock digit changes, a wave of light rolls across the terrain. Pick one of ten palettes under **Settings → Screen and sound → Colour theme**, then open **Screensaver preview** to see it on your TV.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset=".github/readme/3312/moonlight.png">
  <img src=".github/readme/anim/screensaver.webp" width="100%" alt="Glass clock and waves of light across the screensaver">
</picture>

Set **Glass effects** and **Screensaver quality** separately. Start with **Auto**. Try **Light** on slower hardware, or **Full** and **Ultra** on faster devices. Ultra refraction requires Android 13 or later and hardware rendering. You can also use photos as your background.

<details>
<summary><b>See four screensaver palettes</b></summary>

<p>
<img src=".github/readme/3312/ultraviolet.png" width="49%" alt="Ultraviolet">
<img src=".github/readme/3312/moonlight.png" width="49%" alt="Moonlight">
<img src=".github/readme/3312/champagne.png" width="49%" alt="Champagne">
<img src=".github/readme/3312/sakura.png" width="49%" alt="Sakura">
</p>

</details>

## Help

<details>
<summary><b>How do I restore the original Home screen?</b></summary>

Open **Settings → Home screen → Home display → Factory mode**. To switch back, open Unsub TV from your apps and select Unsub TV in the same menu.

</details>

<details>
<summary><b>Which port do I need if the TV is missing or pairing fails?</b></summary>

For the connection, use the IP address and port on the main **Wireless debugging** page. Enter them manually if discovery fails.

For pairing, use the port and six-digit code from **Pair device with pairing code**. Open the window again if the code expires. After pairing, return to the main connection address. If the TV only shows USB debugging, check the developer options guide in Companion. Network debugging depends on the firmware.

</details>

<details>
<summary><b>Why does the installer ask me to forget Wi-Fi? How do I reconnect?</b></summary>

On some TVs Android can remove the network saved during first setup when switching Home. The installer pauses so you can save the network again from TV settings. If discovery alone failed, leave your networks alone.

1. Check that you know the password. If you do not know it, stop here. Your apps will remain on the TV.
2. On the TV, open **Settings → Network and Internet** and choose **Forget network** for the network saved during first setup. Switching Wi-Fi off leaves the saved entry in place. Keep your phone online. The TV will disconnect temporarily.
3. Rejoin your home Wi-Fi. In Unsub TV settings, select Unsub TV as Home again.
4. Open **Wireless debugging** on the TV. On the phone, tap **My TV is back online** and scan again. Check that you selected the same TV. Its IP and port may have changed.

</details>

<details>
<summary><b>Where can I add or replace a Groq key after setup?</b></summary>

Open **Groq key** on the Companion home screen. [Create a separate key for Unsub TV](https://console.groq.com/keys) with **Create API Key**. Paste the complete key, connect Groq and wait for verification. A TMDB key or an Amnezia code will not work here. Title search works without Groq.

</details>

<details>
<summary><b>How do I get stable updates and check downloads?</b></summary>

Select the stable channel in Companion’s **⋮** menu or clear **Include test releases** in Setup. For manual downloads use the [latest stable release][stable]. Compare the file’s SHA-256 with the [stable checksums][sums]. Each alpha has its own **SHA256SUMS.txt** under **Assets**.

</details>

## TikTok and VPN

**Built-in playback in the alpha.** Open **All apps → TikTok** or say “Open TikTok”. The player needs Android System WebView, network debugging and a verified Amnezia route for Unsub TV. If Unsub TV is already in the tunnel, no separate APK is required. The page closes if the route is lost.

**Up / Down** switch clips, **OK** pauses or resumes playback, and **Menu** opens QR sign-in. TikTok may request sign-in or your date of birth.

- **New installation.** Select the apps before importing a profile. Both installers route detected TikTok, Instagram, YouTube and Unsub TV apps through Amnezia. Fixer TV connects directly.
- **Existing profile.** The installer keeps it. Add any missing apps to the list routed through Amnezia, reconnect the VPN and run the check again under **VPN and server**.
- **Standalone apps.** Android TV 11 and later support optional OpenTikTok with an independent route check. The installer opens Google Play on the TV for Instagram TV. If available, install it and return for verification. You can skip this step.

## Privacy

Settings, lists, recent titles and cached recommendations stay on the TV. Android Keystore protects your Groq key. Search by description sends your query to Groq. Voice input uses the TV’s system speech recognizer.

## Support

Unsub TV is free. If you find it useful, star the repository or share the [releases page][all].

<details>
<summary><b>License and credits</b></summary>

Unsub TV is proprietary. All rights reserved. Third-party components keep their own licenses.

The screensaver background is based on the Topography component from [React Bits](https://github.com/DavidHDev/react-bits) by David Haz (MIT + Commons Clause, [license](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)).

Screenshots and recordings use Android TV and phone emulators with demo data. Showcase posters and stills come from the Blender open movies — Sintel, Big Buck Bunny, Tears of Steel (CC BY 3.0, Blender Foundation), Cosmos Laundromat (CC BY 4.0, Blender Institute), Sprite Fright (CC BY 4.0, Blender Studio), Elephants Dream (CC BY 2.5, Orange Open Movie Project). The YouTube video titles in the showcase are made up. Photographs from Wikimedia Commons — Kevin M. Gill (CC BY 4.0), Giles Laurent (CC BY-SA 4.0).

</details>

[Back to top ↑](README.en.md)

[all]: https://github.com/Startupingarage/unsub-tv-releases/releases
[stable]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest
[sums]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest/download/SHA256SUMS.txt
