# System & Integration QA Test Case Matrix

Structured functional, negative-path, boundary, and security verification cases for the Discord Multipurpose Bot platform.

| Test ID | Module | Test Objective | Preconditions & Steps | Expected Result | Priority |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `TC-AI-01` | AI Chatbot | Verify contextual reply generation | Valid `GEMINI_API_KEY` configured; `@mention` bot with natural prompt | Bot returns coherent response via Gemini API within timeout | High |
| `TC-AI-02` | AI Chatbot | Graceful handling of missing API key | Remove `GEMINI_API_KEY` from `.env` and `@mention` bot | Bot logs configuration warning without crashing the event loop | High |
| `TC-API-01` | REST API Server | Fetch authenticated runtime telemetry | Send `GET /stats` (`GET_DASHBOARD_STATS`) with valid `X-API-Key` header | Returns `HTTP 200` JSON containing bot status, latency (ms), and loaded Cogs | High |
| `TC-API-02` | REST API Server | Reject missing or invalid API key | Send request to API endpoint with wrong or empty `X-API-Key` header | Returns `HTTP 401 Unauthorized` and blocks internal telemetry exposure | Critical |
| `TC-ECO-01` | Economy | Enforce 24-hour `!daily` cooldown | Invoke `!daily` twice within a 24-hour window | First call credits `+200` coins; second call rejects duplicate claim with remaining cooldown timer | Medium |
| `TC-MOD-01` | Moderation | Enforce role-based authorization on `!ban` / `!clear` | Non-admin member invokes `!clear 10` or `!ban @user` | Command is denied with permission error; zero messages or members affected | Critical |
| `TC-MOD-02` | Word Filter | Auto-delete blacklisted vocabulary | Admin adds term via `!addword`; regular user posts message containing term | Message is deleted immediately and moderation warning is dispatched | High |
| `TC-VOC-01` | Temp Voice | Auto-cleanup idle private voice channel | User creates room via `!myvoice`, joins, then all members leave for `> 60s` | Bot automatically deletes the empty temporary voice channel after 60s | Medium |
