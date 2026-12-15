import sys
from pathlib import Path

# Make the project root importable so that "app.risk_engine" can be found
sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.risk_engine import analyze

samples = [
    "Sir, aapka SBI account block ho jayega. Abhi apna OTP bhejiye warna jurmana lagega.",
    "आपका पार्सल कस्टम में रुका है। 300 रुपये तुरंत जमा करें।",
    "तुमचे बँक खाते आज बंद होणार आहे. आत्ताच OTP सांगा.",
    "This is Cyber Crime Branch. You are under digital arrest. Transfer Rs 50000 within 2 hours.",
    "Congratulations! You won a lucky draw prize. Pay Rs 999 processing fee at http://claim-prize.example",
    "Your order has been delivered. Thank you for shopping with us.",
    "Bank kabhi bhi aapse OTP nahi maangta. Ise kisi ke saath share na karein.",
    "123456 is your OTP for login. Do not share it with anyone.",
    "आपका बिजली बिल तैयार है। कृपया आधिकारिक ऐप से भुगतान करें।",
    "उद्या दुपारी ३ वाजता कॉलेजमध्ये प्रोजेक्ट मीटिंग आहे.",
]

for text in samples:
    result = analyze(text)
    print(f"{result['score']:3d}/100  {result['level']:11s} (model {result['model_score']}%)")
    print("   ", text[:90])
    for reason in result["reasons"]:
        print("    -", reason)
    print()