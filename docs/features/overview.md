---
title: Welcome to WLED
hide:
  - navigation
  - toc
---

<p align="center">
  <img src="https://s.wled.me/logo.svg" alt="WLED">
</p>

<p align="center">
  <a href="https://github.com/wled/WLED/releases"><img src="https://img.shields.io/github/release/wled/WLED.svg?style=flat-square"></a>
  <a href="https://raw.githubusercontent.com/wled/WLED/main/LICENSE"><img src="https://img.shields.io/github/license/wled/WLED?color=blue&style=flat-square"></a>
  <a href="https://wled.discourse.group"><img src="https://img.shields.io/discourse/topics?colorB=blue&label=forum&server=https%3A%2F%2Fwled.discourse.group%2F&style=flat-square"></a>
  <a href="https://discord.gg/QAh7wJHrRM"><img src="https://img.shields.io/discord/473448917040758787.svg?colorB=blue&label=discord&style=flat-square"></a>
  <a href="https://github.com/wled/WLED"><img src="https://img.shields.io/badge/source-github-blue.svg?style=flat-square"></a>
  <a href="https://gitpod.io/#https://github.com/wled/WLED"><img src="https://img.shields.io/badge/Gitpod-ready--to--code-blue?style=flat-square&logo=gitpod"></a>
</p>

# Welcome to our project WLED! ✨

A fast and feature-rich firmware for ESP32 microcontrollers to control addressable LEDs — from simple strips to large 2D matrices and [HUB75](/advanced/HUB75) panels.

Originally created by [Aircoookie](https://github.com/Aircoookie), now maintained by a community of contributors under the stewardship of the Open Home Foundation.

## 🤝 Contributing

Want to help improve WLED? Awesome! Please skim [CONTRIBUTING.md](https://github.com/wled/WLED/blob/main/CONTRIBUTING.md) first - it covers how we like PRs and issues to look, including our take on AI-assisted contributions.
If you're an AI coding agent, [AGENTS.md](https://github.com/wled/WLED/blob/main/AGENTS.md) is for you - please read it before modifying any files. 😊

## ⚙️ Features

### Effects & Visuals

- [**200+ built-in effects**](/features/effects) including classic animations, audio-reactive, and 2D/matrix effects
- [50+ color palettes](/features/palettes) plus a built-in **custom palette editor** (PixelForge)
- [**2D LED matrix support**](/advanced/mapping) with dedicated 2D effects and flexible panel mapping
- [**HUB75 RGB matrix panel support**](/advanced/HUB75) (ESP32)
- [**AudioReactive**](/advanced/audio-reactive) effects — included by default, responding to sound via microphone, line-in, or network audio source
- Effect blending for smooth transitions between animations
- Antialiased drawing functions for smooth graphics

### Segments & Control

- [**Segments**](/features/segments) — apply different effects, colors and palettes to independent parts of your LED setup simultaneously
- Up to **250 presets** to save and recall colors, effects and segment configurations — supports [playlists](/features/presets) for automated cycling
- Nightlight function with configurable dimming curve
- Configurable **Auto Brightness Limiter** (per output) for safe operation

### Hardware Support

- **ESP32** (all variants: original, S2, S3, C3)
- [**Up to 17 LED outputs**](/features/multi-strip) on ESP32 using parallel I2S + RMT
- [Addressable LED support](/basics/compatible-led-strips): WS2812B, WS2811, WS2815, SK6812, WS2805, TM1914, APA102, WS2801, LPD8806, and many more
- RGBW, [RGB+CCT](/features/cct) and white-only strips
- PWM outputs for analog LEDs and dimmers
- [**Ethernet** support](/features/ethernet-lan) for a wide range of boards (QuinLED, LILYGO, Olimex, and more)
- Filesystem-based config for easy backup and restore of presets and settings
- Full OTA firmware updates (HTTP + ArduinoOTA), password-protectable

### Connectivity & Integrations

- **WLED app** for [Android](https://play.google.com/store/apps/details?id=ca.cgagnier.wlednativeandroid) [[Source](https://github.com/Moustachauve/WLED-Native-Android)] and [iOS](https://apps.apple.com/us/app/wled-official-app/id6446207239) [[Source](https://github.com/Moustachauve/WLED-Native-iOS/)], made by community member [Moustachauve](https://github.com/Moustachauve)
- [JSON](/interfaces/json-api) and [HTTP request](/interfaces/http-api) APIs
- **Multi-WiFi** — connect to up to 3 networks with automatic AP fallback
- **ESP-NOW** wireless sync between devices (no WiFi router required)
- [**MQTT**](/interfaces/mqtt) with Home Assistant discovery
- [**E1.31, Art-Net**](/interfaces/e1.31-dmx), [DDP](/interfaces/ddp) and [TPM2.net](/interfaces/udp-realtime) for DMX/professional lighting control
- [UDP realtime sync](/interfaces/udp-notifier) across multiple WLED devices
- [Alexa voice control](/advanced/remote-access-ifttt) (on/off, brightness, color)
- [Philips Hue sync](/interfaces/philips-hue)
- [diyHue](https://github.com/diyhue/diyHue) and [Hyperion](https://github.com/hyperion-project/hyperion.ng) integration
- [Adalight / TPM2](/interfaces/serial) (PC ambilight via serial)
- [Infrared remote control](/interfaces/infrared) (24-key RGB, receiver required)
- Timers and schedules (NTP time sync, full timezone and DST support)
- Native [Home Assistant integration](https://www.home-assistant.io/integrations/wled/): [![Start native Home Assistant integration configuration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start?domain=wled)

### Developer-Friendly

- **Usermod system** — extend WLED with community or custom modules without modifying core code
- Large and active [usermod library](/advanced/community-usermods) including AudioReactive, temperature sensors, rotary encoders, displays, and much more
- Well-documented [JSON API](/interfaces/json-api)
- Licensed under the **EUPL v1.2**

## 📲 Quick start guide and documentation

See the [getting started](/basics/getting-started) page!

[Tutorials and getting-started guides](/basics/tutorials) made by the community help you get your project running quickly.

## 🖼️ User interface

<img src="/assets/images/ui/headers/macbook-pro-space-gray-on-the-wooden-table.jpg" width="50%"><img src="/assets/images/ui/headers/walking-with-iphone-x.jpg" width="50%">

## 💾 Compatible hardware

See the [compatible hardware list](/basics/compatible-hardware).

## ✌️ Other

Licensed under the [EUPL v1.2](https://raw.githubusercontent.com/wled/WLED/main/LICENSE).  
Credits to all [contributors](/about/contributors)!  
CORS proxy by [Corsfix](https://corsfix.com/).

Join the Discord server to discuss everything about WLED!

<a href="https://discord.gg/QAh7wJHrRM"><img src="https://discordapp.com/api/guilds/473448917040758787/widget.png?style=banner2" width="25%"></a>

Check out the WLED [Discourse forum](https://wled.discourse.group)!

If you'd like to reach the original creator privately: [christian.schwinne@openhomefoundation.org](mailto:christian.schwinne@openhomefoundation.org).

If WLED brightens up your day, you can send a gift to its individual maintainers (sponsor buttons on [GitHub](https://github.com/wled/WLED)!) and [support the Open Home Foundation](https://www.openhomefoundation.org/structure/#support-our-work).

<p align="center">
  <a href="https://openhomefoundation.org"><img src="https://s.wled.me/ohf_project.png" alt="A project from the Open Home Foundation"></a>
</p>

!!! danger "**Disclaimer**"
    If you are prone to photosensitive epilepsy, we recommend you do **not** use this software.  
    If you still want to try, avoid strobe, lightning or noise modes and high effect speed settings.  
    As per the EUPL license, no liability is assumed for any damage to you or any other person or equipment.
