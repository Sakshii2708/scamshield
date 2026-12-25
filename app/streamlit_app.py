import html
import sys
from pathlib import Path

import streamlit as st

# Make the app folder importable, then load the risk engine
sys.path.append(str(Path(__file__).resolve().parent))
from risk_engine import analyze, find_highlights

st.set_page_config(page_title="ScamShield", page_icon="🛡️", layout="centered")

# ---------- Logo (inline SVG, no image file needed) ----------
LOGO_SVG = (
    '<svg class="logo" width="84" height="96" viewBox="0 0 96 110" xmlns="http://www.w3.org/2000/svg">'
    '<defs>'
    '<linearGradient id="gOuter" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#4338CA"/><stop offset="1" stop-color="#7C3AED"/>'
    '</linearGradient>'
    '<linearGradient id="gInner" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#6366F1"/><stop offset="1" stop-color="#4F46E5"/>'
    '</linearGradient>'
    '<filter id="softShadow" x="-20%" y="-20%" width="140%" height="150%">'
    '<feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#312E81" flood-opacity="0.35"/>'
    '</filter>'
    '</defs>'
    '<g filter="url(#softShadow)">'
    '<path d="M48 4 L88 18 V52 C88 78 70 98 48 106 C26 98 8 78 8 52 V18 Z" fill="url(#gOuter)"/>'
    '<path d="M48 12 L80 23 V52 C80 73 65 90 48 98 C31 90 16 73 16 52 V23 Z" fill="url(#gInner)"/>'
    '<path d="M48 12 L16 23 V52 C16 73 31 90 48 98 Z" fill="#FFFFFF" opacity="0.12"/>'
    '<path d="M31 54 L44 67 L67 40" fill="none" stroke="#FFFFFF" stroke-width="8" '
    'stroke-linecap="round" stroke-linejoin="round"/>'
    '</g></svg>'
)

# ---------- Styling ----------
CSS = """
<style>
.block-container {max-width: 820px; padding-top: 2rem; padding-bottom: 3rem;}
#MainMenu, footer {visibility: hidden;}
.hero {text-align: center; padding: 1rem 0 0.6rem 0;}
.hero .logo {display: block; margin: 0 auto 6px auto;}
.hero h1 {font-size: 2.6rem; margin-bottom: 0.2rem; color: #312E81;}
.hero p {color: #475569; font-size: 1.05rem; margin-bottom: 0.8rem;}
.badge {display: inline-block; background: #EEF2FF; color: #4338CA; padding: 4px 12px; border-radius: 999px; font-size: 0.82rem; margin: 2px; font-weight: 600;}
.gauge {width: 170px; height: 170px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto; background: conic-gradient(var(--color) calc(var(--pct) * 1%), #E5E7EB 0);}
.gauge-inner {width: 132px; height: 132px; border-radius: 50%; background: #FFFFFF; display: flex; flex-direction: column; align-items: center; justify-content: center;}
.gauge-score {font-size: 2.4rem; font-weight: 800; line-height: 1; color: var(--color);}
.gauge-label {font-size: 0.85rem; color: #64748B;}
.level {display: inline-block; padding: 4px 14px; border-radius: 999px; color: #FFFFFF; font-weight: 700; font-size: 0.85rem; letter-spacing: 0.04em;}
.summary {color: #334155; margin: 0.6rem 0 0.8rem 0;}
.flag {display: flex; gap: 10px; align-items: center; background: #FEF2F2; border: 1px solid #FECACA; color: #7F1D1D; border-radius: 12px; padding: 8px 12px; margin-bottom: 8px; font-size: 0.95rem;}
.flag.ok {background: #F0FDF4; border-color: #BBF7D0; color: #14532D;}
.hl {background: #FEE2E2; color: #991B1B; padding: 1px 4px; border-radius: 4px; font-weight: 600;}
.msgbox {background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 12px 14px; line-height: 1.8; color: #0F172A;}
.step {text-align: center; padding: 0.4rem;}
.step .num {width: 38px; height: 38px; border-radius: 50%; background: #4F46E5; color: #FFFFFF; display: flex; align-items: center; justify-content: center; margin: 0 auto 8px auto; font-weight: 700;}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ---------- Data used by the interface ----------
LEVELS = {
    "HIGH RISK": ("#DC2626", "Strong signs of a scam. Do not click links, pay money or share any code."),
    "MEDIUM RISK": ("#D97706", "Some warning signs found. Check with the official app or helpline before you act."),
    "LOW RISK": ("#16A34A", "No strong scam signs found. Stay careful and never share your OTP or PIN."),
}

SCAM_EXAMPLES = {
    "Bank block (Hinglish)": "Sir, aapka SBI account block ho jayega. Abhi apna OTP bhejiye warna jurmana lagega.",
    "Parcel fee (Hindi)": "आपका पार्सल कस्टम में रुका है। 300 रुपये तुरंत जमा करें।",
    "Bank closed (Marathi)": "तुमचे बँक खाते आज बंद होणार आहे. आत्ताच OTP सांगा.",
    "Lottery (English)": "Congratulations! You won a lucky draw prize. Pay Rs 999 processing fee at http://claim-prize.example",
}

SAFE_EXAMPLES = {
    "Order update (English)": "Your order has been delivered. Thank you for shopping with us.",
    "OTP warning (Hinglish)": "Bank kabhi bhi aapse OTP nahi maangta. Ise kisi ke saath share na karein.",
    "College meeting (Marathi)": "उद्या दुपारी ३ वाजता कॉलेजमध्ये प्रोजेक्ट मीटिंग आहे.",
}


def load_example(text):
    # Put the chosen example into the text box
    st.session_state["message"] = text


def icon_for(reason):
    # Pick an icon based on the wording of the reason
    r = reason.lower()
    keywords = [
        ("safety warning", "✅"),
        ("official", "✅"),
        ("otp", "🔑"),
        ("pin", "🔑"),
        ("urgency", "⏰"),
        ("threat", "⚠️"),
        ("police", "🚓"),
        ("qr", "📷"),
        ("pay", "💸"),
        ("money", "💸"),
        ("prize", "🎁"),
        ("kyc", "🪪"),
        ("link", "🔗"),
    ]
    for key, icon in keywords:
        if key in r:
            return icon
    return "🚩"


def highlight_html(text, spans):
    # Wrap each suspicious part in a <mark> tag (the text is HTML-escaped first)
    out, pos = "", 0
    for start, end in spans:
        out += html.escape(text[pos:start])
        out += '<mark class="hl">' + html.escape(text[start:end]) + "</mark>"
        pos = end
    out += html.escape(text[pos:])
    return out.replace("\n", "<br>")


def show_result(result, text):
    level = result["level"]
    score = result["score"]
    color, summary = LEVELS[level]

    # Build the reason cards as HTML
    if result["reasons"]:
        cards = ""
        for reason in result["reasons"]:
            good = "safety warning" in reason.lower() or "official" in reason.lower()
            css_class = "flag ok" if good else "flag"
            cards += f'<div class="{css_class}"><span>{icon_for(reason)}</span><span>{reason}</span></div>'
    else:
        cards = '<div class="flag ok"><span>✅</span><span>No red flags were found in this message.</span></div>'

    gauge = (
        f'<div class="gauge" style="--pct:{score}; --color:{color}">'
        f'<div class="gauge-inner"><span class="gauge-score">{score}</span>'
        f'<span class="gauge-label">out of 100</span></div></div>'
    )
    details = (
        f'<span class="level" style="background:{color}">{level}</span>'
        f'<p class="summary">{summary}</p>'
        f'<p><b>Why was this flagged?</b></p>{cards}'
    )

    with st.container(border=True):
        left, right = st.columns([1, 2])
        with left:
            st.markdown(gauge, unsafe_allow_html=True)
        with right:
            st.markdown(details, unsafe_allow_html=True)

    # Show the message with the suspicious parts marked in red
    spans = find_highlights(text)
    if spans:
        st.markdown("**Suspicious parts of your message**")
        st.markdown(
            '<div class="msgbox">' + highlight_html(text, spans) + "</div>",
            unsafe_allow_html=True,
        )

    if level in ("HIGH RISK", "MEDIUM RISK"):
        with st.expander("What should I do now?", expanded=(level == "HIGH RISK")):
            st.markdown(
                "1. Do not click any link, install any app or pay any money.\n"
                "2. Never share your OTP, PIN or CVV, even with someone who says they are from the bank.\n"
                "3. Contact your bank only through its official app or the number on your card.\n"
                "4. Report cyber fraud at **cybercrime.gov.in** or call **1930**."
            )

    with st.expander("Technical details"):
        st.write(f"Machine learning model score: {result['model_score']}%")
        st.write(
            "The final score combines the model score with red-flag rules "
            "(OTP request, urgency, threats, payment demand and more)."
        )


# ---------- Page ----------
st.markdown(
    '<div class="hero">'
    + LOGO_SVG
    + "<h1>ScamShield</h1>"
    "<p>Paste a message or call transcript. Get a scam risk score and the reasons behind it.</p>"
    '<span class="badge">English</span><span class="badge">हिन्दी</span>'
    '<span class="badge">मराठी</span><span class="badge">Hinglish</span></div>',
    unsafe_allow_html=True,
)

tab_check, tab_how = st.tabs(["🔍 Check a message", "ℹ️ How it works"])

with tab_check:
    st.text_area(
        "Paste a message or call transcript",
        key="message",
        height=150,
        placeholder="Example: Your account will be blocked today. Share your OTP now.",
    )

    with st.expander("Try an example"):
        col_scam, col_safe = st.columns(2)
        with col_scam:
            st.caption("Scam examples")
            for label, text in SCAM_EXAMPLES.items():
                st.button(label, key="scam_" + label, on_click=load_example, args=(text,))
        with col_safe:
            st.caption("Safe examples")
            for label, text in SAFE_EXAMPLES.items():
                st.button(label, key="safe_" + label, on_click=load_example, args=(text,))

    if st.button("Analyze message", type="primary"):
        if not st.session_state["message"].strip():
            st.warning("Please paste a message first.")
        else:
            with st.spinner("Analyzing..."):
                result = analyze(st.session_state["message"])
            show_result(result, st.session_state["message"])

with tab_how:
    st.subheader("How ScamShield works")
    c1, c2, c3 = st.columns(3)
    c1.markdown(
        '<div class="step"><div class="num">1</div><b>Read</b><br>'
        "The message is broken into small character patterns, so Hindi, Marathi and Hinglish work too.</div>",
        unsafe_allow_html=True,
    )
    c2.markdown(
        '<div class="step"><div class="num">2</div><b>Score</b><br>'
        "A machine learning model (Linear SVM) estimates how likely the message is a scam.</div>",
        unsafe_allow_html=True,
    )
    c3.markdown(
        '<div class="step"><div class="num">3</div><b>Explain</b><br>'
        "Red-flag rules look for OTP requests, urgency, threats and payment demands, and explain the result.</div>",
        unsafe_allow_html=True,
    )
    st.write("")
    st.info(
        "Trained on a public English SMS dataset plus hand-collected English, Hindi, "
        "Marathi and Hinglish messages, and some template-generated examples."
    )
    st.warning(
        "This is a student project and it can make mistakes. Use your own judgement, "
        "and never share your OTP, PIN or CVV with anyone."
    )

st.caption("Report cyber fraud at cybercrime.gov.in or call 1930.")