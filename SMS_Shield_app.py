import pickle
import re

import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SMS Shield | SMS Screening",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# --------------------------------------------------
# LOAD TRAINED MACHINE LEARNING ARTIFACTS
# --------------------------------------------------

with open("logistic_regression_model_weighted.pkl", "rb") as file:
    model = pickle.load(file)

with open("tfidf_vectorizer.pkl", "rb") as file:
    tfidf = pickle.load(file)


# --------------------------------------------------
# RULE-BASED MESSAGE INDICATORS
# ENGLISH, FILIPINO, AND CEBUANO
# --------------------------------------------------

URGENCY_TERMS = [
    # English
    "urgent", "immediately", "act now", "limited time",
    "limited-time offer", "expires today", "final warning",
    "asap", "within 24 hours", "claim now",
    "account will be blocked", "reactivate now",

    # Filipino
    "kailangan ngayon", "agad na", "kaagad",
    "ma-block ang account", "isususpinde ang account",
    "i-click agad", "i-click ngayon",

    # Cebuano
    "i-click dayon", "ibutang dayon", "karong adlawa",
]

SENSITIVE_INFO_TERMS = [
    # English
    "password", "pin", "otp", "one-time password",
    "verification code", "bank account", "credit card",
    "account details", "login details", "personal details",
    "personal information",

    # Filipino
    "personal na impormasyon", "detalye ng account",
    "impormasyon mo", "impormasyon ninyo",
    "ipadala ang iyong personal details",
    "i-send ang iyong personal details",

    # Cebuano
    "imong account details", "imong personal details",
    "imong impormasyon", "ibutang imong account details",
    "ihatag imong account details",
]

REWARD_TERMS = [
    # English
    "you have won", "winner", "won a", "prize", "free gift",
    "claim your reward", "congratulations", "cash prize",
    "special reward", "free load",

    # Filipino
    "libreng load", "nanalo ka", "nanalo ng",
    "malaking premyo", "libreng regalo",
    "makakuha ng reward", "ma-claim ang reward", "gantimpala",

    # Cebuano
    "nakadaog ka", "nakadaog og", "nakadaog ug",
    "premyo", "daog og cash prize",
]


def detect_indicators(message):
    """
    Detect selected English, Filipino, and Cebuano text-based indicators.

    A detected link is informational and is not counted as a warning
    indicator when determining the screening profile.
    """

    text = message.lower()
    indicators = []

    # URL detection. A link alone is informational, not a warning.
    url_pattern = r"(https?://\S+|www\.\S+)"

    if re.search(url_pattern, text):
        indicators.append(
            (
                "Link present",
                "The message contains a web link. Check the destination "
                "carefully before opening it.",
            )
        )

    found_urgency = [term for term in URGENCY_TERMS if term in text]

    if found_urgency:
        indicators.append(
            (
                "Urgency-related wording",
                "The message uses time pressure or urgent language. "
                "This includes selected English, Filipino, and Cebuano expressions.",
            )
        )

    found_sensitive = [
        term for term in SENSITIVE_INFO_TERMS if term in text
    ]

    if found_sensitive:
        indicators.append(
            (
                "Sensitive-information wording",
                "The message refers to credentials, verification codes, "
                "personal information, or financial information.",
            )
        )

    found_reward = [term for term in REWARD_TERMS if term in text]

    if found_reward:
        indicators.append(
            (
                "Reward or prize wording",
                "The message refers to a prize, reward, free load, "
                "or unexpected benefit.",
            )
        )

    return indicators


# --------------------------------------------------
# SCREENING PROFILE
# --------------------------------------------------

def screening_profile(prediction, spam_probability, warning_indicator_count):
    """
    Generate a heuristic screening profile.

    This profile is not a validated security rating.
    A detected link alone does not increase screening concern.
    """

    if spam_probability >= 0.80 or (
        prediction == "spam" and warning_indicator_count >= 2
    ):
        return (
            "High screening concern",
            "The model indicates a strong spam likelihood or the message "
            "contains multiple warning indicators. Review carefully "
            "before responding or opening links.",
        )

    if (
        prediction == "spam"
        or spam_probability >= 0.50
        or warning_indicator_count >= 1
    ):
        return (
            "Elevated screening concern",
            "The model prediction or message indicators suggest caution. "
            "Verify the sender and message context independently.",
        )

    return (
        "Lower screening concern",
        "The model did not identify a strong spam likelihood and no "
        "warning indicators were detected. This does not guarantee "
        "that the message is safe.",
    )


# --------------------------------------------------
# PREMIUM DASHBOARD DESIGN
# --------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

    :root {
        --bg: #07111f;
        --surface: #0d1b2b;
        --surface-2: #102338;
        --border: rgba(148, 181, 207, 0.16);
        --text: #edf6ff;
        --muted: #91a8bd;
        --cyan: #35d5e8;
        --blue: #4388ff;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 12% 0%, rgba(26, 103, 145, 0.20), transparent 34%),
            radial-gradient(ellipse at 90% 12%, rgba(39, 93, 170, 0.15), transparent 30%),
            linear-gradient(145deg, #07111f 0%, #0a1727 52%, #07111f 100%);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .block-container {
        max-width: 1240px;
        padding-top: 2.1rem;
        padding-bottom: 3.5rem;
    }

    header[data-testid="stHeader"] {
        background: rgba(7, 17, 31, 0.72);
    }

    #MainMenu, footer {
        visibility: hidden;
    }

    .topline {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        padding: 0.35rem 0 1.4rem 0;
        border-bottom: 1px solid var(--border);
        margin-bottom: 2rem;
    }

    .brand-lockup {
        display: flex;
        align-items: center;
        gap: 0.85rem;
    }

    .brand-mark {
        width: 48px;
        height: 48px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 15px;
        color: #061522;
        font-size: 1.55rem;
        background: linear-gradient(145deg, #55e5ed, #398bff);
        box-shadow: 0 8px 28px rgba(53, 213, 232, 0.18);
    }

    .brand-name {
        color: #f4f9ff;
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.55rem;
        font-weight: 700;
        letter-spacing: -0.055em;
        line-height: 1.1;
    }

    .brand-caption {
        color: #8ea9bf;
        font-size: 0.73rem;
        letter-spacing: 0.13em;
        text-transform: uppercase;
        margin-top: 0.3rem;
    }

    .system-chip {
        color: #9cecf0;
        background: rgba(53, 213, 232, 0.08);
        border: 1px solid rgba(53, 213, 232, 0.24);
        border-radius: 999px;
        padding: 0.48rem 0.85rem;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.09em;
        white-space: nowrap;
    }

    .hero {
        padding: 1.65rem 1.8rem;
        border: 1px solid rgba(99, 166, 206, 0.2);
        border-radius: 22px;
        background:
            linear-gradient(110deg, rgba(17, 47, 70, 0.92), rgba(12, 29, 48, 0.94)),
            radial-gradient(circle at 90% 10%, rgba(53, 213, 232, 0.15), transparent 35%);
        box-shadow: 0 18px 55px rgba(0, 0, 0, 0.16);
        margin-bottom: 1.5rem;
    }

    .eyebrow {
        color: #55dbe8;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        margin-bottom: 0.65rem;
    }

    .hero-title {
        color: #f3f8ff;
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(1.7rem, 3vw, 2.45rem);
        line-height: 1.15;
        letter-spacing: -0.055em;
        font-weight: 700;
        margin: 0 0 0.65rem 0;
    }

    .hero-copy {
        max-width: 760px;
        color: #a9bfd1;
        font-size: 0.98rem;
        line-height: 1.75;
        margin: 0;
    }

    .section-kicker {
        color: #55dbe8;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        margin: 1.55rem 0 0.35rem 0;
    }

    .section-title {
        color: #edf6ff;
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.28rem;
        font-weight: 600;
        letter-spacing: -0.025em;
        margin: 0 0 0.35rem 0;
    }

    .section-copy {
        color: var(--muted);
        font-size: 0.88rem;
        line-height: 1.6;
        margin-bottom: 0.9rem;
    }

    div[data-testid="stTextArea"] label {
        color: #d8e8f5 !important;
        font-size: 0.88rem !important;
        font-weight: 600 !important;
    }

    div[data-testid="stTextArea"] textarea {
        background: #091827 !important;
        color: #eaf6ff !important;
        border: 1px solid rgba(115, 164, 194, 0.28) !important;
        border-radius: 15px !important;
        padding: 1rem !important;
        line-height: 1.65 !important;
        font-size: 0.95rem !important;
        min-height: 165px;
    }

    div[data-testid="stTextArea"] textarea:focus {
        border-color: #35cddd !important;
        box-shadow: 0 0 0 1px rgba(53, 205, 221, 0.2) !important;
    }

    div[data-testid="stTextArea"] textarea::placeholder {
        color: #60798e !important;
    }

    div.stButton > button[kind="primary"] {
        min-height: 3.05rem;
        border: 1px solid rgba(79, 221, 232, 0.65);
        border-radius: 12px;
        color: #061521;
        background: linear-gradient(105deg, #51e0e7, #4c9cff);
        font-weight: 700;
        letter-spacing: 0.01em;
        box-shadow: 0 8px 24px rgba(44, 177, 211, 0.18);
        transition: all 160ms ease;
    }

    div.stButton > button[kind="primary"]:hover {
        border-color: #8af4f1;
        color: #04121d;
        filter: brightness(1.08);
        transform: translateY(-1px);
        box-shadow: 0 11px 30px rgba(44, 177, 211, 0.25);
    }

    div[data-testid="stMetric"] {
        background: linear-gradient(155deg, rgba(17, 42, 62, 0.96), rgba(11, 27, 44, 0.96));
        border: 1px solid rgba(112, 164, 195, 0.2);
        border-radius: 17px;
        padding: 1.05rem 1.15rem;
        min-height: 128px;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.12);
    }

    div[data-testid="stMetricLabel"] {
        color: #91abc0 !important;
        font-size: 0.78rem !important;
        font-weight: 600 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #f1f8ff !important;
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.85rem !important;
        font-weight: 700 !important;
    }

    .info-panel {
        background: rgba(14, 36, 55, 0.78);
        border: 1px solid rgba(89, 160, 193, 0.2);
        border-left: 3px solid #35cddd;
        border-radius: 13px;
        padding: 1rem 1.15rem;
        margin: 0.8rem 0 1.2rem 0;
    }

    .info-title {
        color: #dffaff;
        font-size: 0.88rem;
        font-weight: 700;
        margin-bottom: 0.35rem;
    }

    .info-copy {
        color: #9db5c8;
        font-size: 0.84rem;
        line-height: 1.7;
        margin: 0;
    }

    .result-banner {
        border-radius: 14px;
        padding: 0.95rem 1.1rem;
        margin: 0.8rem 0;
        font-weight: 700;
        border: 1px solid;
    }

    .result-spam {
        color: #ffb6bd;
        background: rgba(153, 37, 58, 0.16);
        border-color: rgba(255, 111, 130, 0.35);
    }

    .result-ham {
        color: #9be9cb;
        background: rgba(24, 133, 99, 0.14);
        border-color: rgba(75, 211, 159, 0.32);
    }

    .indicator-card {
        background: linear-gradient(145deg, rgba(16, 39, 58, 0.95), rgba(10, 27, 43, 0.95));
        border: 1px solid rgba(120, 163, 190, 0.17);
        border-radius: 13px;
        padding: 1rem 1.1rem;
        margin: 0.45rem 0;
    }

    .indicator-title {
        color: #e8f4ff;
        font-weight: 700;
        font-size: 0.9rem;
        margin-bottom: 0.3rem;
    }

    .indicator-copy {
        color: #91a9bc;
        font-size: 0.82rem;
        line-height: 1.6;
        margin: 0;
    }

    .profile-panel {
        background: linear-gradient(110deg, rgba(15, 43, 64, 0.96), rgba(12, 29, 47, 0.96));
        border: 1px solid rgba(53, 205, 221, 0.25);
        border-radius: 16px;
        padding: 1.15rem 1.25rem;
        margin: 0.55rem 0 1rem 0;
    }

    .profile-label {
        color: #55dbe8;
        font-size: 0.69rem;
        font-weight: 700;
        letter-spacing: 0.13em;
        text-transform: uppercase;
        margin-bottom: 0.4rem;
    }

    .profile-title {
        color: #f2f8ff;
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.2rem;
        font-weight: 700;
        margin-bottom: 0.35rem;
    }

    .profile-copy {
        color: #a2b9ca;
        font-size: 0.86rem;
        line-height: 1.65;
        margin: 0;
    }

    div[data-testid="stProgress"] > div > div {
        background: linear-gradient(90deg, #39d4df, #438cff);
    }

    div[data-testid="stProgress"] {
        background: rgba(118, 153, 177, 0.15);
        border-radius: 999px;
        margin: 0.7rem 0 1.1rem 0;
    }

    div[data-testid="stExpander"] {
        background: rgba(12, 30, 47, 0.72);
        border: 1px solid rgba(112, 164, 195, 0.18);
        border-radius: 13px;
    }

    div[data-testid="stAlert"] {
        border-radius: 13px;
    }

    .footer {
        border-top: 1px solid var(--border);
        margin-top: 2.3rem;
        padding-top: 1.2rem;
        color: #71899d;
        text-align: center;
        font-size: 0.78rem;
        letter-spacing: 0.025em;
    }

    @media (max-width: 700px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .topline {
            align-items: flex-start;
        }

        .system-chip {
            font-size: 0.6rem;
            padding: 0.4rem 0.55rem;
        }

        .hero {
            padding: 1.25rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    """
    <div class="topline">
        <div class="brand-lockup">
            <div class="brand-mark">🛡</div>
            <div>
                <div class="brand-name">SMS SHIELD</div>
                <div class="brand-caption">Intelligent Message Screening</div>
            </div>
        </div>
        <div class="system-chip">●&nbsp; SCREENING SYSTEM</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">Machine Learning · Text Analysis</div>
        <div class="hero-title">
            Understand the message.<br>
            Recognize the warning signs.
        </div>
        <p class="hero-copy">
            Submit an SMS message for classification. SMS Shield combines a trained
            Logistic Regression model with transparent text-based warning indicators
            to support the review of potentially unwanted messages.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# SMS INPUT
# --------------------------------------------------

st.markdown(
    """
    <div class="section-kicker">01 / Message analysis</div>
    <div class="section-title">Message Screening</div>
    <div class="section-copy">
        Enter or paste the SMS content below to begin the screening process.
    </div>
    """,
    unsafe_allow_html=True,
)

sms_text = st.text_area(
    "SMS message",
    placeholder="Paste or type the SMS message you want to analyze...",
    height=175,
    label_visibility="visible",
)

button_col, helper_col = st.columns(
    [1.15, 4.85],
    vertical_alignment="center",
)

with button_col:
    analyze = st.button(
        "✦  Analyze Message",
        type="primary",
        use_container_width=True,
    )

with helper_col:
    st.markdown(
        '<div style="color:#7893a8;font-size:.8rem;padding-top:.25rem;">'
        'Your message is analyzed using the locally loaded classification model.'
        '</div>',
        unsafe_allow_html=True,
    )


# --------------------------------------------------
# MESSAGE ANALYSIS
# --------------------------------------------------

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

        # Indicator analysis
        indicators = detect_indicators(sms_text)

        # Links are informational and excluded from warning count.
        warning_count = sum(
            1 for title, explanation in indicators
            if title != "Link present"
        )

        # Screening profile
        profile, profile_explanation = screening_profile(
            prediction,
            spam_probability,
            warning_count,
        )

        # Analysis summary
        st.markdown(
            """
            <div class="section-kicker">02 / Screening output</div>
            <div class="section-title">Analysis Summary</div>
            <div class="section-copy">
                Review the model output and the separate message indicators below.
            </div>
            """,
            unsafe_allow_html=True,
        )

        result_col, probability_col, profile_col = st.columns(3)

        with result_col:
            st.metric(
                "Model Classification",
                prediction.upper(),
            )

        with probability_col:
            st.metric(
                "Estimated Spam Probability",
                f"{spam_probability * 100:.2f}%",
            )

        profile_display = {
            "Lower screening concern": "Lower Concern",
            "Elevated screening concern": "Elevated Concern",
            "High screening concern": "High Concern",
        }

        with profile_col:
            st.metric(
                "Screening Profile",
                profile_display.get(profile, profile),
            )

        # Probability explanation
        st.markdown(
            """
            <div class="info-panel">
                <div class="info-title">
                    About the Estimated Spam Probability
                </div>
                <p class="info-copy">
                    This percentage represents the model's estimated likelihood
                    that the message belongs to the SPAM category, based on patterns
                    learned from its training data. It does not guarantee that the
                    message is fraudulent or that the prediction is correct.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Classification result
        if prediction == "spam":
            st.markdown(
                '<div class="result-banner result-spam">'
                '⚠ &nbsp; Classification: SPAM'
                '</div>',
                unsafe_allow_html=True,
            )

        else:
            st.markdown(
                '<div class="result-banner result-ham">'
                '✓ &nbsp; Classification: HAM — non-spam'
                '</div>',
                unsafe_allow_html=True,
            )

        # Probability bar
        st.markdown(
            '<div style="color:#a8bfd1;font-size:.82rem;font-weight:600;">'
            'Estimated spam probability</div>',
            unsafe_allow_html=True,
        )

        st.progress(spam_probability)

        # Detected indicators
        st.markdown(
            """
            <div class="section-kicker">03 / Text-based signals</div>
            <div class="section-title">Detected Message Indicators</div>
            <div class="section-copy">
                These indicators are rule-based text patterns and are displayed
                separately from the machine-learning classification.
            </div>
            """,
            unsafe_allow_html=True,
        )

        if indicators:

            for title, explanation in indicators:

                if title == "Link present":
                    icon = "↗"
                    accent = "#55c6e8"

                else:
                    icon = "!"
                    accent = "#f2b96f"

                st.markdown(
                    f"""
                    <div class="indicator-card"
                         style="border-left:3px solid {accent};">
                        <div class="indicator-title">
                            <span style="color:{accent};font-size:1rem;">
                                {icon}
                            </span>
                            &nbsp; {title}
                        </div>
                        <p class="indicator-copy">{explanation}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        else:
            st.markdown(
                """
                <div class="indicator-card"
                     style="border-left:3px solid #4bc99b;">
                    <div class="indicator-title">
                        ✓ &nbsp; No listed indicators detected
                    </div>
                    <p class="indicator-copy">
                        No indicators from the current rule set were detected.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Screening interpretation
        st.markdown(
            """
            <div class="section-kicker">04 / Interpretation</div>
            <div class="section-title">Screening Interpretation</div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            f"""
            <div class="profile-panel">
                <div class="profile-label">Screening assessment</div>
                <div class="profile-title">{profile}</div>
                <p class="profile-copy">{profile_explanation}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # How result is produced
        with st.expander("How this result is produced"):

            st.write(
                "The classification is generated by the trained Logistic Regression "
                "model using TF-IDF text features. The indicator section checks for "
                "selected English, Filipino, and Cebuano patterns such as links, urgency "
                "wording, sensitive-information wording, and reward-related wording."
            )

            st.write(
                "The estimated spam probability represents the model's estimate based "
                "on patterns learned from its training data. It is not a guarantee that "
                "the message is spam or fraudulent."
            )

            st.write(
                "The screening profile is a transparent heuristic based on the model's "
                "estimated spam probability, predicted class, and number of warning "
                "indicators. A detected link alone does not increase the screening "
                "concern. This profile is not a separately trained risk model or a "
                "validated security score."
            )

        # Disclaimer
        st.warning(
            "This result is intended to support message review. A detected indicator "
            "does not prove fraud, and a lower screening concern does not guarantee safety."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    """
    <div class="footer">
        SMS SHIELD &nbsp;·&nbsp; SMS Message Screening
    </div>
    """,
    unsafe_allow_html=True,
)