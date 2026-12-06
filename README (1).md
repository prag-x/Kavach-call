# 🛡️ Kavach Call

**Real-time coercion shield for scam calls.** It detects the *pressure* in a call (fake authority, threats, isolation, money demands), not just the number, then interrupts the victim and prepares an alert for a trusted family guardian.

Innovate India 2026 · Cybersecurity & Digital Safety · Built solo by **Pragati Singh**, Thapar University

**Live demo:** https://prag-x.github.io/Kavach-call/
**Demo video:** https://drive.google.com/file/d/1KnvtR4rExtmJO-mD_3eIBy6bOhhRcXqo/view?usp=drive_link

## Screenshots
| Home | Scam alert |
|---|---|
| ![Kavach Call home screen with consent, scenarios and live microphone](screenshots/01-home.png) | ![Full-screen cooling-off warning in English, Hindi and Punjabi](screenshots/02-alert.png) |

![Dashboard: live captions, Panic Score, stage tracker, explanation and the guardian alert preview](screenshots/03-dashboard.png)

## The problem
In "digital arrest" and similar scams, fraudsters pose as CBI, police or customs officers and keep victims on the line while scaring them into transferring money. Number blocklists miss this, because the damage happens *during* the conversation.

## What the prototype does
- **Consent first:** nothing runs until the user opts in.
- **Live monitor:** simulated calls (3 scam, 2 genuine), live microphone (English / Hindi / Punjabi via the browser Web Speech API), or typed lines.
- **Coercion engine:** weighted signals for authority claims, urgency/isolation, threats and money movement across Hinglish, Punjabi and English, with a stage tracker and a 0-100 Panic Score.
- **Explainable:** shows exactly which phrases fired and why. Reassuring phrases ("never share your OTP") lower the score to avoid false alarms.
- **PII masking:** Aadhaar numbers, account numbers and OTPs are masked on screen.
- **Intervention:** at a score of 70 or more, a full-screen cooling-off warning in English, Hindi and Punjabi with a 60-second timer.
- **Guardian alert (preview):** builds a privacy-preserving message (scam type, risk, signals, family safe-word; no audio or transcript) with one-tap share and call buttons.
- **Privacy ledger:** shows what stayed on the device and what the guardian alert contains.
- **Test bench:** runs all scripted calls and reports scam recall and false alarms.

## Try it in 60 seconds
1. Tick the **consent** box.
2. Pick **Digital-arrest scam (Hinglish)** and press **Play simulated call**.
3. Watch the alert fire at 0:20, **before** the caller asks for money. Then play **GENUINE: bank EMI reminder** to see it stay green, and press **Run all scripted calls** at the bottom.

## Run it locally (Python 3.9+, no installs)
```bash
python3 server.py            # open http://localhost:8000
python3 test_engine.py       # unit tests
```
The page shows **"Backend connected"** when the server is running. Without it (for example on GitHub Pages) the same page runs in browser-only mode.

## Architecture
`Web Speech API / scripted call → PII masking → engine (rules + stage tracker) → Panic Score → cooling-off screen → guardian alert preview (share / call)`

The Python backend (`server.py`) serves the app and exposes `/api/analyze` and `/api/health`. Audio and transcripts are never stored or sent anywhere.

| File | Purpose |
|---|---|
| `index.html` | Frontend (phone mockups, dashboard, test bench) |
| `server.py` | Backend: serves the app, `/api/analyze`, `/api/alert`, `/api/health` (standard library only) |
| `engine.py` | Coercion engine (multilingual rules, false-alarm guard) |
| `test_engine.py` | Unit tests |
| `Dockerfile` | Container deployment |

## Future scope
- **Automated Telegram bot delivery** of the guardian alert. A scaffold exists (`/api/alert` plus `.env.example`), but it has not been live-tested yet, so the prototype currently offers a share link and a call button instead.
- Multilingual embedding classifier and on-device Whisper speech-to-text.
- More Indian languages, plus bank and telecom pilots.

## Honest limitations
Rule-based engine tested on a small scripted set (not a field accuracy figure). Android restricts third-party access to call audio, so a real rollout needs OS or telecom integration. Aligned with the principles of India's DPDP Act 2023 (consent, purpose limitation, data minimisation).

## Deploy
- **Frontend only:** GitHub Pages (Settings → Pages → `main` / root).
- **With backend:** any host that runs Docker or Python (Render, Railway).

MIT License
