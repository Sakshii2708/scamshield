import re
from pathlib import Path

import joblib

# Location of the trained model (project_root/models/scam_model.joblib)
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "scam_model.joblib"

# Each rule has: name, reason shown to the user, weight (risk points) and regex patterns.
# Patterns cover English, Hinglish (Hindi in Roman letters), Hindi and Marathi.
# Note: \b is only used for Latin words, because it does not work well with Devanagari.
RULES = [
        {
        "name": "otp_request",
        "reason": "Asks you to enter or tell your UPI PIN",
        "weight": 40,
        "patterns": [
            r"(upi\s*)?pin\s+(enter|dalo|daalo|likho|type|batao|bataiye|batayein|bhejo)",
            r"(enter|type|put)\s+(your\s+)?(upi\s*)?pin",
            r"(upi\s*)?(pin|पिन)\s*(बताएं|बताइए|बताओ|डालें|दर्ज|सांगा|टाका)",
        ],
    },
    {
        "name": "qr_scan",
        "reason": "Asks you to scan a QR code to receive money",
        "weight": 25,
        "patterns": [
            r"scan\s+(the\s+|this\s+|a\s+)?qr|qr\s*(code)?\s*scan",
            r"क्यूआर|QR\s*कोड\s*स्कैन",
        ],
    },
    {
        "name": "payment_request",
        "reason": "Asks you to pay a charge or fee in advance",
        "weight": 25,
        "patterns": [
            r"(security|processing|activation|insurance|gst)\s+(charges?|fees?|amount)",
            r"charges?\s+(transfer|jama|bharo|bhar|pay)",
        ],
    },
        {
        "name": "otp_request",
        "reason": "Asks you to read out a code or number sent to your phone",
        "weight": 35,
        "patterns": [
            r"(read out|read|tell|say|give)\s+[^.?!]{0,25}(\d+[\s-]?digit|code|number)[^.?!]{0,30}(sent|received|got)",
            r"(jo|jo abhi)\s+(aaya|aaye|bheja|bheje)[^.?!]{0,20}(bata|batao|bolo|sunao)",
        ],
    },
    {
        "name": "family_emergency",
        "reason": "Pretends to be a family member or an emergency to get money",
        "weight": 25,
        "patterns": [
            r"new number|number change|my phone (broke|is broken|got lost)|phone (broke|broken|lost)",
            r"accident (ho|hua)|hospital se bol|in hospital|emergency (hai|mein)",
            r"नया नंबर|फोन खराब|अपघात|हॉस्पिटल",
        ],
    },
    {
        "name": "sensitive_info_request",
        "reason": "Asks for your card, bank or Aadhaar details",
        "weight": 30,
        "patterns": [
            r"\b(send|share|give|tell|provide|whatsapp|bhej\w*|bata\w*|dijiye|dein|do)\b\s+[^.?!]{0,30}\b(card|bank|account|aadhaar|aadhar|pan)\s+(details|detail|number|info)",
            r"\b(card|bank|account|aadhaar|aadhar|pan)\s+(details|detail|number|info)\b[^.?!]{0,25}\b(bhej\w*|bata\w*|send|share|whatsapp|do|dein)\b",
            r"(आधार|वैयक्तिक|व्यक्तिगत|निजी)[^।\.]{0,25}(माहिती|जानकारी|तपशील)[^।\.]{0,25}(सांगा|बताएं|बताइए|बताओ|पाठवा|भेजें|भेजिए)"
        ],
    },
    {
        "name": "money_request",
        "reason": "Asks you to send money",
        "weight": 20,
        "patterns": [
            r"(paisa|paise|money)\s+(bhejo|bhej do|bhej dijiye|send|transfer)|send\s+(me\s+)?(some\s+)?money",
            r"पैसे\s*(भेज|ट्रांसफर)|पैसे\s*पाठवा",
        ], 
    },

    {
        "name": "otp_request",
        "reason": "Asks you to share an OTP, PIN or CVV",
        "weight": 35,
        "patterns": [
            r"(share|send|give|tell|provide|enter|confirm)\s+(me\s+|us\s+)?(your\s+|the\s+|ur\s+)?(otp|pin|cvv|password)",
            r"(otp|pin|cvv)\s+(bhej|bata|share\s+kar|dijiye|do\b|verify|send)",
            r"(otp|ओटीपी|पिन|cvv)\s*(बता|भेज|शेयर|दीजिए|दें|सांगा|टाका|पाठवा|द्या)",
        ],
    },
    {
        "name": "urgency",
        "reason": "Creates urgency to make you act without thinking",
        "weight": 15,
        "patterns": [
            r"immediately|urgent|right now|asap|within\s+\d+\s*(hours?|hrs?|minutes?|mins?)|before midnight|tonight|expires? today|today itself|last chance|final warning",
            r"turant|jaldi|aaj raat|aaj hi|abhi\s+(apna|is|ye|turant|verify|call|click)|\d+\s*ghante|ghante mein|warna",
            r"तुरंत|जल्दी|आज ही|आज रात|अभी|घंटे|वरना",
            r"त्वरित|लगेच|आत्ताच|आजच|आज रात्री|तासांत|अन्यथा",
        ],
    },
    {
        "name": "threat",
        "reason": "Threatens to block your account, cut service or take legal action",
        "weight": 20,
        "patterns": [
            r"block(ed)?|suspend(ed)?|deactivat|disconnect|arrest|warrant|legal action|penalty|will be cut|permanently|freeze|frozen|jurmana",
            r"block ho|band ho|kat jayega|kat jaayega|giraftar",
            r"बंद हो|बंद किया|बंद कर|ब्लॉक|गिरफ्तार|वारंट|जुर्माना|कट जाएगा|कनेक्शन कट",
            r"अटक|वॉरंट|दंड|कापले जाईल|कापला जाईल",
        ],
    },
    {
        "name": "fake_authority",
        "reason": "Claims to be police, CBI, customs or another authority",
        "weight": 15,
        "patterns": [
            r"\bcbi\b|police|cyber\s*crime|customs|income\s*tax|narcotics|digital arrest|\brbi\b",
            r"सीबीआई|पुलिस|कस्टम|साइबर क्राइम|आयकर|नारकोटिक्स|डिजिटल अरेस्ट",
            r"सीबीआय|पोलीस|सायबर|नार्कोटिक्स",
        ],
    },
    {
        "name": "payment_request",
        "reason": "Asks you to pay or transfer money or a fee",
        "weight": 20,
        "patterns": [
            r"(pay|transfer|deposit|send)\s+(rs\.?|₹|inr)?\s*\d[\d,]*",
            r"processing fee|registration fee|security deposit|refundable deposit|delivery fee|customs fee|clearance fee|handling fee|pay a (small )?fee",
            r"fee\s+(bhar|jama)|deposit\s+jama|jama\s+kar|paisa\s+(bhej|transfer)|payment\s+(karein|transfer|kijiye)",
            r"(शुल्क|फीस|रुपये|राशि)[^।\.]{0,25}(जमा|ट्रांसफर|भेज)|जमा करें|ट्रांसफर करें",
            r"(शुल्क|फी|रक्कम|रुपये)[^।\.]{0,25}(भरा|जमा|पाठवा)|जमा करा",
        ],
    },
    {
        "name": "prize_lottery",
        "reason": "Promises a prize, lottery or reward",
        "weight": 20,
        "patterns": [
            r"lucky draw|lottery|you (have )?won|you('ve| have) been selected|prize|\bkbc\b|jackpot|reward points|claim your",
            r"jeete hain|jeet gaye|inaam",
            r"लकी ड्रॉ|लॉटरी|इनाम|जीते हैं|जीता है|केबीसी",
            r"बक्षीस|जिंकला|जिंकले|लॉटरी लागली",
        ],
    },
    {
        "name": "kyc_pressure",
        "reason": "Pushes you to update KYC, PAN or Aadhaar",
        "weight": 15,
        "patterns": [
            r"(update|complete|verify|link)\s+(your\s+)?(kyc|pan|aadhaar|aadhar)",
            r"(kyc|pan|aadhaar)\s+(update|complete|verify)\s+(kar|karo|karein|kijiye|kara)",
            r"kyc\s+(expire|pending|suspend)|pan card update nahi|update nahi hua",
            r"(केवायसी|kyc|पैन)\s*(अपडेट|पूरा|वेरिफाई)\s*(करें|करो|कीजिए|करा|करण्यासाठी)",
        ],
    },
    {
        "name": "suspicious_link",
        "reason": "Contains a link you are asked to click",
        "weight": 10,
        "patterns": [
            r"https?://|www\.|bit\.ly|tinyurl|goo\.gl|\.xyz\b|\.top\b|\.example\b",
            r"click\s+(here|the link|this link)|link par click|is link par",
            r"लिंक पर|लिंकवर|या लिंक",
        ],
    },
]

# Phrases that show the message is a safety warning (for example "never share your OTP")
WARNING_PATTERNS = [
    r"do not share|don'?t share|never share|never asks?|will never ask|beware|stay alert|be careful",
     r"share na karein|na karein|mat batao|mat bataiye|mat dein|mat do\b|na dein|unknown caller|kabhi (bhi )?(aapse )?(otp )?nahi (maangta|poochta|mangta)|savdhan",
    r"साझा न करें|साझा ना करें|न बताएं|ना बताएं|नहीं मांगता|कभी भी[^।]{0,40}नहीं|सावधान|सतर्क",
    r"सांगू नका|शेअर करू नका|विचारत नाही|मागत नाही|सावध रहा|सतर्क रहा",
]
# Wording that points to official channels (used to reduce false alarms)
OFFICIAL_PATTERNS = [
    r"official (app|website|helpline|portal)|authori[sz]ed",
    r"आधिकारिक|अधिकृत",
]
_model = None


def _get_model():
    # Load the model only once and reuse it
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return _model


def _matches(patterns, text):
    return any(re.search(p, text, re.IGNORECASE) for p in patterns)


def analyze(text):
    """Return the final risk score (0-100), risk level and the reasons for a message."""
    model = _get_model()
    spam_index = list(model.classes_).index("spam")
    model_score = float(model.predict_proba([text])[0][spam_index]) * 100

    # A safety warning must not be treated as an OTP request
    is_warning = _matches(WARNING_PATTERNS, text)

    reasons = []
    matched = set()
    points = 0
    for rule in RULES:
        if is_warning and rule["name"] == "otp_request":
            continue
        if rule["name"] not in matched and _matches(rule["patterns"], text):
            reasons.append(rule["reason"])
            matched.add(rule["name"])
            points += rule["weight"]

    if is_warning:
        # Awareness messages get a lower score
        points = max(0, points - 30)
        reasons.append("Looks like a safety warning, not a scam request")

    # Official-channel wording lowers the score, unless the message
    # also has a link, a payment demand or an OTP request
    pushy = {"otp_request", "payment_request", "money_request", "suspicious_link"}
    if _matches(OFFICIAL_PATTERNS, text) and not (matched & pushy):
        points = max(0, points - 25)
        reasons.append("Points to an official app or helpline")

    # Final score: half of the model score plus the rule points, limited to 0-100
    score = int(round(min(100, max(0, 0.5 * model_score + points))))

    if score >= 70:
        level = "HIGH RISK"
    elif score >= 40:
        level = "MEDIUM RISK"
    else:
        level = "LOW RISK"

    return {
        "score": score,
        "level": level,
        "model_score": round(model_score),
        "reasons": reasons,
    }
def find_highlights(text):
    """Return merged (start, end) spans of text that triggered a red-flag rule."""
    is_warning = _matches(WARNING_PATTERNS, text)
    spans = []
    for rule in RULES:
        if is_warning and rule["name"] == "otp_request":
            continue
        for pattern in rule["patterns"]:
            for m in re.finditer(pattern, text, re.IGNORECASE):
                if m.end() > m.start():
                    spans.append((m.start(), m.end()))

    # Merge overlapping spans
    spans.sort()
    merged = []
    for start, end in spans:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged