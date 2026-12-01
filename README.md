# Discord Multipurpose Bot — Modular Community, Economy, AI & API Suite

[![CI Pipeline](https://github.com/duynguyen1012/discord-multipurpose-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/duynguyen1012/discord-multipurpose-bot/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![discord.py](https://img.shields.io/badge/discord.py-Async%20Cogs-5865F2?logo=discord&logoColor=white)](https://discordpy.readthedocs.io/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![QA Test Cases](https://img.shields.io/badge/QA-Pytest%20%2B%20Test%20Matrix-10B981)](./docs/test_cases.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)

An all-in-one, modular **Python Discord Automation & Community Platform** built on **`discord.py` async Cogs**, **SQLite persistence**, a **secured internal REST stats server (`X-API-Key`)**, **Google Gemini AI conversational support**, and a **CustomTkinter desktop administration GUI**.

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    subgraph Admin["Local & Remote Control"]
        GUI["CustomTkinter Desktop GUI<br/>(setting_gui.py)"]
        REST["Internal REST API Server<br/>(X-API-Key Auth • Health/Stats)"]
    end

    subgraph Core["Async Bot Core (main.py)"]
        BOT["discord.py Event & Command Router"]
        DB[("SQLite Database<br/>(Users • Economy • Social Feeds • Filters)")]
    end

    subgraph Cogs["7 Modular Domain Cogs"]
        C1["🤖 AI Chatbot (Gemini)"]
        C2["🛡️ Moderation & Word Filter"]
        C3["💰 Economy, Shop & Rank Cards"]
        C4["🎶 YouTube Music Queue (yt-dlp)"]
        C5["📡 Social Radar (YT/TikTok/Reddit)"]
        C6["🎟️ Support Tickets & Temp Voice"]
    end

    GUI --> BOT
    REST --> BOT
    BOT <--> DB
    BOT --> C1 & C2 & C3 & C4 & C5 & C6
```

---

## ✨ Key Modules & Capabilities

- **🤖 Conversational AI Assistant (`cogs/ai_chatbot.py`):** Context-aware mention replies powered by Google Gemini with graceful degradation when API credentials are absent.
- **🛡️ Automated Moderation & Support Tickets (`cogs/moderation.py`, `cogs/utilities.py`):** Role-gated `kick`, `ban`, timed `mute`, bulk message purge, custom word-blacklist auto-deletion, 1-click private Support Ticket channels, and auto-expiring temporary voice rooms (`60s` idle cleanup).
- **💰 Server Economy & Custom Pillow Rank Cards (`cogs/economy.py`):** 24h `!daily` rewards, virtual wallet/role shop, and dynamically rendered graphical Rank/XP cards (`Pillow`).
- **🎶 Voice Music Streaming & Social Radar (`cogs/music.py`, `cogs/social.py`):** Queued audio streaming via `yt-dlp` + `FFmpeg` and scheduled 5-minute feed polling across YouTube, TikTok, Reddit, and Facebook.
- **🖥️ Desktop Configuration GUI & Monitoring API (`setting_gui.py`, `core/api_server.py`):** Visual launcher for bot tokens, command prefixes, and live process telemetry alongside an `X-API-Key`-authenticated JSON status endpoint.

---

## 🧪 QA & System Test Specification

Functional, negative-path, and security test cases (missing API keys, `401 Unauthorized` header rejection, permission boundaries, and command state transitions) are documented in **[`docs/test_cases.md`](./docs/test_cases.md)**.

---

## 📂 Project Structure

```text
discord-multipurpose-bot/
├── main.py                  # Async bot entrypoint & dynamic Cog loader
├── setting_gui.py           # CustomTkinter desktop configuration & launcher GUI
├── core/
│   ├── api_server.py        # Authenticated REST telemetry endpoint (X-API-Key)
│   ├── database.py          # SQLite schema & persistence helpers
│   └── shared.py            # Shared runtime config & state utilities
├── cogs/
│   ├── ai_chatbot.py        # Gemini AI conversational handler
│   ├── economy.py           # Daily rewards, balance, shop & Pillow rank cards
│   ├── moderation.py        # Kick/Ban/Mute/Clear & automated word filter
│   ├── music.py             # Voice channel queue & yt-dlp/FFmpeg playback
│   ├── social.py            # 5-minute multi-platform social notification poller
│   ├── utilities.py         # Ticket system & auto-deleting private voice rooms
│   └── welcome.py           # Member onboarding events
├── docs/
│   └── test_cases.md        # Functional & negative-path QA test case matrix
├── .env.example             # Environment variable template
├── config.example.json      # Bot runtime configuration template
├── nixpacks.toml            # Cloud container build specification
└── requirements.txt         # Python dependencies
```

---

## 🚀 Quick Start

```bash
git clone https://github.com/duynguyen1012/discord-multipurpose-bot.git
cd discord-multipurpose-bot

python -m venv .venv
# Windows: .\.venv\Scripts\activate  |  Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
cp config.example.json config.json

# Option A: Launch via visual desktop control panel
python setting_gui.py

# Option B: Run headless bot server directly
python main.py
```
*(Requires `ffmpeg` available on system `PATH` for voice music playback.)*
