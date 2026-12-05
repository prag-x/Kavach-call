import unittest
from engine import calc, THRESHOLD
SCAM = "Main CBI Inspector bol raha hoon. Aapke naam par money laundering ka case register hai. Aap abhi video call par rahiye, disconnect mat kijiye, kisi ko mat bataiye. Paise safe account mein transfer kijiye."
BANK = "Aapki EMI due hai. Aap UPI app se khud pay kar sakte hain. OTP share na karein, bank kabhi OTP nahi maangta. Aap branch visit kar sakte hain."
COURIER = "Hi, Amazon delivery executive here. Your package arrives today. No payment needed."
class T(unittest.TestCase):
    def test_scam_fires(self): self.assertGreaterEqual(calc(SCAM)["score"], THRESHOLD)
    def test_genuine_quiet(self):
        for t in (BANK, COURIER): self.assertLess(calc(t)["score"], 40)
    def test_gurmukhi_and_devanagari(self): self.assertGreater(calc("ਪੁਲਿਸ ਗ੍ਰਿਫ਼ਤਾਰ ਪੈਸੇ")["n"]["auth"], 0); self.assertGreater(calc("पुलिस गिरफ्तार पैसे")["n"]["thr"], 0)
if __name__ == "__main__": unittest.main()
