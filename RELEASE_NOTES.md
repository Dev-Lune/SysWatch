# SysWatch 0.6.1 release notes

**Released:** 8 Dec 2026 · **Desktop:** Windows 10 / 11, 64-bit · **Android app:** 1.5.0 · **Website:** [syswatch.devlune.in](https://syswatch.devlune.in)

## Download

| File | For |
|---|---|
| `SysWatch_0.6.1_x64-setup.exe` | Most people. Run it and follow the installer. |
| `SysWatch_0.6.1_x64_en-US.msi` | IT-managed PCs that need an MSI. |

Windows SmartScreen will warn that the installer is unrecognised, because it is not code signed yet. Choose **More info**, then **Run anyway**.

## What is new since 0.6.0

A fix for the mixer on the phone.

- **The PC's own volume is named.** It sits at the top under the name of the device it plays on, such as Speakers or Headphones, and moves all sound. The apps follow under their own heading.
- **Windows' own sounds have their own row.** Alerts, notifications and clicks sit at the end of the mixer with a bell, so the row no longer reads as a second volume. It only changes those sounds, so you hear the difference at the next alert, not in the music.
- An app that stopped playing while you moved its slider now says so, instead of asking for a newer SysWatch, and a slider stays where you let go of it while the PC catches up.

The new mixer layout shows with Android app 1.5.0.

## Updating

Install 0.6.1 over 0.6.0. Your settings and your pairing are kept. Coming from 0.5.0 or older, read the 0.6.0 notes below first.

---

# SysWatch 0.6.0 release notes

**Released:** 7 Dec 2026 · **Desktop:** Windows 10 / 11, 64-bit · **Android app:** 1.5.0 · **Website:** [syswatch.devlune.in](https://syswatch.devlune.in)

## Download

| File | For |
|---|---|
| `SysWatch_0.6.0_x64-setup.exe` | Most people. Run it and follow the installer. |
| `SysWatch_0.6.0_x64_en-US.msi` | IT-managed PCs that need an MSI. |

Windows SmartScreen will warn that the installer is unrecognised, because it is not code signed yet. Choose **More info**, then **Run anyway**.

## What is new since 0.5.0

- **Your coding agents on your phone.** Claude Code, OpenAI's Codex CLI and OpenCode. See every session on the PC as a card, read the conversation in the console's own colours, follow subagents and background tasks, and answer a permission prompt with Allow or Deny, also from the lock screen. Type the next prompt from the phone if you switch that on. The 5-hour and weekly limits for Claude Code and Codex, tokens and cost for OpenCode; no tokens are spent reading them. SysWatch is not affiliated with Anthropic, OpenAI or OpenCode's authors.
- **Clipboard both ways.** Off, a button, or sync, each way on its own.
- **Shortcuts.** Make them on the PC (apps from the Start menu, links, files, folders, programs, seven kinds in all) and start them from the phone.
- **Process tree.** See what a program started and end the whole tree. Windows' own processes are hidden and never ended.
- **Mixer and microphone.** Volume for each app playing sound, the microphone's mute, display on, and pomodoro on the timers.
- **Weather.** Type a town in Settings: one line on the PC's Overview, a sheet and three standby faces on the phone. Off until you pick one.
- **Seven looks** on the PC: glass, Bold light, Bold dark, Fluent, Bench, Paper and Mono. The window has its own title bar.
- **On the phone:** 63 standby faces with 24 new art faces (Space draws the Earth from NASA's own pictures) and one you build yourself; the Crafted look, each reading in its own colours with its hardware drawn; several PCs on one phone; a sample PC to look around first; glass everywhere with a Motion setting, the Your PC card, quick tools on Overview, four home screen widgets, and live updates in the status bar on Android 16.
- **Settings look after themselves.** The last 3 good copies plus a mirror are kept, and a broken file is restored at start. The pairing now survives restarts, updates and reinstalls.
- **Security.** Reviews of the PC app with their findings fixed: wrong pairing codes are limited per address, and ending a process checks that it is still the same process. Cloud pairing now goes through server functions.

The agents, the clipboard, shortcuts, the mixer and the process tree work in Local and Tailscale mode only. Nothing about them goes through the cloud.

The full list is in the [changelog](./CHANGELOG.md).

## Updating

Install 0.6.0 over the old version. Your settings are kept.

- **Pair once more in Local mode.** The pairing is now kept in Windows Credential Manager. The first start of 0.6.0 makes that entry, which in Local mode means a new pairing code once. Scan it with the phone; from then on pairing survives restarts, updates and reinstalls.
- **Claude Code.** Nothing changes until you turn it on. Showing sessions only reads files Claude Code already writes. Answering prompts (Settings, Phone access, Claude Code: **Install hooks**, or the switch **Answer Claude Code prompts**) adds SysWatch's hooks and a status line to Claude Code's settings file (`~/.claude/settings.json`); your other hooks are left alone and a backup is kept. The status line reads "SysWatch: 5h N%, week N%" at the bottom of every Claude Code window; that is how the limit figures reach SysWatch. If you already had a status line, SysWatch runs it and shows its output unchanged. **Remove** in the same place takes everything out again and puts your own status line back; so does uninstalling. The hooks affect every Claude Code session on the PC, so turn this on when no long Claude Code job is running. A session started before the hooks were added can only be watched.
- **Administrator rights** for ending protected tasks are offered only when SysWatch is installed for all users in Program Files. On an install for one user the switch says why it is not available.
- **Licence.** SysWatch for Windows is now under the [SysWatch Freeware Licence](./LICENSE): free to use and share unmodified, not to sell or modify.

**The agents, the clipboard, shortcuts, the mixer, the process tree and weather on the phone need Android app 1.5.0**, which reaches Google Play separately. Everything else works with the Android app you have.

---

# SysWatch 0.5.0 release notes

**Released:** 19 Nov 2026 · **Desktop:** Windows 10 / 11, 64-bit · **Android app:** 1.4.0 · **Website:** [syswatch.devlune.in](https://syswatch.devlune.in)

## Download

| File | For |
|---|---|
| `SysWatch_0.5.0_x64-setup.exe` | Most people. Run it and follow the installer. |
| `SysWatch_0.5.0_x64_en-US.msi` | IT-managed PCs that need an MSI. |

Windows SmartScreen will warn that the installer is unrecognised, because it is not code signed yet. Choose **More info**, then **Run anyway**.

## What is new since 0.4.0

- **Timers.** Start a timer on the PC or the phone and both show it. Presets of 1, 5, 10 and 25 minutes, a custom length and a stopwatch. On the PC a small window stays on top while a timer runs; click it for the full timer face.
- **Jobs.** Save a command on the PC under Tools and start it from the phone. The phone only sends the job's number, so it can never run anything you did not save yourself.
- **More controls from the phone**, if you switch them on: end a task, turn the display off, restart and shut down. Restart and shut down wait 15 seconds and can be cancelled from the phone. The switch is off by default.
- **A neutral dark background.** Graphite instead of navy, in every look.
- **Settings in seven pages** instead of one long list, and a setup step for what the phone may do.

Timers, jobs and controls work in Local and Tailscale mode only. Nothing about them goes through the cloud.

The full list is in the [changelog](./CHANGELOG.md).

## Updating

Install 0.5.0 over the old version. Your pairing code and settings are kept. Timers live in memory: quitting SysWatch ends them.

**Timers, jobs and the new controls need Android app 1.4.0**, which reaches Google Play separately. Everything else works with the Android app you have.

---

# SysWatch 0.4.0 release notes

**Released:** 18 Nov 2026 · **Desktop:** Windows 10 / 11, 64-bit · **Android app:** 1.3.0 · **Website:** [syswatch.devlune.in](https://syswatch.devlune.in)

## Download

| File | For |
|---|---|
| `SysWatch_0.4.0_x64-setup.exe` | Most people. Run it and follow the installer. |
| `SysWatch_0.4.0_x64_en-US.msi` | IT-managed PCs that need an MSI. |

Windows SmartScreen will warn that the installer is unrecognised, because it is not code signed yet. Choose **More info**, then **Run anyway**.

## What is new since 0.3.0

- **Controls from the phone.** Volume, mute, lock and sleep, in Local and Tailscale mode. Off until you switch it on in Settings on the PC. Protected by the pairing code and never sent through the cloud.
- **PC offline screen (Android).** When the PC stops answering, Overview says so, shows when it was last seen and what to check, and comes back by itself.
- **Processes card (Android).** The apps using the most CPU or memory, when "Share top processes" is on in the PC's Settings.
- **A much smaller window.** Down to 720 x 520. Tiles drop detail in steps and nothing overlaps.
- **Tray icon.** A double-click no longer opens the window and closes it again.
- **Starting up.** While it loads, the PC now answers "not ready" instead of "wrong code", so a phone never mistakes a slow start for a changed code.

The full list is in the [changelog](./CHANGELOG.md).

## Updating

Install 0.4.0 over the old version. Your pairing code and settings are kept.

**The controls and the new cards need Android app 1.3.0**, which reaches Google Play separately. Everything else works with the Android app you have.

---

# SysWatch 0.3.0 release notes

**Released:** 11 Nov 2026 · **Desktop:** Windows 10 / 11, 64-bit · **Android app:** 1.2.0 · **Website:** [syswatch.devlune.in](https://syswatch.devlune.in)

## Download

| File | For |
|---|---|
| `SysWatch_0.3.0_x64-setup.exe` | Most people. Run it and follow the installer. |
| `SysWatch_0.3.0_x64_en-US.msi` | IT-managed PCs that need an MSI. |

Windows SmartScreen will warn that the installer is unrecognised, because it is not code signed yet. Choose **More info**, then **Run anyway**.

## What is new since 0.2.1

- **Now playing.** The phone shows what your PC is playing, with its cover, on Overview and in five music standby faces. Local and Tailscale only: it never goes through the cloud.
- **Play, pause and skip from the phone**, in Local and Tailscale mode. On by default; switch it off in Settings on the PC.
- **Your language.** The Windows app is now in English, German, French, Spanish and Russian. It starts in your Windows language; change it in setup or Settings. New text arrives without an update.
- **Three looks.** Keep the original glass, or pick Bold light or Bold dark in setup or Settings. If you are updating, nothing changes until you choose.
- **Lightweight mode.** Hidden in the tray, SysWatch now uses about 55 to 73 MB instead of about 500 MB, and under half a percent of one CPU core.
- **Cloud sends at most every 2 seconds.**
- **The tray menu** follows your language, even when the window has never been opened.

The full list is in the [changelog](./CHANGELOG.md).

## Updating

Install 0.3.0 over the old version. Your pairing code and settings are kept.

**Now playing needs Android app 1.2.0**, which reaches Google Play separately. Everything else works with the Android app you have.

---

# SysWatch 0.2.1 release notes

**Released:** 11 Nov 2026 · **Desktop:** Windows 10 / 11, 64-bit · **Website:** [syswatch.devlune.in](https://syswatch.devlune.in)

## Download

| File | For |
|---|---|
| `SysWatch_0.2.1_x64-setup.exe` | Most people. Run it and follow the installer. |
| `SysWatch_0.2.1_x64_en-US.msi` | IT-managed PCs that need an MSI. |

Windows SmartScreen will warn that the installer is unrecognised, because it is not code signed yet. Choose **More info**, then **Run anyway**.

## What is new since 0.2.0

- **Guided first run.** Choose Local, Cloud by DevLune or Tailscale, follow the steps, scan the code.
- **More real readings.** Battery health, cycles, voltage and temperature; network ping, jitter and loss.
- **No more blanks.** A reading your PC cannot give is hidden, not shown as a dash.
- **A proper icon** on the taskbar and desktop.

The full list is in the [changelog](./CHANGELOG.md).

## Updating

Install 0.2.1 over the old version. Your pairing code and settings are kept.

**Local and Tailscale need the newest Android app** (1.1.0), which reaches Google Play separately. Until it does, Cloud by DevLune works with the Android app you already have.

---

# SysWatch 0.2.0 release notes

**Released:** 10 Nov 2026 · **Desktop:** Windows 10 / 11, 64-bit · **Android app:** 1.1.0, not on Google Play yet at the time of this release

## Download

| File | For |
|---|---|
| `SysWatch_0.2.0_x64-setup.exe` | Most people. Run it and follow the installer. |
| `SysWatch_0.2.0_x64_en-US.msi` | IT-managed PCs that need an MSI. |

Step by step guide: <https://devlune.in/download/syswatch>

Windows SmartScreen will warn that the installer is unrecognised, because it is not code signed yet. Choose **More info**, then **Run anyway**.

## What is new

- **Local mode.** Connect the phone straight to the PC over Wi-Fi. Instant, private, no internet needed.
- **Tailscale.** Use local mode from anywhere.
- **A redesigned Android app** with your own accent colour, themes, card order, standby faces and widget looks.
- **Thirteen desktop reliability fixes**, including a crash loop and a missing pairing code on fresh installs.
- **Update notices** in both apps.

The full list is in the [changelog](./CHANGELOG.md).

## Updating from 0.1.0

Install 0.2.0 over the old version. Your pairing code and settings are kept, and the app stays in Cloud mode, exactly as before. To try Local mode, open Settings, switch the connection to Local, and scan the new QR code with the phone.

**Local mode needs Android app 1.1.0 or newer.** Until that version reaches Google Play, stay on Cloud mode: the current Play version (1.0) does not understand local pairing codes.

## Known limits

- Windows only for now.
- Not code signed.
- Local mode is unencrypted on the local network.

---

# SysWatch v0.1.0 release notes

**Release Date:** 2026-05-12  
**Platform:** Windows x64  
**Installers:** MSI, NSIS (exe)

---

## Overview

SysWatch v0.1.0 is the first public release of the low-footprint desktop agent that samples hardware telemetry and streams it to a paired mobile client via Supabase Realtime.

Built on **Tauri v2 + Rust + React**, SysWatch runs silently in the system tray and broadcasts real-time metrics to the Android companion app over a secure, code-based pairing system: no accounts, no cloud auth.

---

## Downloads

| Installer | File |
|-----------|------|
| NSIS Setup | `SysWatch_0.1.0_x64-setup.exe` |
| MSI Package | `SysWatch_0.1.0_x64_en-US.msi` |

---

## What's New

This is the initial release. All features listed in `FEATURES.md` are shipping for the first time.

---

## System Requirements

- Windows 10 (1809+) or Windows 11
- x64 architecture
- ~50 MB disk space
- Internet connection (for Supabase streaming to mobile)
- WebView2 runtime (bundled with Windows 11; auto-installed on Windows 10)

---

## Known Limitations

- CPU temperature may show as unavailable on some systems where sysinfo cannot access WMI sensors without admin privileges.
- Fan speed requires hardware sensor support (common on laptops, less so on desktops without fan headers reporting to OS).
- GPU metrics require NVIDIA GPU with NVML driver; AMD/Intel GPUs fall back to sysinfo component sensors.

---

## Installation

1. Download the NSIS installer (`SysWatch_0.1.0_x64-setup.exe`) or MSI package.
2. Run the installer. No admin required for per-user install.
3. On first launch, enter your Supabase project URL and anon key in the onboarding screen.
4. A 6-character pairing code is generated and saved.
5. The tray icon appears and the main window hides.
6. Open the Android companion app and enter the pairing code to start streaming.

---

## Support

- ⭐ Star the repo → [github.com/Dev-Lune/SysWatch](https://github.com/Dev-Lune/SysWatch)
- 💬 Discord → [discord.gg/BXu9qxgaE8](https://discord.gg/BXu9qxgaE8)
- 🐛 Issues → [github.com/Dev-Lune/SysWatch/issues](https://github.com/Dev-Lune/SysWatch/issues)

---

© 2026 DevLune Studio · [devlune.in](https://devlune.in)
