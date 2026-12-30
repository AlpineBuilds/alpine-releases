<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/map/header-small-dark.svg" />
  <source media="(max-width: 600px)" srcset="assets/map/header-small-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/header-dark.svg" />
  <img src="assets/map/header-light.svg" alt="Alpine: your own games, running natively on Android" width="100%" />
</picture>
</p>

<p>
<a href="https://github.com/AlpineBuilds/alpine-releases/releases"><img src="assets/map/sign-download.svg" alt="Download" height="42" /></a>
<a href="#getting-started"><img src="assets/map/sign-start.svg" alt="Getting started" height="42" /></a>
<a href="#something-not-working"><img src="assets/map/sign-report.svg" alt="Report a problem" height="42" /></a>
<a href="https://ko-fi.com/alpineonandroid"><img src="assets/map/sign-kofi.svg" alt="Ko-fi" height="42" /></a>
</p>

Alpine runs games dumped from your own console natively on Android. It's built and tuned around the AYN Thor.

<p>
<a href="https://github.com/AlpineBuilds/alpine-releases/blob/main/COMPATIBILITY.md">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/map/climb-small-dark.svg" />
  <source media="(max-width: 600px)" srcset="assets/map/climb-small-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/climb-dark.svg" />
  <img src="assets/map/climb-light.svg" alt="How each game runs, best first: Pokémon Pokopia 60 fps, Fire Emblem: Fortune’s Weave 30 fps, Star Fox 55 to 60 fps, Yoshi and the Mysterious Book 30 to 60 fps, Splatoon Raiders 35 to 60 fps, Orbitals 20 to 30 fps, Donkey Kong Bananza 30 to 58 fps, Zelda: Ocarina of Time 25 to 50 fps, Mario Kart World 35 to 46 fps, ELDEN RING 30 to 42 fps" width="100%" />
</picture>
</a>
</p>

A lot of the recent work went into speed, and it shows the most in Ocarina, Splatoon Raiders and Yoshi. The numbers are from my own Thor Max, along with some longer Ocarina sessions people have sent in from theirs. That's all without frame generation.

There's more on each game in [COMPATIBILITY.md](https://github.com/AlpineBuilds/alpine-releases/blob/main/COMPATIBILITY.md), like what's still off and which build it was tested on. If you've tried a game that isn't here, [send a quick report](https://github.com/AlpineBuilds/alpine-releases/issues/new?template=compatibility.yml).

<details>
<summary>The same thing as a table</summary>

<br />

| Game | Status | Speed on the Thor | Played |
| :--- | :--- | :--- | :--- |
| **Pokémon Pokopia** | Great | 58 to 60 fps at 1080p | First areas |
| **Fire Emblem: Fortune's Weave** | Great | 30 fps, the game's own speed, or 35 to 55 with the cap set to 60 | Early chapters |
| **Star Fox** | Great | 60 fps in most missions, 47 to 56 in the busiest ones, lower in cutscenes | Full game |
| **Yoshi and the Mysterious Book** | Good | 60 fps in the first areas, 30 to 55 on the chapter pages | First chapter |
| **Splatoon Raiders** | Good | 48 to 60 fps in raids, 35 to 45 in the biggest scenes | First few raids |
| **Orbitals** | Good | 26 to 30 fps, closer to 20 in the first settlement | Opening through leaving the settlement |
| **Donkey Kong Bananza** | Good | 45 to 58 fps, 30 to 40 when a lot is going on | Several layers |
| **Zelda: Ocarina of Time** | Good | 30 to 50 fps in most places, closer to 25 in the busiest spots | 100% |
| **Mario Kart World** | Good | 35 to 46 fps in races | Races and free roam |
| **ELDEN RING Tarnished Edition** | Good | 32 to 42 fps in most places, closer to 30 in the heaviest views | Limgrave |

Great is at or close to full speed, Good runs well but has some slower spots, and Playable is more around 20 fps.

</details>

## Devices

Alpine is built and tested on the Thor, but reports have come in from quite a few other devices now, so this is a better idea of where it stands.

| Device | How it's going | What's been seen so far |
| :--- | :--- | :--- |
| **AYN Thor Max**, 16 GB | Main device | Gets the most attention, and it's where most of the speeds above come from |
| **AYN Thor Pro**, 12 GB | Works well | Ocarina around 36 to 42 fps in sessions of up to 30 minutes. Worth closing other apps first |
| **AYN Thor Base**, 8 GB | Works, tight on memory | Ocarina around 35 to 45 fps in the better runs, but the bigger games can slow down or run out of memory |
| **Other Snapdragon 8 Gen 2** | Works | Same GPU as the Thor. Pokopia around 55 fps and Ocarina mostly 30 to 40 on the Retroid Pocket 6. The Odin 2, Odin 2 Portal and Xiaomi Pad 6S Pro run too |
| **Snapdragon 8 Gen 3** | Runs, but slower | Ocarina around 28 fps and Mario Kart World around 20, both in longer sessions |
| **Snapdragon 8 Elite** | Hit or miss | Can be really fast, but it depends on the driver. More below |
| **Retroid Pocket 5** | Looking into it | Around 29 fps in Mario Kart World and 11 in Ocarina, and both stopped within a couple of minutes |
| **Retroid Pocket Duo** | Looking into it | Ocarina starts, but it's very slow and stops within the first minute |

On the Snapdragon 8 Elite, the driver that comes with Alpine isn't the one to use yet. The Odin 3 held 60 fps in Mario Kart World for almost 10 minutes with Turnip v27.0.0-R4-patched, so that's the one I'd try first. Ocarina gets around 45 to 60 fps on the Odin 3 and about 40 on the Galaxy S25 Ultra, but it can still stop after a few minutes. The longest run so far was 38 minutes, on a tablet with the same chip.

The Thor comes first since that's what I have, but the plan is for Alpine to run well on more Android devices over time. If yours isn't working yet, sending a report from the app is the best way to help with that.

The included GPU driver is made for Adreno. Phones with a different GPU can start some games, but they're too slow to play for now.

## The second screen

<p><img src="assets/map/companions.png" alt="Three companion screens: a mission map, a checklist and a journal" width="100%" /></p>

The Thor has two screens, so the bottom one should actually be useful. Every game on the list has its own companion, and depending on the game that's a live map, a radar, a checklist or race info. Ocarina also lets you pick how much it gives away, so a first playthrough won't get spoiled.

Alpine also comes with its own GPU driver (Turnip, built for the Thor's Adreno 740), and each game starts on settings that are already worked out, so there isn't much to mess with. Updates are done in the app and go right over the old build, so saves stay where they are.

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

Right now most of the work is going into the slower spots in Ocarina, ELDEN RING and Mario Kart World, the short freezes in Ocarina, and memory use on the 8 GB and 12 GB Thor.

## About

Alpine is unofficial and has nothing to do with the companies that own these games. It doesn't include any console software, keys or firmware, and it's only meant for files dumped from hardware you own.

It's free software under the [GPL, version 3 or later](https://github.com/AlpineBuilds/alpine-releases/blob/main/LICENSE). The full source for each build is on its release as `Alpine-<version>-source`. The "Source code" links that GitHub adds are only this page.

A lot of this is built on other people's work, and they're listed in [CREDITS.md](https://github.com/AlpineBuilds/alpine-releases/blob/main/CREDITS.md). When sharing Alpine, please link to this page instead of passing the APK around so everyone gets the newest build.

Alpine is free and it's staying that way. There's a [Ko-fi](https://ko-fi.com/alpineonandroid) if you'd like to support it. It doesn't unlock anything, it just helps me keep working on it.
