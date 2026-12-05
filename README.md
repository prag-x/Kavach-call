# 🛡️ Kavach Call

**Real-time coercion shield for scam calls.** It detects the *pressure* in a call (fake authority, threats, isolation, money demands), not just the number, then interrupts it and alerts a trusted family guardian.

Innovate India 2026 · Cybersecurity & Digital Safety · Built solo by **[PRAGATI SINGH]**, [THAPAR UNIVERSITY]
**Live demo:** [LINK] · **Demo video:** [LINK]

## Run it (2 minutes, Python 3.9+, no installs)
```bash
python3 server.py            # open http://localhost:8000
python3 test_engine.py       # unit tests
```
The page shows **"Backend connected"** when the server is running. Without it (for example on GitHub Pages) the same page runs in browser-only mode.

## Real Telegram alerts (optional)
1. In Telegram, message **@BotFather**, send `/newbot`, and copy the token.
2. Send any message to your new bot.
3. Open `https://api.telegram.org/bot<TOKEN>/getUpdates` and copy `"chat":{"id": ...}`.
4. `cp .env.example .env` and fill in `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`, then restart.
The badge changes to "Telegram live", and an alert is delivered to your chat when a scam call crosses the threshold. Without keys it runs in dry-run mode.

## Architecture
`Web Speech API / scripted call → PII masking → POST /api/analyze (engine.py) → stage tracker + Panic Score → cooling-off screen → POST /api/alert → Telegram`
Only a short summary is sent (risk, scam type, signals, time). Audio and transcripts are never sent or stored.

| File | Purpose |
|---|---|
| `index.html` | Frontend (phone mockups, dashboard, test bench) |
| `server.py` | Backend: serves the app, `/api/analyze`, `/api/alert`, `/api/health` (standard library only) |
| `engine.py` | Coercion engine (multilingual rules, false-alarm guard) |
| `test_engine.py` | Unit tests |
| `Dockerfile` | Container deployment |

## Deploy
- **Frontend only:** GitHub Pages (Settings → Pages → `main` / root).
- **With backend:** any host that runs Docker or Python (Render, Railway). Set the two Telegram variables as environment secrets. Note that `/api/alert` is rate-limited to one alert per 10 s.

## Honest limitations
Rule-based engine tested on a small scripted set (not a field accuracy figure). Android restricts third-party access to call audio, so a real rollout needs OS or telecom integration. Roadmap: multilingual embeddings, on-device Whisper, more Indian languages, bank/telecom pilots. Aligned with the principles of India's DPDP Act 2023 (consent, purpose limitation, data minimisation).

MIT License
