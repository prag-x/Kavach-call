"""Kavach Call backend: serves the app, scores text, relays guardian alerts to Telegram. Standard library only."""
import json, os, time, urllib.parse, urllib.request
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from engine import calc

ROOT = Path(__file__).parent
env = ROOT / ".env"
if env.exists():
    for line in env.read_text().splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip())
last_alert = [0.0]

def telegram_ready():
    return bool(os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID"))

def send_alert(message):
    if time.time() - last_alert[0] < 10: return {"sent": False, "mode": "rate-limited"}
    last_alert[0] = time.time()
    if not telegram_ready(): return {"sent": False, "mode": "dry-run"}
    data = urllib.parse.urlencode({"chat_id": os.environ["TELEGRAM_CHAT_ID"], "text": message}).encode()
    try:
        with urllib.request.urlopen(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage", data, timeout=10) as r:
            return {"sent": bool(json.load(r).get("ok")), "mode": "telegram"}
    except Exception as e:
        return {"sent": False, "mode": "error", "error": str(e)[:120]}

class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/api/health": return self.reply(200, {"ok": True, "telegram": telegram_ready()})
        if self.path in ("/", "/index.html"): return self.reply(200, (ROOT / "index.html").read_bytes(), "text/html; charset=utf-8")
        self.reply(404, {"error": "not found"})
    def do_POST(self):
        try: body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        except ValueError: return self.reply(400, {"error": "bad json"})
        if self.path == "/api/analyze": return self.reply(200, calc(str(body.get("text", ""))[:20000]))
        if self.path == "/api/alert": return self.reply(200, send_alert(str(body.get("message", ""))[:1500]))
        self.reply(404, {"error": "not found"})
    def log_message(self, *a): pass

if __name__ == "__main__":
    host, port = os.environ.get("HOST", "127.0.0.1"), int(os.environ.get("PORT", 8000))
    print(f"Kavach Call running at http://localhost:{port}  (Telegram: {'live' if telegram_ready() else 'dry-run'})")
    ThreadingHTTPServer((host, port), Handler).serve_forever()
