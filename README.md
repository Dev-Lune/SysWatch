<p align="center">
  <img src="./images/readme-hero-c2.png" alt="SysWatch: your PC, live on your phone. The Windows app and the Crafted Overview on a phone, in front of a wall of standby faces" width="880">
</p>

<h1 align="center">SysWatch</h1>

<p align="center">
  <b>Your PC, live on your phone.</b> &nbsp;·&nbsp; <a href="https://syswatch.devlune.in"><b>syswatch.devlune.in</b></a><br>
  A small Windows app reads your CPU, GPU, temperatures, memory, network, storage and battery.<br>
  A native Android app shows them live, stands on your desk as a second screen and tells you when something runs hot.<br>
  One scan of a QR code to pair. Free, no ads, no account.
</p>

<p align="center">
  <a href="https://syswatch.devlune.in"><img src="https://img.shields.io/badge/Download_for_Windows-E0A458?style=for-the-badge&logo=windows11&logoColor=111111" alt="Download for Windows"></a>
  <a href="https://play.google.com/store/apps/details?id=in.devlune.syswatch"><img src="https://img.shields.io/badge/Get_it_on_Google_Play-16181B?style=for-the-badge&logo=googleplay&logoColor=E0A458" alt="Get it on Google Play"></a>
</p>

<p align="center">
  <a href="https://github.com/Dev-Lune/SysWatch/releases/latest"><img src="https://img.shields.io/github/v/release/Dev-Lune/SysWatch?label=desktop&color=E0A458&labelColor=16181B" alt="Latest desktop release"></a>
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-E0A458?labelColor=16181B" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/Android-7.0%2B-E0A458?labelColor=16181B" alt="Android 7.0 and newer">
  <img src="https://img.shields.io/badge/price-free%2C%20no%20ads-E0A458?labelColor=16181B" alt="Free, no ads">
  <a href="https://github.com/sponsors/Dev-Lune"><img src="https://img.shields.io/badge/Sponsor-16181B?logo=githubsponsors&logoColor=EE8FA8" alt="Sponsor"></a>
</p>

<br>

<table>
  <tr>
    <td align="center" width="25%"><img src="./images/r153-01-overview.png" alt="Overview with live CPU, GPU, memory and network readings" width="210"><br><sub><b>Live readings</b></sub></td>
    <td align="center" width="25%"><img src="./images/r153-02-art.png" alt="Orbit Arc, Space and Neon Ring art faces" width="210"><br><sub><b>24 new art faces</b></sub></td>
    <td align="center" width="25%"><img src="./images/r153-03-agents.png" alt="Agents tab with Claude Code, Codex and OpenCode sessions and a conversation" width="210"><br><sub><b>Your coding agents</b></sub></td>
    <td align="center" width="25%"><img src="./images/r153-04-crafted.png" alt="Overview and Tools in the Crafted look" width="210"><br><sub><b>Crafted look</b></sub></td>
  </tr>
  <tr>
    <td align="center" width="25%"><img src="./images/r153-05-faces.png" alt="Retro Flip, the faces picker and Circuit" width="210"><br><sub><b>63 standby faces</b></sub></td>
    <td align="center" width="25%"><img src="./images/r153-06-weather.png" alt="Weather sheet over Overview and the Weather Mix face" width="210"><br><sub><b>Weather</b></sub></td>
    <td align="center" width="25%"><img src="./images/r153-07-pcs.png" alt="Your PCs: a laptop and a desktop paired to one phone" width="210"><br><sub><b>Several PCs</b></sub></td>
    <td align="center" width="25%"><img src="./images/r153-08-connect.png" alt="The Windows app and the phone, set up in three steps" width="210"><br><sub><b>One scan</b></sub></td>
  </tr>
</table>

---

## Get started in three steps

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>1 &nbsp; Install on your PC</h3>
      Open <a href="https://syswatch.devlune.in">syswatch.devlune.in</a>, get the Windows installer and run it. SysWatch sits in the system tray.
    </td>
    <td width="33%" valign="top">
      <h3>2 &nbsp; Install on your phone</h3>
      Get <a href="https://play.google.com/store/apps/details?id=in.devlune.syswatch">SysWatch on Google Play</a> and open it.
    </td>
    <td width="33%" valign="top">
      <h3>3 &nbsp; Scan the code</h3>
      Open <b>Pairing</b> on the PC and scan the QR code with the phone. No account, nothing to type.
    </td>
  </tr>
</table>

> [!TIP]
> Never installed software from outside a store before? The **[download and setup guide](https://devlune.in/download/syswatch)** walks through every screen, including the Windows warning you will see and what to click.

## Download

| Your PC | Status | Where |
|---|---|---|
| **Windows 10 / 11** (64-bit) | Available | [syswatch.devlune.in](https://syswatch.devlune.in) · [GitHub release](https://github.com/Dev-Lune/SysWatch/releases/latest) |
| **Linux** | Not available yet | Planned. No Linux build has been made or tested. |
| **macOS** | Not available yet | Planned, same as Linux. |
| **Android phone** | Available | [Google Play](https://play.google.com/store/apps/details?id=in.devlune.syswatch) |

> [!NOTE]
> The Windows installer is not code signed yet, so Windows SmartScreen shows "Windows protected your PC". Choose **More info**, then **Run anyway**.

## Three ways to connect

Both apps ask the same question the first time they open. Pick the same answer on each; the QR code on the PC carries it anyway. You can change it later in Settings.

| | Local | Cloud by DevLune | Tailscale |
|---|---|---|---|
| **Works from** | The same Wi-Fi | Anywhere with internet | Anywhere |
| **Set up** | Nothing | Nothing | About five minutes, once |
| **Speed** | Instant, straight from the PC | About 2 seconds per update | Instant, straight from the PC |
| **Where the readings go** | Never leave your network | Through DevLune's relay | Through your own private Tailscale link |

Not sure? Pick **Local** if the phone usually sits near the PC.

```mermaid
flowchart LR
  PC["Your PC<br>SysWatch desktop"]
  Phone["Your phone<br>SysWatch app"]
  Relay(["DevLune relay"])
  PC -- "Cloud by DevLune" --> Relay --> Phone
  PC == "Local mode: Wi-Fi or Tailscale, port 47800" ==> Phone
```

<details>
<summary><b>Setting up Tailscale</b></summary>

<br>

Tailscale gives your PC and phone a private, encrypted link that works from anywhere, as if they shared one Wi-Fi. It is a separate product with a free personal plan.

1. Install Tailscale on your PC from [tailscale.com/download](https://tailscale.com/download) and sign in.
2. Install Tailscale on your phone and sign in with the **same account**.
3. In SysWatch on the PC, set the connection to **Local** and open **Pairing**. An address labelled **Tailscale** appears.
4. Scan the QR code with the phone.

At home the phone uses your Wi-Fi address. Away from home, with Tailscale on, it switches by itself.

</details>

## What it does

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>See everything at a glance</h3>
      <ul>
        <li>CPU, GPU, memory, network, storage, battery and uptime</li>
        <li>History graph on every reading</li>
        <li>Five Overview layouts, phone and tablet</li>
        <li>Only real readings: nothing is shown that your PC does not report</li>
        <li>No PC nearby? Try without a PC looks around with a sample PC</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Alerts that come to you</h3>
      <ul>
        <li>"CPU load above 90%", "Battery level below 20%"</li>
        <li>Each limit is drawn as a red line on its gauge</li>
        <li>Quiet period per alert, so one spike is one notification</li>
        <li>Export and import your rules</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Make it yours</h3>
      <ul>
        <li>Crafted or Classic: Crafted gives each reading its own colours and a drawing of its hardware</li>
        <li>Six styles, in light, dark or true black</li>
        <li>Pick your accent colour</li>
        <li>Glass throughout, with a Motion setting: Full, Reduced or Off</li>
        <li>Choose which cards show and in what order</li>
        <li>Roomy or compact layout</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>A second screen on your desk</h3>
      <ul>
        <li>63 standby faces, portrait and landscape: clocks, gauges, graphs, music, weather, agents and 24 art faces, and one you build yourself</li>
        <li>Space draws the Earth from NASA's own pictures</li>
        <li>Now playing: what your PC plays, with its cover, and play, pause and skip from the phone (Local and Tailscale)</li>
        <li>Burn-in protection and auto dim</li>
        <li>Four home screen widgets: Rings, Bars, Numbers and Trace</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Your coding agents on your phone</h3>
      <ul>
        <li>Claude Code, Codex and OpenCode: every session as a card, the conversation in the console's own colours</li>
        <li>Allow or Deny a permission prompt, also from the lock screen</li>
        <li>Type the next prompt; 5-hour and weekly limits for Claude Code and Codex, tokens and cost for OpenCode</li>
        <li>Wi-Fi and Tailscale only, never through the cloud, and off until you set it up in Settings, Agents</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Weather and your PC at a glance</h3>
      <ul>
        <li>Weather for your town, with its photo, on Overview and as standby faces</li>
        <li>Several PCs on one phone: tap to switch</li>
        <li>The Your PC card: its name, Windows version and specs</li>
        <li>Pin your most used tools to the top of Overview</li>
        <li>Live updates in the status bar on Android 16</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Light on your PC</h3>
      <ul>
        <li>Lives in the tray, starts with Windows if you want</li>
        <li>Pause and resume from the tray</li>
        <li>Timers shared with the phone, in a small window that stays on top</li>
        <li>Jobs and shortcuts: what you save on the PC, started from the phone</li>
        <li>Volume, a mixer for each app, the microphone, lock, sleep, display, restart, shut down, the clipboard and ending a process tree from the phone, only if you switch them on</li>
        <li>Seven looks: glass, Bold light, Bold dark, Fluent, Bench, Paper and Mono</li>
        <li>NVIDIA GPUs read through NVML; other GPUs show what the system exposes</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Stays up to date</h3>
      <ul>
        <li>The phone app updates through Google Play and tells you what changed</li>
        <li>Five languages built in; new ones arrive without an app update</li>
        <li>The desktop app tells you when a new version is out, and lists what each version changed</li>
      </ul>
    </td>
  </tr>
</table>

## Privacy, plainly

- **No account.** A 6-character pairing code is the only thing linking phone and PC.
- **Read only, unless you allow more.** The phone can see readings. In Local and Tailscale mode it can also play, pause and skip media and share timers (both on by default), and, only if you switch them on in Settings on the PC, change the volume, end a process, start a job or shortcut you saved, share the clipboard, and watch and answer Claude Code, Codex and OpenCode. It cannot run anything you did not save on the PC yourself, and Windows' own processes are hidden from it.
- **Agent** conversations (Claude Code, Codex, OpenCode) can hold code and secrets. They reach the phone only in Local and Tailscale mode, never through the cloud; on Wi-Fi use a network you trust.
- **Local mode** keeps readings on your own network. It is not encrypted there, so use it on networks you trust, or over Tailscale, which encrypts everything.
- **Cloud by DevLune** relays readings through DevLune's relay so the phone can reach the PC from anywhere. You never enter any server details.
- Running program names are not sent unless you switch that on.
- **Weather** is fetched by the phone and by the PC from Open-Meteo, which sees the town's coordinates and your IP address; the town's photo comes from Wikipedia. Nothing is fetched until you pick a town. Use my location reads an approximate location once, only when you tap it.
- The camera is used only to scan the pairing QR code.

Full policy: [devlune.in/privacy](https://devlune.in/privacy) · [Terms](https://devlune.in/terms)

## If it does not connect

| What you see | What to check |
|---|---|
| "PC not reachable" in local mode | Phone and PC on the same Wi-Fi (guest Wi-Fi isolates devices). Windows Firewall allowed SysWatch. Desktop app running. |
| Connects at home, not outside | Local mode needs Tailscale away from home. |
| "Code not found" | The PC made a new code. Open Pairing on the PC and scan again. |
| Stuck on "Paused" | The desktop app is paused. Open it and press Resume. |

Still stuck? [Open an issue](https://github.com/Dev-Lune/SysWatch/issues) or ask on [Discord](https://discord.gg/BXu9qxgaE8).

## Languages

SysWatch for Android speaks **English, Deutsch, Français, Español and Русский**. You pick the language on the first screen, and can change it any time in Settings.

**Add your language, or fix a wording.** Each language is one text file in the [`translations`](./translations) folder. No programming needed:

1. Fork this repository.
2. Copy `translations/en.xml` to a file named after your language code, for example `hi.xml`.
3. Translate the text between the tags.
4. Open a pull request. A check runs by itself and tells you in plain words if anything needs fixing.

When a translation is merged, **every SysWatch app picks it up by itself**, usually within a day. No app update is needed: the app downloads the new text, checks it on the phone, and saves it. A language that is not built in yet simply appears in the app's language list.

The full guide, with the five rules that matter, is in [`translations/README.md`](./translations/README.md).

| Language | File | Status |
|---|---|---|
| English | [`en.xml`](./translations/en.xml) | Source |
| Deutsch | [`de.xml`](./translations/de.xml) | Complete |
| Français | [`fr.xml`](./translations/fr.xml) | Complete |
| Español | [`es.xml`](./translations/es.xml) | Complete |
| Русский | [`ru.xml`](./translations/ru.xml) | Complete |

These four were translated by us and have not yet been reviewed by native speakers. If something reads wrong in your language, a correction is very welcome.

## About this repository

This repository is SysWatch's public home: releases, the changelog and these docs. Installers are attached to each [release](https://github.com/Dev-Lune/SysWatch/releases).

- [Changelog](./CHANGELOG.md)
- [Release notes](./RELEASE_NOTES.md)
- [Feature list](./FEATURES.md)
- [Install guide](https://syswatch.devlune.in/install) · [Tailscale guide](https://syswatch.devlune.in/tailscale)
- [Translate SysWatch](https://syswatch.devlune.in/translate)
- [Licence](./LICENSE): the SysWatch Freeware Licence. Free to use and to share unmodified.

## Support SysWatch

SysWatch is free and has no ads. If it earns a place on your desk:

<p>
  <a href="https://github.com/sponsors/Dev-Lune"><img src="https://img.shields.io/badge/Sponsor_on_GitHub-16181B?style=for-the-badge&logo=githubsponsors&logoColor=EE8FA8" alt="Sponsor on GitHub"></a>
  <a href="https://github.com/Dev-Lune/SysWatch"><img src="https://img.shields.io/badge/Star_this_repo-16181B?style=for-the-badge&logo=github&logoColor=ECEDEF" alt="Star this repo"></a>
</p>

<p align="center">
  <sub>Made by <a href="https://devlune.in">DevLune</a>, Hyderabad. Crafted in the dark. Shipped to the world.</sub><br>
  <sub>Claude and Claude Code are trademarks of Anthropic, and Codex is a trademark of OpenAI; SysWatch is not affiliated with Anthropic, OpenAI or OpenCode.</sub>
</p>
