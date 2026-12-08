# Security

What SysWatch does on your PC, what leaves it, and how to tell us about a problem. This describes
SysWatch for Windows 0.6.1.

## What runs on the PC

- **One program, as you.** SysWatch runs with your account's rights, never as administrator. It reads
  the PC's stats (CPU, GPU, memory, network, storage, battery), what is playing, and, if you turn them
  on, your processes and clipboard.
- **A small server for your phone**, on port 47800 by default, on your Wi-Fi and Tailscale addresses.
  Every request must carry the pairing code; without it the answer is "wrong code" and nothing else.
  After 20 wrong codes in a minute an address is refused until the minute is over.
- **Discovery on the local network**, so the phone can find the PC. It answers only a phone that sends
  the right code.
- **Hooks for Claude Code, Codex and OpenCode**, only when you install them in Settings. They talk to
  SysWatch on this PC only (loopback), and every message is signed with a secret that never leaves the
  PC. The uninstaller takes them out again.
- **The pairing identity** (the code, this PC's id and the hooks' secret) is kept in Windows' credential store.

## What reaches the phone

Over Wi-Fi or Tailscale, straight from the PC: the stats, what is playing, and what you have switched on
(your processes, the clipboard, Claude Code, Codex and OpenCode sessions). This local connection is not
encrypted by SysWatch: on Wi-Fi it is protected only by the pairing code, so anyone on the same network
who can watch its traffic can read it. Tailscale encrypts what it carries. Only your own processes are
listed; Windows' own and other accounts' are counted, never named.

What the phone can do to the PC is off unless you turn it on, with two exceptions that are on by default
and work only over Wi-Fi and Tailscale: media keys (play, pause, next), and timers, which only show a
small window on the PC. Volume, lock, sleep, ending a task, jobs, power and prompts to an agent each
have their own switch. A job is defined on the PC; the phone only sends its id. Ending a task is
limited to your own processes, never one Windows needs.

## What reaches the cloud

Only in cloud mode, which you choose. SysWatch sends the stats to DevLune's relay (Supabase) at most every
2 seconds, and a heartbeat with the pairing code every 30 seconds. With "share processes" on, the five
busiest process names go too.

Never sent to the cloud: what is playing, the clipboard, timers, jobs, controls, agent sessions and
prompts, and anything else that travels over Wi-Fi or Tailscale. A test checks that the cloud message
carries none of them.

**The pairing code is the only key to the cloud stream.** Anyone who has it can read what your PC sends
there. If that matters to you, use Wi-Fi or Tailscale.

## The pairing code

Six characters from 32 letters and digits (about a billion codes), made on the PC. The phone stores it
and sends it with every request. A new code unpairs every phone. A phone unpairs only when the PC itself
says, twice in a row, that its code is wrong.

## Administrator rights

Never by default. In Settings you can allow tasks that need administrator rights (ending one of your
processes that runs as administrator, stopping a third-party service). It is offered only when SysWatch is installed for all users, in
Program Files, in a folder only administrators can change. Windows asks once, a helper task is
registered, and it does two things only: end a process by its id, name and start time, or stop a
third-party service by name. Turning the switch off removes it; so does the uninstaller.

The firewall button in Pairing ("Allow on private networks") asks Windows for permission each time and
runs Windows' own netsh to add one rule for SysWatch, for private networks only.

## Reviews

| Review | Date | Scope | Findings |
|---|---|---|---|
| 1 | 1 Dec 2026 | The phone server, pairing, Claude Code hooks, ending tasks | 12, all fixed |
| 2 | 2 Dec 2026 | The administrator helper | 8, all fixed |
| 3 | 6 Dec 2026 | Codex and OpenCode | 10, all fixed |
| 4 | 7 Dec 2026 | The firewall button, the helper's elevation, the connection check, the feedback form | 4, all fixed |

## Reporting a problem

Please report security problems privately through GitHub: on
[Dev-Lune/SysWatch](https://github.com/Dev-Lune/SysWatch), open **Security**, then **Report a
vulnerability**. Say what you found, how to reproduce it, and which versions. Please do not open a public
issue for it.
