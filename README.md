# 🛡️ Kavach Call

**Real-time coercion shield for scam calls.** It detects the *pressure* in a call (fake authority, threats, isolation, money demands), not just the number, then interrupts it and alerts a trusted family guardian.

Innovate India 2026 · Cybersecurity & Digital Safety · Built solo by **Pragati Singh**, Thapar University
**Live demo:** https://prag-x.github.io/YOUR-REPO-NAME/ · **Demo video:** PASTE-YOUR-VIDEO-LINK-HERE

## Screenshots
| Home | Scam alert |
|---|---|
| ![Kavach Call home screen with consent, scenarios and live microphone](screenshots/01-home.png) | ![Full-screen cooling-off warning in English, Hindi and Punjabi](screenshots/02-alert.png) |

![Dashboard: live captions, Panic Score, stage tracker, explanation and the guardian's Telegram alert](screenshots/03-dashboard.png)

## Try it in 60 seconds
1. Tick the **consent** box.
2. Pick **Digital-arrest scam (Hinglish)** and press **Play simulated call**.
3. Watch the alert fire at 0:20, **before** the caller asks for money. Then play **GENUINE: bank EMI reminder** to see it stay green, and press **Run all scripted calls** at the bottom.

## Run it (2 minutes, Python 3.9+, no installs)
```bash
python3 server.py            # open http://localhost:8000
python3 test_engine.py       # unit tests
```
The page shows **"Backend connected"** when the server is running. Without it (for example on GitHub Pages) the same page runs in browser-only mode.

## Real Telegram alerts (optional)
1. In Telegram, open **@BotFather**, send `/newbot`, choose a name and a username ending in `bot`, and copy the **token** it gives you.
2. Open your new bot and press **Start** (the person who should receive alerts must do this, otherwise the bot cannot message them).
3. In a browser, open `https://api.telegram.org/bot<TOKEN>/getUpdates` (replace `<TOKEN>` with your token) and copy the number after `"chat":{"id":`.
4. Run `cp .env.example .env`, put both values in `.env` (no quotes, no spaces), and restart `python3 server.py`.
5. The page badge changes to **"Telegram live"**. Never commit `.env`; it is listed in `.gitignore`.
Without keys, alerts run in dry-run mode.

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
