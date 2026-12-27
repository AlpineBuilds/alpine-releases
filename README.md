<div align="center">

<img src="assets/alpine-banner.svg" alt="Alpine: your own games, running natively on the AYN Thor" width="100%" />

<p>
  <a href="https://github.com/AlpineBuilds/alpine-releases/releases"><img src="https://img.shields.io/github/v/release/AlpineBuilds/alpine-releases?include_prereleases&style=for-the-badge&label=Latest%20build&color=3FC7A8&labelColor=0E2540" alt="Latest build" /></a>
  <a href="https://github.com/AlpineBuilds/alpine-releases/releases"><img src="https://img.shields.io/github/downloads/AlpineBuilds/alpine-releases/total?style=for-the-badge&label=Downloads&color=6F94B6&labelColor=0E2540" alt="Total downloads" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL--3.0-9BC3D9?style=for-the-badge&labelColor=0E2540" alt="License: GPL-3.0-or-later" /></a>
  <a href="https://ko-fi.com/alpineonandroid"><img src="https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white&labelColor=0E2540" alt="Support Alpine on Ko-fi" /></a>
</p>

**Alpine runs games dumped from your own console natively on Android.**<br />
Built and tuned around the AYN Thor.

**[Download](https://github.com/AlpineBuilds/alpine-releases/releases)** &nbsp;·&nbsp; **[Games](#games)** &nbsp;·&nbsp; **[Devices](#devices)** &nbsp;·&nbsp; **[Getting started](#getting-started)** &nbsp;·&nbsp; **[Report a problem](#something-not-working)**

</div>

---

## Games

Speeds are from my own Thor Max. There's more on each game in [COMPATIBILITY.md](https://github.com/AlpineBuilds/alpine-releases/blob/main/COMPATIBILITY.md), like what's still off and which build it was tested on.

| Game | Status&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Speed on the Thor Max | Played |
| :--- | :--- | :--- | :--- |
| **Pokémon Pokopia** | <img src="assets/status-great.svg" alt="Great" align="middle" /> | 60 fps | First areas |
| **Fire Emblem: Fortune's Weave** | <img src="assets/status-great.svg" alt="Great" align="middle" /> | 30 fps, the game's own speed | Early chapters |
| **Star Fox** | <img src="assets/status-great.svg" alt="Great" align="middle" /> | 55 to 60 fps, lower in cutscenes | Full game |
| **Donkey Kong Bananza** | <img src="assets/status-good.svg" alt="Good" align="middle" /> | 45 to 58 fps, 30 to 40 when a lot is going on | Several layers |
| **Splatoon Raiders** | <img src="assets/status-good.svg" alt="Good" align="middle" /> | 46 to 53 fps in raids, 30 to 40 in the biggest scenes | First few raids |
| **Mario Kart World** | <img src="assets/status-good.svg" alt="Good" align="middle" /> | 34 to 51 fps in races | Races and free roam |
| **Zelda: Ocarina of Time** | <img src="assets/status-good.svg" alt="Good" align="middle" /> | 25 to 40 fps in most places, closer to 20 in the busiest spots | 100% |
| **Orbitals** | <img src="assets/status-good.svg" alt="Good" align="middle" /> | 25 to 30 fps, closer to 20 in the busiest part of the opening | Opening through leaving the settlement |

Great is at or close to full speed, Good runs well but has some slower spots, and Playable is more around 20 fps.

Nothing else has been tested yet, so if you've tried another game, [send a quick report](https://github.com/AlpineBuilds/alpine-releases/issues/new?template=compatibility.yml).

---

## Devices

| Device | Status&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Notes |
| :--- | :--- | :--- |
| **AYN&nbsp;Thor&nbsp;Max** (16&nbsp;GB) | <img src="assets/status-main.svg" alt="Main device" align="middle" /> | What Alpine is built and tested on, so it gets the most attention. |
| **AYN&nbsp;Thor&nbsp;Pro** (12&nbsp;GB) | <img src="assets/status-works.svg" alt="Works" align="middle" /> | Less tested, and uses lighter memory settings. Worth closing other apps first, especially for Ocarina. |
| **AYN&nbsp;Thor&nbsp;Base** (8&nbsp;GB) | <img src="assets/status-experimental.svg" alt="Experimental" align="middle" /> | 8 GB is pretty tight, so the bigger games can run out of memory. |
| **Other Snapdragon 8 Gen 2** | <img src="assets/status-untested.svg" alt="Not tested" align="middle" /> | Same GPU, just haven't had one to try. Reports would definitely help. |
| **Snapdragon 8 Elite** | <img src="assets/status-issue.svg" alt="Known issue" align="middle" /> | Hit or miss for now. Ocarina has been closing after a few minutes on the Odin 3, but someone got 38 minutes out of it on a tablet with the same chip, using the Turnip v27.0.0-R4-patched driver. It's worth trying if yours keeps closing, and I'd like to hear how it goes. The Galaxy S25 can still show a black screen after picking a save, more in [#9](https://github.com/AlpineBuilds/alpine-releases/issues/9). |
| **Retroid&nbsp;Pocket&nbsp;5** (Snapdragon&nbsp;865) | <img src="assets/status-looking.svg" alt="Looking into it" align="middle" /> | Runs pretty slow for now, around 11 fps in Ocarina, and the game stopped after about a minute. |
| **Retroid&nbsp;Pocket&nbsp;Duo** (Adreno&nbsp;722) | <img src="assets/status-looking.svg" alt="Looking into it" align="middle" /> | Ocarina starts, but it's very slow and stopped within the first minute. |

The Thor comes first since that's what I have, but the plan is for Alpine to run well on more Android devices over time. If yours isn't working yet, sending a report from the app is the best way to help with that.

The included GPU driver is only for Adreno, so phones with a different GPU aren't supported.

---

## The second screen

<img src="assets/companions.png" alt="Three companion screens: a mission map, a checklist and a journal" width="100%" />

<br />

The Thor has two screens, so the bottom one should actually be useful. Every game on the list has its own companion, and depending on the game that's a live map, a radar, a checklist or race info. Ocarina also lets you pick how much it gives away, so a first playthrough won't get spoiled.

Alpine also comes with its own GPU driver (Turnip, built for the Thor's Adreno 740), and each game starts on settings that are already worked out, so there isn't much to mess with. Updates are done in the app and go right over the old build, so saves stay where they are.

---

## Getting started

1. Grab the newest APK from [Releases](https://github.com/AlpineBuilds/alpine-releases/releases) and install it.
2. Add your game. It has to be your own dump, since Alpine doesn't come with any games, keys or firmware.
3. Tap **Prepare** and leave it on the charger. It's only once per game, unless a release says otherwise.
4. Play. New areas can stutter the first time while the shaders get built, so the second run is the one to judge.

> [!CAUTION]
> **Don't uninstall Alpine to update it, that deletes your saves.** New builds install right over the old one. If Android won't allow it, open an issue with the message it gives you.

<details>
<summary><strong>Bringing your saves over</strong></summary>

<br />

On the game's page, go to **Saves › Import save** and pick a `.zip` or a save folder. It backs up what's already there first, and **Saves › Restore saves** brings that back if something goes wrong.

</details>

<details>
<summary><strong>If it's running slow</strong></summary>

<br />

Close other apps before playing, since memory is generally what the bigger games run out of. Leave **RAM saver** on in the game's settings too. If it's still slow, try a lower resolution or a faster preset.

</details>

---

## Something not working?

The easiest way is right in the app. Go to **Help › Report a problem**, or use the same button on a game's page, pick what went wrong and tap **Send**. The log goes along with it, and that's usually enough to figure out what happened. When a game closes on its own, the app offers to send one right away.

Reports are private, and names, emails and network addresses are taken out before anything leaves your device. Leave a GitHub or Discord name if you'd like an answer. You also get a number back, so if there's more to say, [open an issue](https://github.com/AlpineBuilds/alpine-releases/issues/new?template=bug.yml) and mention it there.

If something only looks off for a second, open the in-game menu and tap **Mark this moment** first. That makes it a lot easier to find in the log.

<details>
<summary><strong>Can't send it from the app?</strong></summary>

<br />

Open an issue and attach the log yourself. It's the newest file in this folder:

`Android/data/dev.nxnative.android.thormesh/files/logs/`

If the game closed without any message, start it one more time and send that log instead, since it shows how the last run ended.

</details>

Right now most of the work is going into Splatoon Raiders, the short freezes and slower spots in Ocarina, and memory use on the 8 GB and 12 GB Thor.

---

## About

Alpine is unofficial and has nothing to do with the companies that own these games. It doesn't include any console software, keys or firmware, and it's only meant for files dumped from hardware you own.

It's free software under the [GPL, version 3 or later](https://github.com/AlpineBuilds/alpine-releases/blob/main/LICENSE). The full source for each build is on its release as `Alpine-<version>-source`. The "Source code" links that GitHub adds are only this page.

A lot of this is built on other people's work, and they're listed in [CREDITS.md](https://github.com/AlpineBuilds/alpine-releases/blob/main/CREDITS.md). When sharing Alpine, please link to this page instead of passing the APK around so everyone gets the newest build.

<div align="center">
<br />

Alpine is free and it's staying that way. There's a [Ko-fi](https://ko-fi.com/alpineonandroid) if you'd like to support it. It doesn't unlock anything, it just helps me keep working on it.

</div>
