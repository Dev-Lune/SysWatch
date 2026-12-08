# SysWatch feature list

Current versions: desktop 0.6.1, Android 1.5.0. Claude Code, Codex, OpenCode, the clipboard, shortcuts, the mixer, the process tree and weather need both. SysWatch is not affiliated with Anthropic, OpenAI or OpenCode's authors.

## Connection

| Mode | How it works | Needs |
|---|---|---|
| Cloud | The desktop app sends readings through the SysWatch cloud relay at most every 2 seconds; the phone subscribes. Works from anywhere. | Internet on both |
| Local | The phone connects straight to the desktop app on port 47800 and receives every sample as it is taken. | Same Wi-Fi, or Tailscale |

- Pair by scanning one QR code. It carries the code, the mode, the PC's addresses and the port.
- In local mode the phone finds the PC again by itself if the router gives it a new address.
- The phone tries each address in order: Wi-Fi first, Tailscale last.
- The phone only reads, except for what you allow on the PC, and all of it in Local and Tailscale mode only:
  - On by default: play, pause and skip for media, and timers shared with the phone (a timer only shows a small window on the PC).
  - Off until you switch them on: volume, the mixer, the microphone's mute, lock, sleep, display on and off, restart, shut down, ending a task or a process tree, starting a job or a shortcut you saved on the PC, the clipboard, and Claude Code (watching sessions, answering prompts, typing prompts).
  - The phone cannot run anything you did not save on the PC yourself. Windows' own processes are hidden from it and never ended.

## Android app 1.5.0

**Tabs**
- Overview, Faces, Tools and Settings, plus an Agents tab when Claude Code, Codex or OpenCode is on the PC (a setting: Auto, Always or Never)
- The tab bar is a floating glass pill: hold it and it magnifies what is under it as you slide between tabs; the capsule turns Claude orange over the Agents tab
- Settings in four groups: Your PC, How it looks, How it behaves, This app

**Agents: Claude Code, Codex and OpenCode** (Wi-Fi and Tailscale, desktop 0.6.0, when set up on the PC)
- One tab for every agent on the PC, with All, Claude Code, Codex and OpenCode chips; only installed agents show, and one whose hooks or plugin are missing says Needs setup with the steps
- Codex: sessions, conversations and its usage limits; OpenCode: sessions, tokens and cost, permissions answered allow once or reject
- Sessions as cards: project, folder, state, model, tokens, age and running tasks, each with the buddy in the pose of its state
- The conversation in Claude Code's own console colours, with pictures Claude read as thumbnails, subagents as a tree and background tasks with End
- Allow or Deny a permission prompt from the app or from its notification, also on the lock screen; a notification offers Allow only for a command it shows whole
- Type the next prompt to a session; a session started before SysWatch set up its hooks can only be watched
- About Claude: how it works, what you can do, usage from the PC's transcripts (no tokens spent) and the 5-hour and weekly limits as rings
- The animated buddy, drawn in code: nine poses that follow the session; tap it in the header and it flies out to say hi
- Changing a session's mode from the phone is not offered

**Glass and motion**
- One glass recipe for the tab bar, floating headers, sheets, dialogs, chips and round buttons
- Motion setting: Full, Reduced or Off (also in the first run); Off means no blur, opaque surfaces and no flights

**Tools** (Local and Tailscale, when allowed on the PC)
- Timers shared with the PC: presets, custom lengths on three scroll wheels, a stopwatch and pomodoro, a pill on every screen and a full timer face
- Volume in steps with haptics, a mixer for each app playing sound, the microphone's mute
- Processes as a tree with each program's own icon: open a row to see what it started and the services it hosts, End for one process or the whole tree; Windows' own processes are hidden
- Shortcuts from the PC: groups, search, your own pictures, delete and reorder from the phone
- Clipboard: Copy from PC and Send to PC, and from the share sheet
- Jobs saved on the PC, started by number
- Lock, sleep, display off and on, restart and shut down; restart and shut down wait 15 seconds and can be cancelled

**Overview**
- Cards for CPU, GPU, memory, network, storage, battery and system uptime, each with a history graph
- Quick tools: pin shortcuts, timers, the mixer, the clipboard, power, now playing and weather to the top
- Your alert limit drawn as a red line on the gauge, bar and graph
- Show, hide and reorder cards; roomy or compact layout; five layouts: Bridge, Gauges, Strip charts, Ledger, Focus
- When the PC stops answering: the PC drawn asleep, when it was last seen and what to check; it returns to live readings by itself
- Several PCs on one phone, each with its own pairing: tap the PC's name to switch
- No PC nearby? Try without a PC shows a sample PC; nothing is paired or saved

**Your PC card**
- The Windows account picture, the PC's name, user and Windows version, how it is connected, the specs it sent, the SysWatch version, and Unpair

**Weather** (fetched by the phone from Open-Meteo, off until you pick a town)
- Type a town, or tap Use my location to read an approximate location once
- A glass sheet from Overview: temperature, the sky in words, feels like, high and low, the hours and the days
- A photo of the town from Wikipedia and Wikimedia Commons, with its author and licence, where a free one exists; a sky drawn for the hour otherwise

**Now playing** (Local and Tailscale)
- What the PC is playing, with its cover and progress, on Overview
- Music standby faces coloured from the cover, with a stepped volume control: Poster, Ambient, Glossy, Vinyl, Quiet and Cassette
- Play, pause and skip from the phone

**Look**
- Crafted or Classic: Crafted gives each reading its own colours and a drawing of its hardware, on Overview, Tools, Settings and the PC offline screen
- Six styles: Classic (the default for new installs), Stickers, Solid, Banner, Tiles and Pills
- One accent colour, chosen by you: cobalt, amber, cyan, green, violet, rose, mono, or matched to your wallpaper on Android 12 and newer
- Light, dark and true black themes; the dark background is neutral graphite

**Alerts**
- Rules as sentences: "CPU load above 90%"
- Limits on load, memory, battery, network speed, storage and temperatures
- A quiet period per alert: 1 minute, 5 minutes, 15 minutes or 1 hour
- One-tap starter alerts; export and import as a file

**Live updates** (Android 16)
- One ongoing update in the status bar, the most pressing first: a Claude Code prompt, a PC alert, a running timer

**Standby**
- 63 always-on faces for a phone on a stand, and one you build yourself, in eight collections: Claude, Clocks, Gauges, Graphs, Art, Music, Weather and Mine, with Essentials and Favourites as filters
- The Faces tab shows every face as a live mini card, two to a row
- 24 art faces: Blocks, Orbit Arc, Weave, Bloom, Spectrum, Horizon, Gauge, Type, Pixel, Canvas, Circuit, Minimal Stack, Retro Flip, Analog Glow, Glass, Neon Ring, Weather Mix, Media, Terminal, Matrix, Waveform, Dashboard, VHS and Space, which draws the Earth from NASA's own pictures
- Claude faces: Workstation (the buddy on its stage, the focused session's steps and a clock), Buddy, Sessions and Usage
- Weather faces: Sky, Forecast, Scene (the town's photo or a drawn sky, edge to edge), Instruments, Postcard, Dial and Almanac
- Mine: build your own face on a 12 by 20 grid with a clock, the date, readings as numbers, rings, bars or graphs, weather, now playing, the timer, text and pictures; save, duplicate, export and delete
- Each face remembers its own font; Network, Thermals, Traces, Pulse and Pixel are redrawn
- Tap the face to show or hide the controls; they hide by themselves after 4 seconds
- Burn-in protection; dim when idle or stay bright; framed or full screen

**Widgets**
- Four home screen widgets: Rings, Bars, Numbers and Trace, each its own entry in the launcher's list, so several can sit on the home screen at once
- Settings, Widget shows each one and adds it to the home screen
- Shows "PC offline" when readings stop

**Languages**
- English, German, French, Spanish and Russian built in, picked on the first screen
- New and corrected translations download by themselves; anyone can contribute one through the `translations` folder

**Updates and feedback**
- Google Play in-app updates, and What's new once after each update
- Send feedback from Settings: your message, the app and Android version and the phone model, nothing about your PC

## Desktop app 0.6.1

- Claude Code for the phone: watches the sessions in `~/.claude/projects` (it only reads files Claude Code already writes and spends no tokens), and, if you install the hooks, holds a permission prompt for the phone to answer while the PC is idle and a phone is connected, up to 90 seconds, before Claude Code asks on the PC
- The hooks and a status line go into Claude Code's settings.json, with a backup; your other hooks are left alone, a status line you already had keeps running, and Remove or uninstalling takes SysWatch's part out
- Typed prompts from the phone: one switch, Wi-Fi and Tailscale only
- Claude Code usage (totals, per project, per model, by day) and the 5-hour and weekly limits for the phone
- Settings, Agents: one card per agent (Claude Code, Codex, OpenCode) with its state (Installed, Needs setup, Needs updating, Not on this PC), Install and Remove
- Codex: sessions, conversations and usage limits read from its own files; Allow, Deny and prompts from the phone through SysWatch's Codex hooks, which Codex asks you to trust in /hooks
- OpenCode: sessions, tokens and cost; permissions answered allow once or reject, never always, through a small SysWatch plugin
- Clipboard: off, a button or sync, each way on its own, and a clipboard card
- Shortcuts in seven kinds with your own name, icon and colour, groups, up to 200, drag to reorder, export and import; pick an app from the Start menu, take a program's own icon, or drop a link, file, folder, program or .lnk onto the card
- Volume mixer for each app, the microphone's mute, display on, pomodoro and four styles for the timer window
- Process tree for the phone, program icons, and the Windows account picture for the Your PC card; Windows' own processes are hidden and refused
- Administrator rights, granted once, to end protected tasks and stop third-party services from the phone; offered only when SysWatch is installed for all users in Program Files
- Weather on Overview for a town you type (Open-Meteo), off until you pick one
- Seven looks: the original glass, Bold light, Bold dark, Fluent, Bench, Paper and Mono; its own title bar in every look
- Settings that back themselves up: the last 3 good copies and a mirror, a broken file restored at start; uninstalling keeps them unless you tick delete app data
- The pairing identity is kept in Windows Credential Manager, so pairing survives restarts, updates and reinstalls
- A versions list in Settings, Updates with what each release changed; it tells you when a newer version is out
- Tools: timers (1, 5, 10 and 25 minutes, custom, stopwatch, pomodoro) with a small always-on-top timer window, and jobs (saved commands the phone can start by number)
- Settings in pages, each setting in one place
- System controls from the phone, off by default, Local and Tailscale only, protected by the pairing code and rate limited
- The window shrinks to 720 x 520: tiles drop detail in steps and nothing overlaps
- Now playing card, read from Windows media controls; shared with the phone over the local connection only
- English, German, French, Spanish and Russian, starting in the Windows language; new text arrives without an update
- Lightweight mode; hidden in the tray it uses about 55 to 73 MB and under 0.5% of one core
- Choose Cloud or Local on first run; change it in Settings without restarting
- Pairing screen lists the PC's addresses and marks the Tailscale one
- Tray icon with show, pair, pause and quit; Quit asks first; optional start with Windows
- Windows 10 and 11, 64-bit
- SysWatch Freeware Licence: free to use and to share unmodified

---

The original 0.1.0 catalogue follows.

# SysWatch v0.1.0 feature catalogue

## Desktop Agent (Windows)

### System Tray Operation
- Tray-first design: main window hidden at launch
- Left-click tray icon to toggle dashboard visibility
- Right-click context menu: Show / Pair / Pause / Quit
- Single-instance enforcement: no duplicate processes

### Hardware Telemetry
| Metric | Details |
|--------|---------|
| CPU | Total usage %, per-core usage, frequency (MHz/GHz), temperature (°C/°F), core count, vendor, brand string |
| RAM | Used/Total/Available (MB/GB), swap used/total |
| GPU | Utilization %, VRAM used/total, temperature, power draw (W), fan speed (%), name, source driver |
| Disk | Per-volume used/total (GB), aggregate read/write throughput (KB/s) |
| Network | Download/upload throughput (Kbps), lifetime cumulative bytes |
| Battery | Charge %, state (charging/discharging/full), minutes remaining |
| System | Uptime, process count, fan speed (RPM) |

### GPU Support
- **NVIDIA**: Full metrics via NVML (utilization, VRAM, temp, power, fan)
- **Fallback**: sysinfo Component sensors for AMD/Intel (temp, basic util)

### Pairing System
- 6-character Crockford-alphabet code (no ambiguous chars: I, O, 0, 1)
- No accounts, no cloud auth: just enter the code on your phone
- Code persists in OS keychain via `keyring` crate
- QR code generation for easy mobile scanning

### Publishing
- 2-second broadcast interval to Supabase Realtime channel `watch_code_<CODE>`
- 30-second heartbeat upsert to `active_nodes` table
- REST transport (no WebSocket maintenance on desktop)
- Payload ~800 bytes JSON per tick
- Pause/resume publishing from tray menu

### Storage & Security
- Secrets (machine_id, pairing code, Supabase creds) stored in OS keychain
- Non-sensitive preferences in `%APPDATA%/dev.syswatch.core/config.json`
- Row-level security on Supabase: anonymous readers can only query by exact pairing code
- Process-list broadcasting off by default (privacy toggle in Settings)

### Configuration
- Onboarding flow for Supabase URL + anon key
- Compile-time env vars for CI-baked defaults
- Runtime config file override
- Works locally without Supabase (publishing disabled, dashboard still functional)

### Logging
- Daily rotating log files in app data directory
- Configurable via `SYSWATCH_LOG` environment variable
- Debug builds include stderr output

---

## Android Companion App

### Dashboard (Portrait)
- Premium dark glass UI with gradient backgrounds
- 3-column hardware cards: CPU, GPU, Memory
- Circular meters with accent-colored ring strokes
- Real-time waveform graphs (sparklines) per metric
- Storage + Network side-by-side cards
- Battery card (full width)
- Bottom stat strip: Uptime, System Temp, Processes, Power

### Standby Mode (Landscape)
- Full-screen immersive showcase: turns phone into a desk monitor
- 3-panel layout: CPU, GPU, Memory with large circular meters
- Waveform graphs per panel
- Nav rail with close button
- Auto-locks landscape, hides system bars, keeps screen on
- Bottom stat strip: Uptime, Temp, Battery, Power

### Monitor (Alerts)
- Custom threshold rules (metric > value → notify)
- Per-rule enable/disable toggle
- Cooldown period to prevent notification spam
- Export/import alert rules as JSON
- Premium dark themed cards

### Settings
- Theme: System / Light / Dark / AMOLED
- Dynamic color (Android 12+ Material You)
- Units: Metric / Imperial
- Sparkline window: configurable sample count
- Power: Keep screen on, low-power mode, persistent service
- Pairing management (unpair)

### Pairing
- 6-slot OTP-style code input with animated focus
- Paste from clipboard
- QR code scanner (Google Code Scanner via Play Services)
- Camera permission request on first scan
- Deep link support: `syswatch://pair?code=XXXXXX`
- Error shake animation on invalid codes

### Widget
- Glance-based home screen widget
- 3 responsive layouts: 2×1 compact, 4×1 wide, 4×2 tall
- Live CPU/GPU/RAM percentages with progress bars
- Matches standby mode visual language
- Auto-updates every 2 seconds while service is running
- Stale state detection (shows "Open SysWatch" when offline)

### Connectivity
- Supabase Realtime WebSocket subscription
- Auto-reconnect with exponential backoff
- Connection state indicators: Live, Sync, Retry, Paused, Offline
- Foreground service for background operation
- Presence announcer for active node tracking

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Desktop backend | Rust + Tauri v2 |
| Desktop UI | React + Vite + Tailwind + Zustand |
| Mobile | Kotlin + Jetpack Compose + Hilt + Glance |
| Transport | Supabase Realtime (REST broadcast + WS subscribe) |
| Secrets | OS keychain (keyring crate / Android Keystore) |
| GPU | NVML (NVIDIA) + sysinfo fallback |
| Packaging | NSIS + MSI (Windows), APK (Android) |

---

© 2026 DevLune Studio · [devlune.in](https://devlune.in)
