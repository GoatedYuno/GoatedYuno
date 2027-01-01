<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="GoatedYuno. IT security, networks and systems.">
</picture>

## About

My focus is IT security and systems engineering: how networks and systems are built, where they are vulnerable and how to secure them. I learn by building, so I write my own tools, mostly in Rust.

## Focus

**Security**

- Finding insecure configurations and explaining the risk behind them
- Defensive and offensive security, because good defense starts with knowing the attack
- Safe handling of credentials, host keys and sensitive data
- Web security testing with Caido and practice on CTF challenges

**Networks and infrastructure**

- Configuring and hardening Cisco IOS and IOS XE devices
- Secure remote access with SSH, access lists and proper authentication
- Quality of Service (QoS) on Cisco networks
- Virtualized servers with Proxmox, Linux and Docker
- Configuration backups and change tracking

**Systems and software engineering**

- Command-line and desktop software in Rust
- Scripts and applications in Python, Java and C/C++
- Windows applications with Tauri, Svelte and TypeScript
- Automated tests and builds with GitHub Actions

## Projects

### Cisco Config Wächter

Finds insecure settings in Cisco IOS and IOS XE configurations, explains each risk and lists the commands that fix it.

- Reads a saved configuration or fetches it from the device over SSH
- Checks the device's host key before it sends a password
- Compares each backup with the last one and marks new findings
- Never changes the configuration on the device

`Rust` `SSH` `Cisco IOS` · Tested on Linux and Windows with every push · Private repository

### RiftCoach

A Windows companion for League of Legends that follows a match from champion select to the final statistics.

- Transparent in-game overlay that never blocks a click
- No injection into the game and no simulated input
- Match history stored locally in SQLite, with no account or server

`Rust` `Tauri` `Svelte` `TypeScript` `SQLite` · Private repository

## Tech stack

| | |
|:--|:--|
| **Languages** | Rust, Python, Java, C/C++, TypeScript, JavaScript |
| **Scripting and web** | Bash, PowerShell, HTML, CSS, Svelte |
| **Security** | Caido, CTF challenges, configuration audits |
| **Networking** | Cisco IOS, Cisco IOS XE, QoS, SSH, SNMP |
| **Infrastructure** | Linux, Proxmox, Docker, virtual machines |
| **Desktop and data** | Tauri, SQLite |
| **Workflow** | Git, GitHub Actions |
