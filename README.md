# Discord Multipurpose Bot

[![CI Pipeline](https://github.com/duynguyen1012/discord-multipurpose-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/duynguyen1012/discord-multipurpose-bot/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)

Python Discord bot built with modular `discord.py` Cogs, SQLite persistence, an `aiohttp` status/config endpoint protected by `X-API-Key`, optional Gemini AI chat, and a CustomTkinter desktop control panel.

---

## Architecture

```mermaid
flowchart LR
    subgraph Control["Local GUI & Internal API"]
        GUI["CustomTkinter Desktop Panel<br/>(setting_gui.py)"]
        REST["aiohttp REST Server<br/>(X-API-Key Auth • Health/Stats)"]
    end

    subgraph Core["Bot Core (main.py)"]
        BOT["discord.py Router"]
        DB[("SQLite DB<br/>(Users • Economy • Filters • Queue)")]
    end

    subgraph Cogs["Cog Modules"]
        C1["AI Chat (Gemini)"]
        C2["Moderation & Anti-Scam"]
        C3["Economy, Shop & Rank Cards"]
        C4["YouTube Music Queue (yt-dlp)"]
        C5["Social Feed Poller"]
        C6["Tickets & Temp Voice"]
    end

    GUI --> BOT
    REST --> BOT
    BOT <--> DB
    BOT --> C1 & C2 & C3 & C4 & C5 & C6
```

---

## Main Modules

- **AI Replies (`cogs/ai_chatbot.py`):** Responds when mentioned using the Gemini API, falling back gracefully if no API key is configured.
- **Moderation & Anti-Scam (`cogs/moderation.py`, `cogs/utilities.py`):** Role-gated `kick`/`ban`/`mute`/purge commands, phishing-domain regex + blacklisted word filtering, private ticket channels, and auto-closing temporary voice channels.
- **Economy & Rank Cards (`cogs/economy.py`):** Daily rewards, SQLite XP/level progression, role shop, and rank images rendered with `Pillow`.
- **Music & Social Feeds (`cogs/music.py`, `cogs/social.py`):** Voice queue playback via `yt-dlp` + `FFmpeg` and background feed polling.
- **Desktop GUI & Status API (`setting_gui.py`, `core/api_server.py`):** Desktop interface for config/keys/process stats paired with an `aiohttp` endpoint enforcing `X-API-Key` auth (`401`/`403`/`400` negative handling).

---

## Automated Testing & Verification

- **Automated CI Suite ([`tests/test_bot_qa.py`](./tests/test_bot_qa.py)):** Runs 5 Pytest checks covering missing/invalid `X-API-Key` (`401`), valid dashboard telemetry (`200`), malformed JSON (`400`), non-owner `UPDATE_CONFIG` privilege block (`403`), SQLite XP-to-level writes, and scam-link regex detection.
- **Test Scenario Matrix ([`docs/test_cases.md`](./docs/test_cases.md)):** Documents functional, permission, and negative-path scenarios.

---

## Project Structure

```text
discord-multipurpose-bot/
├── .github/workflows/ci.yml # Runs Pytest API auth, SQLite & anti-scam tests
├── main.py                  # Bot entrypoint & Cog loader
├── setting_gui.py           # CustomTkinter control panel
├── core/
│   ├── api_server.py        # aiohttp server (X-API-Key auth & health probe)
│   ├── database.py          # SQLite schema & helpers
│   └── shared.py            # Runtime config & scam-domain regex
├── cogs/
│   ├── ai_chatbot.py
│   ├── economy.py
│   ├── moderation.py
│   ├── music.py
│   ├── social.py
│   ├── utilities.py
│   └── welcome.py
├── docs/
│   ├── BAO_CAO_CNPM.md
│   └── test_cases.md        # Test scenario matrix
├── tests/
│   └── test_bot_qa.py       # 5 automated Pytest tests
├── .env.example
├── config.example.json
├── nixpacks.toml
└── requirements.txt
```

---

## Quick Start

```bash
git clone https://github.com/duynguyen1012/discord-multipurpose-bot.git
cd discord-multipurpose-bot

python -m venv .venv
# Windows: .\.venv\Scripts\activate  |  Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

# Run automated Pytest checks (no Discord token required)
pytest -v tests/

# Run desktop panel or headless bot
cp .env.example .env
cp config.example.json config.json
python setting_gui.py
```
*(Voice playback requires `ffmpeg` on `PATH`.)*

---

## License

Released under the [MIT License](./LICENSE). Copyright (c) 2026 [Nguyen Duc Duy](https://github.com/duynguyen1012).
