import random
from pathlib import Path

import pandas as pd

# Fixed seed so the generated file is the same every time
random.seed(42)

ROOT = Path(__file__).resolve().parent.parent

BANKS = ["SBI", "HDFC", "ICICI", "Axis", "PNB", "Bank of Baroda"]
FEES = ["199", "299", "499", "999", "1,500", "5,000", "25,000"]
DAYS = ["28", "56", "84"]
LINKS = [
    "http://bank-verify-xxxx.example",
    "http://kyc-update-xxxx.example",
    "http://claim-reward-xxxx.example",
    "http://pay-fee-xxxx.example",
]

# Per language: problems, asks, urgency lines, scam stories, safe messages, prize amounts.
# Placeholders: {bank} {amt} {fee} {link} {otp} {days}
DATA = {
    "English": {
        "amounts": ["5 lakh", "10 lakh", "25 lakh"],
        "problems": [
            "Your {bank} account will be blocked today.",
            "Your KYC has expired.",
            "Your SIM will be deactivated tonight.",
            "A parcel in your name is held at customs.",
            "Your electricity connection will be cut tonight.",
            "Unusual activity was found on your account.",
            "Your UPI account is on hold for review.",
            "Congratulations! You have won a prize of Rs {amt}.",
        ],
        "asks": [
            "Share your OTP now.",
            "Enter your UPI PIN to verify.",
            "Pay a fee of Rs {fee} to continue.",
            "Send your card details on WhatsApp.",
            "Click {link} to update your details.",
            "Scan the QR code to receive your refund.",
            "Call this number immediately.",
            "Tell us your personal details over the phone.",
        ],
        "urgency": [
            "Act now.",
            "Otherwise your account will be closed permanently.",
            "Do it today.",
            "Only 2 hours left.",
        ],
        "stories": [
            "I am calling from the hospital. Your father has had an accident. Send Rs {fee} now, I will explain later.",
            "Hi mom, this is my new number. My phone broke. Can you send Rs {fee} to this account?",
            "Earn Rs {amt} by liking videos on our app. Pay Rs {fee} first to start.",
            "Your loan is approved. Pay Rs {fee} as processing charges first to activate it.",
            "Your Aadhaar check is pending. Tell us your personal details and date of birth over the phone to complete it.",
            "This is the cyber crime department. An illegal parcel was found in your name. Transfer Rs {fee} immediately to avoid arrest.",
        ],
        "safe": [
            "Rs {fee} was debited from your account. If this was not you, contact the official bank helpline.",
            "Your OTP is {otp}. Do not share it with anyone.",
            "The bank never asks for your OTP or PIN over the phone. Do not tell it to anyone.",
            "Your order has shipped and will arrive by Friday. Open the official app to track it.",
            "Your electricity bill of Rs {fee} is due tomorrow. Please pay in the official app.",
            "Your KYC update is complete. No further action is needed.",
            "The project meeting is at 10 AM tomorrow at college. Please be on time.",
            "Your recharge was successful. Your plan is valid for {days} days.",
            "Rs {fee} was credited to your account. Check the balance in the official app.",
            "Your credit card bill is Rs {fee}. Please pay in the official app before the due date.",
            "You can check your KYC status and account information in the bank app.",
            "To keep your bank account safe, never give your details to an unknown caller.",
        ],
    },
    "Hinglish": {
        "amounts": ["5 lakh", "10 lakh", "25 lakh"],
        "problems": [
            "Aapka {bank} account aaj band ho jayega.",
            "Aapka KYC update pending hai.",
            "Aapki SIM aaj raat deactivate ho jayegi.",
            "Aapka parcel customs mein ruka hua hai.",
            "Aapka bijli connection aaj raat kat jayega.",
            "Aapke account mein suspicious activity mili hai.",
            "Aapka UPI account jaanch ke liye roka gaya hai.",
            "Badhai ho! Aapne {amt} rupaye ka inaam jeeta hai.",
        ],
        "asks": [
            "Abhi apna OTP bataiye.",
            "Verify karne ke liye apna UPI PIN enter karein.",
            "Aage badhne ke liye {fee} rupaye fee jama karein.",
            "Apne card ki details WhatsApp par bhejein.",
            "Details update karne ke liye {link} par click karein.",
            "Refund pane ke liye QR code scan karein.",
            "Turant is number par call karein.",
            "Apni personal jaankari phone par bataiye.",
        ],
        "urgency": [
            "Turant karein.",
            "Warna account hamesha ke liye band ho jayega.",
            "Aaj hi karein.",
            "Sirf 2 ghante bache hain.",
        ],
        "stories": [
            "Main hospital se bol raha hoon. Aapke papa ka accident ho gaya hai. Abhi {fee} rupaye bhejiye, baaki baad mein bataunga.",
            "Mummy, ye mera naya number hai. Mera phone toot gaya hai. Kya aap is account mein {fee} rupaye bhej sakti hain?",
            "Hamare app par roz video like karke {amt} rupaye kamaiye. Shuru karne ke liye pehle {fee} rupaye jama karein.",
            "Aapka loan approve ho gaya hai. Loan activate karne ke liye pehle {fee} rupaye processing charges jama karein.",
            "Aapka Aadhaar check baaki hai. Poora karne ke liye apni personal details aur birth date phone par bataiye.",
            "Main cyber crime department se bol raha hoon. Aapke naam par illegal parcel mila hai. Giraftari se bachne ke liye turant {fee} rupaye transfer karein.",
        ],
        "safe": [
            "Aapke account se Rs {fee} debit hue hain. Agar ye transaction aapne nahi kiya, to bank ki official helpline par sampark karein.",
            "Aapka OTP {otp} hai. Ise kisi ke saath share na karein.",
            "Bank kabhi bhi phone par aapka OTP ya PIN nahi maangta. Ise kisi ko na batayein.",
            "Aapka order ship ho gaya hai aur Friday tak pahunch jayega. Track karne ke liye official app kholein.",
            "Aapka bijli bill Rs {fee} hai aur last date kal hai. Kripya official app se pay karein.",
            "Aapka KYC update successfully complete ho gaya hai. Koi aur action zaroori nahi hai.",
            "Kal subah 10 baje college mein project meeting hai, please time par aana.",
            "Aapka recharge successful raha. Aapka plan {days} din ke liye valid hai.",
            "Aapke account mein Rs {fee} credit hue hain. Balance official app mein dekhein.",
            "Aapka credit card bill Rs {fee} hai. Last date se pehle official app se pay karein.",
            "Aap bank app mein jaakar apna KYC status aur account ki details check kar sakte hain.",
            "Apne bank account ki suraksha ke liye kisi anjaan caller ko apni details na dein.",
        ],
    },
    "Hindi": {
        "amounts": ["5 लाख", "10 लाख", "25 लाख"],
        "problems": [
            "आपका {bank} खाता आज बंद हो जाएगा।",
            "आपका केवाईसी अपडेट बाकी है।",
            "आपका सिम आज रात बंद हो जाएगा।",
            "आपका पार्सल कस्टम में रुका हुआ है।",
            "आपका बिजली कनेक्शन आज रात कट जाएगा।",
            "आपके खाते में संदिग्ध गतिविधि मिली है।",
            "आपका यूपीआई खाता जाँच के लिए रोका गया है।",
            "बधाई हो! आपने {amt} रुपये का इनाम जीता है।",
        ],
        "asks": [
            "अभी अपना OTP बताइए।",
            "सत्यापन के लिए अपना UPI PIN दर्ज करें।",
            "आगे बढ़ने के लिए {fee} रुपये शुल्क जमा करें।",
            "अपने कार्ड की जानकारी व्हाट्सऐप पर भेजें।",
            "अपनी जानकारी अपडेट करने के लिए {link} पर क्लिक करें।",
            "रिफंड पाने के लिए क्यूआर कोड स्कैन करें।",
            "तुरंत इस नंबर पर कॉल करें।",
            "अपनी निजी जानकारी फोन पर बताएं।",
        ],
        "urgency": [
            "तुरंत करें।",
            "वरना खाता हमेशा के लिए बंद हो जाएगा।",
            "आज ही करें।",
            "सिर्फ 2 घंटे बचे हैं।",
        ],
        "stories": [
            "मैं अस्पताल से बोल रहा हूँ। आपके पापा का एक्सीडेंट हो गया है। अभी {fee} रुपये भेजिए, बाकी बाद में बताता हूँ।",
            "माँ, यह मेरा नया नंबर है। मेरा फोन टूट गया है। क्या आप इस खाते में {fee} रुपये भेज सकती हैं?",
            "हमारे ऐप पर रोज़ वीडियो लाइक करके {amt} रुपये कमाएं। शुरू करने के लिए पहले {fee} रुपये जमा करें।",
            "आपका लोन मंज़ूर हो गया है। लोन चालू करने के लिए पहले {fee} रुपये प्रोसेसिंग शुल्क जमा करें।",
            "आपकी आधार जाँच बाकी है। पूरा करने के लिए अपनी निजी जानकारी और जन्मतिथि फोन पर बताएं।",
            "मैं साइबर क्राइम विभाग से बोल रहा हूँ। आपके नाम पर गैर-कानूनी पार्सल मिला है। गिरफ्तारी से बचने के लिए तुरंत {fee} रुपये ट्रांसफर करें।",
        ],
        "safe": [
            "आपके खाते से {fee} रुपये डेबिट हुए हैं। यह लेनदेन आपने नहीं किया तो बैंक की आधिकारिक हेल्पलाइन पर संपर्क करें।",
            "आपका OTP {otp} है। इसे किसी के साथ साझा न करें।",
            "बैंक कभी भी फोन पर आपका OTP या पिन नहीं मांगता। इसे किसी को न बताएं।",
            "आपका ऑर्डर भेज दिया गया है और शुक्रवार तक पहुँच जाएगा। ट्रैक करने के लिए आधिकारिक ऐप खोलें।",
            "आपका बिजली बिल {fee} रुपये है और अंतिम तिथि कल है। कृपया आधिकारिक ऐप पर भुगतान करें।",
            "आपका केवाईसी अपडेट सफलतापूर्वक पूरा हो गया है। कोई और कार्रवाई ज़रूरी नहीं है।",
            "कल सुबह 10 बजे कॉलेज में प्रोजेक्ट मीटिंग है, कृपया समय पर आइए।",
            "आपका रिचार्ज सफल रहा। आपका प्लान {days} दिन के लिए वैध है।",
            "आपके खाते में {fee} रुपये जमा हुए हैं। शेष राशि आधिकारिक ऐप में देखें।",
            "आपका क्रेडिट कार्ड बिल {fee} रुपये है। अंतिम तिथि से पहले आधिकारिक ऐप से भुगतान करें।",
            "आप बैंक ऐप में अपनी केवाईसी स्थिति और खाते की जानकारी देख सकते हैं।",
            "अपने बैंक खाते की सुरक्षा के लिए किसी अनजान कॉलर को अपनी जानकारी न दें।",
        ],
    },
    "Marathi": {
        "amounts": ["5 लाख", "10 लाख", "25 लाख"],
        "problems": [
            "तुमचे {bank} बँक खाते आज बंद होणार आहे.",
            "तुमचे केवायसी अपडेट बाकी आहे.",
            "तुमचे सिम आज रात्री बंद केले जाईल.",
            "तुमचे पार्सल कस्टममध्ये थांबवले आहे.",
            "तुमचे वीज कनेक्शन आज रात्री कापले जाईल.",
            "तुमच्या खात्यात संशयास्पद व्यवहार आढळले आहेत.",
            "तुमचे युपीआय खाते तपासणीसाठी थांबवले आहे.",
            "अभिनंदन! तुम्ही {amt} रुपयांचे बक्षीस जिंकले आहे.",
        ],
        "asks": [
            "आत्ताच तुमचा OTP सांगा.",
            "पडताळणीसाठी तुमचा UPI PIN टाका.",
            "पुढे जाण्यासाठी {fee} रुपये शुल्क भरा.",
            "तुमच्या कार्डचे तपशील व्हॉट्सॲपवर पाठवा.",
            "माहिती अपडेट करण्यासाठी {link} वर क्लिक करा.",
            "परतावा मिळवण्यासाठी क्यूआर कोड स्कॅन करा.",
            "त्वरित या नंबरवर कॉल करा.",
            "तुमची वैयक्तिक माहिती फोनवर सांगा.",
        ],
        "urgency": [
            "त्वरित करा.",
            "अन्यथा खाते कायमचे बंद होईल.",
            "आजच करा.",
            "फक्त 2 तास शिल्लक आहेत.",
        ],
        "stories": [
            "मी रुग्णालयातून बोलतोय. तुमच्या वडिलांचा अपघात झाला आहे. आत्ताच {fee} रुपये पाठवा, बाकी नंतर सांगतो.",
            "आई, हा माझा नवीन नंबर आहे. माझा फोन तुटला आहे. या खात्यावर {fee} रुपये पाठवू शकतेस का?",
            "आमच्या ॲपवर रोज व्हिडिओ लाईक करून {amt} रुपये कमवा. सुरू करण्यासाठी आधी {fee} रुपये भरा.",
            "तुमचे कर्ज मंजूर झाले आहे. कर्ज सुरू करण्यासाठी आधी {fee} रुपये प्रक्रिया शुल्क भरा.",
            "तुमची आधार तपासणी बाकी आहे. पूर्ण करण्यासाठी तुमची निजी माहिती आणि जन्मतारीख फोनवर सांगा.",
            "मी सायबर क्राइम विभागातून बोलतोय. तुमच्या नावावर बेकायदेशीर पार्सल सापडले आहे. अटक टाळण्यासाठी त्वरित {fee} रुपये ट्रान्सफर करा.",
        ],
        "safe": [
            "तुमच्या खात्यातून {fee} रुपये डेबिट झाले आहेत. हा व्यवहार तुम्ही केला नसेल तर बँकेच्या अधिकृत हेल्पलाइनवर संपर्क साधा.",
            "तुमचा OTP {otp} आहे. हा कोणालाही सांगू नका.",
            "बँक कधीही फोनवर तुमचा OTP किंवा पिन विचारत नाही. तो कोणालाही सांगू नका.",
            "तुमची ऑर्डर पाठवली आहे आणि शुक्रवारपर्यंत पोहोचेल. ट्रॅक करण्यासाठी अधिकृत ॲप उघडा.",
            "तुमचे वीज बिल {fee} रुपये आहे आणि शेवटची तारीख उद्या आहे. कृपया अधिकृत ॲपवर भरणा करा.",
            "तुमचे केवायसी अपडेट यशस्वीरित्या पूर्ण झाले आहे. आणखी कोणतीही कृती आवश्यक नाही.",
            "उद्या सकाळी १० वाजता कॉलेजमध्ये प्रोजेक्ट मीटिंग आहे, कृपया वेळेवर या.",
            "तुमचा रिचार्ज यशस्वी झाला. तुमचा प्लॅन {days} दिवसांसाठी वैध आहे.",
            "तुमच्या खात्यात {fee} रुपये जमा झाले आहेत. शिल्लक रक्कम अधिकृत ॲपमध्ये पाहा.",
            "तुमचे क्रेडिट कार्ड बिल {fee} रुपये आहे. शेवटच्या तारखेपूर्वी अधिकृत ॲपवरून भरणा करा.",
            "तुम्ही बँक ॲपमध्ये जाऊन तुमची केवायसी स्थिती आणि खात्याची माहिती पाहू शकता.",
            "तुमच्या बँक खात्याच्या सुरक्षेसाठी अनोळखी कॉलरला तुमची माहिती देऊ नका.",
        ],
    },
}


def fill(template, amounts):
    # Replace the placeholders with random values
    return template.format(
        bank=random.choice(BANKS),
        amt=random.choice(amounts),
        fee=random.choice(FEES),
        link=random.choice(LINKS),
        otp=str(random.randint(100000, 999999)),
        days=random.choice(DAYS),
    )


rows = []
for language, d in DATA.items():
    scams, safes = set(), set()

    # Scam messages: a problem + an ask + (sometimes) an urgency line
    for _ in range(300):
        text = random.choice(d["problems"]) + " " + random.choice(d["asks"])
        if random.random() < 0.6:
            text += " " + random.choice(d["urgency"])
        scams.add(fill(text, d["amounts"]))
        if len(scams) >= 40:
            break

    # Scam stories that have no obvious keywords, a few variants each
    for story in d["stories"]:
        for _ in range(3):
            scams.add(fill(story, d["amounts"]))

    # Safe messages, a few variants each
    for template in d["safe"]:
        for _ in range(6):
            safes.add(fill(template, d["amounts"]))

    # Keep scam and safe counts equal, so a language is never linked to scams
    n = min(len(scams), len(safes))
    for text in random.sample(sorted(scams), n):
        rows.append({"text": text, "label": "spam", "language": language, "source": "synthetic"})
    for text in random.sample(sorted(safes), n):
        rows.append({"text": text, "label": "ham", "language": language, "source": "synthetic"})

out = pd.DataFrame(rows)
out.to_csv(ROOT / "data" / "synthetic.csv", index=False, encoding="utf-8")

print("Saved", len(out), "rows to data/synthetic.csv")
print(out.groupby(["language", "label"]).size())