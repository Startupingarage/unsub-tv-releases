[Русский](README.md) · **English**

[![Unsub TV · Films, series and YouTube on one screen](.github/readme/unsub-en.svg)][all]

<div align="center">

[![Newest release including alpha][preview-badge]][all] &nbsp; [![Stable release][stable-badge]][stable]

[**Get the alpha**][all] &nbsp; · &nbsp; [**Stable release**][stable] &nbsp; · &nbsp; [First installation](#first-installation) &nbsp; · &nbsp; [Troubleshooting](#troubleshooting)

</div>

**Unsub TV** replaces the Home screen on Android TV and Google TV. Resume a film, build lists, search by voice and launch apps with your remote. You can restore the original Home screen in Settings.

## Choose a download

**Already have Unsub TV?** Open the **bell → Check** on the TV and select the update. Your lists and settings stay in place. Read the changes under **Settings → System → About → What’s new**.

**First time?** Open the [release list including alpha builds][all] or the [latest stable release][stable]. Expand **Assets** under the release you want and download one file.

| Start on | File | First step |
| --- | --- | --- |
| Android phone | <code>UnsubTV-Companion-*.apk</code> | Install on the phone and select **Install on a new TV**. |
| Windows PC | <code>UnsubTV-Setup-*.zip</code> | Extract the whole archive, run <code>UnsubTV-Setup.exe</code> and choose **New installation**. |
| TV only | <code>UnsubTV-*.apk</code> | For manual installation of Home without a wizard. The version number follows <code>UnsubTV-</code> directly. |

Both installers contain the TV app, Fixer TV and Unsub YouTube. The TV and Android Companion require Android 8.0 or later. Home replacement depends on the TV firmware. Once setup is complete, you can turn off the phone or PC.

> **In the alpha**, portrait posters show more of the top of the frame. Glass menus reveal the artwork underneath, and a change of clock digits sends waves of light across the screensaver. Open **All apps → TikTok** for built-in playback. [Set up the tunnel](#tiktok-and-vpn)

![Unsub TV home with a featured movie](.github/readme/shots/en/home-movie.jpg)

## First installation

1. **Use one router.** Your phone or computer needs to be able to reach the TV. The TV can use Ethernet. Guest Wi-Fi may isolate devices.
2. **On the TV, open developer options.** Under **Settings → System → About**, press the build number seven times. Go back to **System → Developer options**, enable **Wireless debugging** and allow it for your home network.
3. **Find the TV in the installer.** Check the model and address. Confirm prompts on the TV. If prompted for a code, open **Pair device with pairing code** on the TV and keep the window open until pairing finishes.
4. **Choose apps.** Wait for each installation to finish. Follow the prompts to set Home and test your **Home** button. Reconnect Wi-Fi only if the installer explicitly asks.
5. **Finish setup.** Groq and VPN can wait. Sign in to your Unsub YouTube profile on the TV for personal recommendations. When starting Fixer TV without importing data, choose to start fresh.

<p align="center">
<img src=".github/readme/3312/en/home.png" width="30%" alt="Companion home">
<img src=".github/readme/3312/en/wifi.png" width="30%" alt="Wi-Fi reconnection">
<img src=".github/readme/3312/en/groq.png" width="30%" alt="Adding a Groq key">
</p>

### Troubleshooting

<details>
<summary><b>The TV is missing or the code fails</b></summary>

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

## Home and remote

<p>
<img src=".github/readme/shots/en/movie.jpg" width="49%" alt="Movie details">
<img src=".github/readme/shots/en/voice-results.jpg" width="49%" alt="Voice search results">
</p>

Hold **OK** on a recommendation to see more actions, save it for later, mark it as watched or find similar titles. **Menu** refreshes recommendations. Open **My lists** to resume playback or find saved titles. Scan the TV’s QR code to type on your phone.

Use the microphone for voice search. With Groq you can also search by description, for example “Science fiction set in space from the seventies”.

## Glass and screensaver

Open **Settings → Display and sound → Glass effects**. Start with **Auto**. **Light** suits slower devices. **Full** and **Ultra** are available on more powerful hardware. Ultra refraction requires Android 13 and hardware rendering.

![Glass clock and waves on the screensaver terrain](.github/readme/anim/screensaver.webp)

Screensaver quality has its own setting. Open **Screensaver preview** to check motion on your TV. The same section lets you choose photos and one of ten theme palettes.

<details>
<summary><b>See four screensaver palettes</b></summary>

<p>
<img src=".github/readme/3312/ultraviolet.png" width="49%" alt="Ultraviolet">
<img src=".github/readme/3312/moonlight.png" width="49%" alt="Moonlight">
<img src=".github/readme/3312/champagne.png" width="49%" alt="Champagne">
<img src=".github/readme/3312/sakura.png" width="49%" alt="Sakura">
</p>

</details>

## Privacy

Settings, lists, recent titles and cached recommendations stay on the TV. Android Keystore protects your Groq key. Search by description sends your query to Groq. Voice input uses the TV’s system speech recognizer.

## Support

Unsub TV is free. If you find it useful, star the repository or share the [releases page][all].

## License and credits

Unsub TV is proprietary. All rights reserved. Third-party components keep their own licenses.

The screensaver background is based on the Topography component from [React Bits](https://github.com/DavidHDev/react-bits) by David Haz (MIT + Commons Clause, [license](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)).

Screenshots and recordings use Android TV and phone emulators with demo data. Showcase posters and stills come from the Blender open movies — Sintel, Big Buck Bunny, Tears of Steel (CC BY 3.0, Blender Foundation), Cosmos Laundromat (CC BY 4.0, Blender Institute), Sprite Fright (CC BY 4.0, Blender Studio), Elephants Dream (CC BY 2.5, Orange Open Movie Project). The YouTube video titles in the showcase are made up. Photographs from Wikimedia Commons — Kevin M. Gill (CC BY 4.0), Giles Laurent (CC BY-SA 4.0).

[Back to top ↑](#readme)

[all]: https://github.com/Startupingarage/unsub-tv-releases/releases
[stable]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest
[sums]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest/download/SHA256SUMS.txt
[preview-badge]: https://img.shields.io/github/v/release/Startupingarage/unsub-tv-releases?include_prereleases&sort=date&style=for-the-badge&label=Preview&labelColor=1b2647&color=abcaff
[stable-badge]: https://img.shields.io/github/v/release/Startupingarage/unsub-tv-releases?sort=date&style=for-the-badge&label=Stable&labelColor=1b2647&color=c3b9ff
