<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/map/header-small-dark.svg" />
  <source media="(max-width: 600px)" srcset="assets/map/header-small-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/header-dark.svg" />
  <img src="assets/map/header-light.svg" alt="Alpine: your own games, running natively on Android" width="100%" />
</picture>
</p>

<p>
<a href="https://github.com/AlpineBuilds/alpine-releases/releases"><picture><source media="(max-width: 600px)" srcset="assets/map/sign-download-small.svg" /><img src="assets/map/sign-download.svg" alt="Download" /></picture></a>
<a href="#getting-started"><picture><source media="(max-width: 600px)" srcset="assets/map/sign-start-small.svg" /><img src="assets/map/sign-start.svg" alt="Getting started" /></picture></a>
<a href="#something-not-working"><picture><source media="(max-width: 600px)" srcset="assets/map/sign-report-small.svg" /><img src="assets/map/sign-report.svg" alt="Report a problem" /></picture></a>
<a href="#support-development"><picture><source media="(max-width: 600px)" srcset="assets/map/sign-support-small.svg" /><img src="assets/map/sign-support.svg" alt="Support development" /></picture></a>
</p>

Alpine runs games dumped from your own console natively on Android. It's built and tuned around the AYN Thor, and it runs on quite a few other Snapdragon devices too.

## Getting started

1. **Download** the newest APK from [Releases](https://github.com/AlpineBuilds/alpine-releases/releases) and install it.
2. **Add your game.** It has to be your own dump, since Alpine doesn't come with any games, keys or firmware.
3. **Tap Prepare** and leave it on the charger. It's only once per game, unless a release says otherwise.
4. **Play.** New areas can stutter the first time, so the second run is the one to judge.

> [!CAUTION]
> **Don't uninstall Alpine to update it, that deletes your saves.** New builds install right over the old one.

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

## Games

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

That's on a Thor Max, without frame generation. [What's still off in each game](https://github.com/AlpineBuilds/alpine-releases/blob/main/COMPATIBILITY.md) has the rest, like how far it's been played and what the second screen does.

## Devices

**Runs well**

- **AYN Thor Max (16 GB)** is the one I have, so it gets the most attention.
- **AYN Thor Pro (12 GB)** gets around 36 to 42 fps in Ocarina. Close other apps first.
- **Odin 2, Retroid Pocket 6 and others with a Snapdragon 8 Gen 2** have the same GPU as the Thor. Pokopia is around 55 fps on the Retroid Pocket 6.

**Runs, with some limits**

- **AYN Thor Base (8 GB)** gets around 35 to 45 fps in Ocarina, but the bigger games can run out of memory.
- **Snapdragon 8 Gen 3** is a bit slower, around 28 fps in Ocarina and 20 in Mario Kart World.
- **Snapdragon 8 Elite (Odin 3, Galaxy S25, RedMagic 10)** can be really fast, but games can still stop on their own. Use the driver that comes with Alpine, since it got a few fixes for these. [Let me know how it goes](https://github.com/AlpineBuilds/alpine-releases/issues/19), I don't have one to test on.

**Still being worked on**

- **Retroid Pocket Duo** gets around 27 fps in Mario Kart World. Ocarina is still very slow.
- **Retroid Pocket 5** starts games, but they stop after a couple of minutes.
- **Phones without an Adreno GPU** can start some games, but they're too slow to play for now.

The plan is for Alpine to run well on more devices over time. If yours isn't there yet, sending a report from the app is the best way to help.

## The second screen

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/map/companion-small.png" />
  <img src="assets/map/companions.png" alt="Companion screens: a mission map, a checklist and a journal" width="100%" />
</picture>
</p>

Every game has its own companion for the Thor's bottom screen, like a live map, a radar, a checklist or race info. You can turn down how much it gives away, so a first playthrough won't get spoiled.

## Something not working?

1. In the app, go to **Help › Report a problem**.
2. Pick what went wrong and tap **Send**. The log goes along with it.
3. You get a number back. If there's more to say, [open an issue](https://github.com/AlpineBuilds/alpine-releases/issues/new?template=bug.yml) and mention it.

Reports are private, and names, emails and network addresses are taken out before anything leaves your device. Leave a GitHub or Discord name if you'd like an answer.

<details>
<summary><strong>Something that only looks off for a second</strong></summary>

<br />

Open the in-game menu and tap **Mark this moment**, then send the report. That makes it a lot easier to find in the log.

</details>

<details>
<summary><strong>Can't send it from the app?</strong></summary>

<br />

Open an issue and attach the log yourself. It's the newest file in this folder:

`Android/data/dev.nxnative.android.thormesh/files/logs/`

If the game closed without any message, start it one more time and send that log instead, since it shows how the last run ended.

</details>

## Support development

Alpine is free and it's staying that way. If you'd like to help with it, you can [leave a tip](https://ko-fi.com/alpineonandroid). The link opens Ko-fi, which is a tip page for people who make things.

It doesn't unlock anything, it just helps me keep working on it. Sending a report or telling someone about Alpine helps too.

## About

Alpine is unofficial and has nothing to do with the companies that own these games. It doesn't include any console software, keys or firmware, and it's only meant for files dumped from hardware you own.

It's free software under the [GPL, version 3 or later](https://github.com/AlpineBuilds/alpine-releases/blob/main/LICENSE). The full source for each build is on its release as `Alpine-<version>-source`. The "Source code" links that GitHub adds are only this page.

A lot of this is built on other people's work, and they're all in the [credits](https://github.com/AlpineBuilds/alpine-releases/blob/main/CREDITS.md). When sharing Alpine, please link to this page instead of passing the APK around so everyone gets the newest build.
