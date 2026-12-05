"""Kavach Call coercion engine (Python port of the in-browser engine)."""
import math, re
SIG = {
 "auth": ("Authority claim", 18, r"\b(cbi|police|pulis|customs|narcotics|trai|inspector|cyber ?crime|court|fedex)\b|पुलिस|सीबीआई|ਪੁਲਿਸ|ਸੀਬੀਆਈ"),
 "urg": ("Urgency and isolation", 22, r"don.?t tell|kisi ko (mat|na)|kise nu na|stay on (the )?(video|line)|video call|disconnect mat|call na kato|line te bane|confidential|gupt|turant|urgent|abhi|24 hours|secret|किसी को (मत|न)|ਕਿਸੇ ਨੂੰ ਨਾ"),
 "thr": ("Threat escalation", 25, r"arrest|warrant|jail|money laundering|case (register|darj)|illegal|block|freez|frozen|seiz|legal action|giraftar|drugs|गिरफ्तार|ਗ੍ਰਿਫ਼ਤਾਰ"),
 "pay": ("Money movement", 35, r"safe account|verification account|rbi account|transfer|\bupi\b|rtgs|neft|deposit|clearance|gift card|refundable|rupaye|paise|पैसे|ਪੈਸੇ"),
}
SAFE = r"(never|na|not) (share|karein)|kabhi otp|branch visit|no payment|call back|official (number|website)"
THRESHOLD = 70

def calc(text: str) -> dict:
    n, m, s = {}, {}, 0.0
    for k, (_, w, rx) in SIG.items():
        hits = [x.group(0).lower() for x in re.finditer(rx, text, re.I)]
        n[k], m[k] = len(hits), list(dict.fromkeys(hits))
        s += w * (1 - math.exp(-0.8 * len(hits)))
    safe = len(list(re.finditer(SAFE, text, re.I)))
    if sum(1 for v in n.values() if v) >= 3: s += 12
    if n["pay"] and (n["auth"] or n["thr"]): s += 10
    s -= 14 * min(safe, 3)
    return {"n": n, "m": m, "safe": safe, "score": max(0, min(100, math.floor(s + 0.5)))}
