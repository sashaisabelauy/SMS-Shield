import pickle
import re
from urllib.parse import urlparse

import streamlit as st

# -----------------------------
# Load the trained ML artifacts
# -----------------------------
with open("logistic_regression_model_weighted.pkl", "rb") as file:
    model = pickle.load(file)

with open("tfidf_vectorizer.pkl", "rb") as file:
    tfidf = pickle.load(file)


# -----------------------------
# Rule-based message indicators
# -----------------------------
URGENCY_TERMS = [
    "urgent", "immediately", "act now", "limited time", "expires today",
    "final warning", "asap", "within 24 hours", "claim now"
]

SENSITIVE_INFO_TERMS = [
    "password", "pin", "otp", "one-time password", "verification code",
    "bank account", "credit card", "account details", "login details"
]

REWARD_TERMS = [
    "you have won", "winner", "won a", "prize", "free gift",
    "claim your reward", "congratulations"
]


def detect_indicators(message):
    """Return potential warning indicators found in the SMS text."""
    text = message.lower()
    indicators = []

    # Detect URLs using a simple pattern.
    url_pattern = r"(https?://\S+|www\.\S+)"
    if re.search(url_pattern, text):
        indicators.append(
            ("Link present", "The message contains a web link. Check the destination before opening it.")
        )

    found_urgency = [term for term in URGENCY_TERMS if term in text]
    if found_urgency:
        indicators.append(
            ("Urgency-related wording", "The message uses time pressure or urgent language.")
        )

    found_sensitive = [term for term in SENSITIVE_INFO_TERMS if term in text]
    if found_sensitive:
        indicators.append(
            ("Sensitive-information wording", "The message refers to credentials, verification codes, or financial information.")
        )

    found_reward = [term for term in REWARD_TERMS if term in text]
    if found_reward:
        indicators.append(
            ("Reward or prize wording", "The message refers to a prize, reward, or unexpected benefit.")
        )

    return indicators


def screening_profile(prediction, spam_probability, indicator_count):
    """
    Transparent, rule-based screening profile for the prototype.
    This profile is a heuristic and is not a validated security rating.
    """
    if spam_probability >= 0.80 or (prediction == "spam" and indicator_count >= 2):
        return "High screening concern", (
            "The model indicates a strong spam likelihood or the message contains "
            "multiple warning indicators. Review carefully before responding or opening links."
        )
    if prediction == "spam" or spam_probability >= 0.50 or indicator_count >= 1:
        return "Elevated screening concern", (
            "The model prediction or message indicators suggest caution. "
            "Verify the sender and message context independently."
        )
    return "Lower screening concern", (
        "The model did not identify a strong spam likelihood and no listed indicators "
        "were detected. This does not guarantee that the message is safe."
    )


# -----------------------------
# Page configuration and design
# -----------------------------
st.set_page_config(
    page_title="SMS Shield | SMS Screening",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #101827 0%, #172337 55%, #101827 100%);
        color: #F3F6FA;
    }
    .block-container {
        max-width: 1120px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }
    .brand-title {
        font-size: 2.65rem;
        font-weight: 750;
        letter-spacing: -0.04em;
        color: #F7FAFC;
        margin-bottom: 0.1rem;
    }
    .brand-subtitle {
        font-size: 1.05rem;
        color: #B8C6D9;
        margin-bottom: 1.4rem;
    }
    .section-heading {
        font-size: 1.2rem;
        font-weight: 650;
        color: #EAF0F8;
        margin: 0.25rem 0 0.7rem 0;
    }
    .panel {
        background: rgba(255,255,255,0.045);
        border: 1px solid rgba(190,210,235,0.15);
        border-radius: 16px;
        padding: 1.15rem 1.25rem;
        margin-bottom: 0.8rem;
    }
    .muted {
        color: #AAB9CD;
        font-size: 0.91rem;
    }
    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.045);
        border: 1px solid rgba(190,210,235,0.15);
        padding: 0.85rem 1rem;
        border-radius: 13px;
    }
    div.stButton > button[kind="primary"] {
        background: #2563EB;
        border: 1px solid #3B82F6;
        border-radius: 10px;
        padding: 0.55rem 1.2rem;
        font-weight: 600;
    }
    div.stButton > button[kind="primary"]:hover {
        background: #1D4ED8;
        border-color: #60A5FA;
    }
    div[data-baseweb="textarea"] textarea {
        background: #111B2A;
        color: #F3F6FA;
        border-radius: 12px;
        border-color: #34445B;
    }
    hr {
        border-color: rgba(190,210,235,0.15);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Header
header_left, header_right = st.columns([5, 1])
with header_left:
    st.markdown('<div class="brand-title">🛡️ SMS Shield</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="brand-subtitle">Machine-Learning-Based SMS Spam Screening and Risk Profiling</div>',
        unsafe_allow_html=True
    )
with header_right:
    st.markdown(
        '<div style="text-align:right;color:#8FA7C4;font-size:.85rem;padding-top:1rem;">TEXT ANALYSIS</div>',
        unsafe_allow_html=True
    )

st.markdown(
    """
    <div class="panel">
      <div class="section-heading">Message Screening</div>
      <div class="muted">
        Submit an SMS message for classification. The system combines a trained
        Logistic Regression model with transparent text-based warning indicators.
      </div>
    </div>
    """,
    unsafe_allow_html=True
)

sms_text = st.text_area(
    "SMS message",
    placeholder="Paste or type the SMS message to analyze...",
    height=180,
    label_visibility="visible"
)

analyze = st.button("Analyze Message", type="primary", use_container_width=False)

if analyze:
    if not sms_text.strip():
        st.warning("Enter an SMS message before proceeding.")
    else:
        # Model inference
        message_features = tfidf.transform([sms_text])
        prediction = model.predict(message_features)[0]
        probabilities = model.predict_proba(message_features)[0]
        spam_index = list(model.classes_).index("spam")
        spam_probability = float(probabilities[spam_index])

        # Indicator analysis and transparent heuristic profile
        indicators = detect_indicators(sms_text)
        profile, profile_explanation = screening_profile(
            prediction, spam_probability, len(indicators)
        )

        st.markdown("---")
        st.markdown('<div class="section-heading">Analysis Summary</div>', unsafe_allow_html=True)

        result_col, probability_col, profile_col = st.columns(3)

        with result_col:
            st.metric("Model Classification", prediction.upper())
        with probability_col:
            st.metric("Estimated Spam Probability", f"{spam_probability * 100:.2f}%")
        with profile_col:
            st.metric("Screening Profile", profile)

        if prediction == "spam":
            st.error("Classification: SPAM")
        else:
            st.success("Classification: HAM — non-spam")

        st.progress(spam_probability, text="Estimated spam probability")

        st.markdown('<div class="section-heading">Detected Message Indicators</div>', unsafe_allow_html=True)
        if indicators:
            for title, explanation in indicators:
                st.markdown(
                    f"""
                    <div class="panel">
                      <strong>⚠️ {title}</strong><br>
                      <span class="muted">{explanation}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        else:
            st.markdown(
                '<div class="panel"><span class="muted">No indicators from the current rule set were detected.</span></div>',
                unsafe_allow_html=True
            )

        st.markdown('<div class="section-heading">Screening Interpretation</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="panel"><strong>{profile}</strong><br><span class="muted">{profile_explanation}</span></div>',
            unsafe_allow_html=True
        )

        with st.expander("How this result is produced"):
            st.write(
                "The classification is generated by the trained Logistic Regression model "
                "using TF-IDF text features. The indicator section checks for selected "
                "patterns such as links, urgency wording, sensitive-information wording, "
                "and reward-related wording."
            )
            st.write(
                "The screening profile is a transparent heuristic based on the model's "
                "estimated spam probability, predicted class, and number of detected "
                "indicators. It is not a separately trained risk model or a validated "
                "security score."
            )

        st.warning(
            "This result is intended to support message review. A detected indicator "
            "does not prove fraud, and a lower screening concern does not guarantee safety."
        )

st.markdown("---")
st.markdown(
    '<div class="muted" style="text-align:center;">SMS Shield · SMS Message Screening</div>',
    unsafe_allow_html=True
)
