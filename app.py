
import streamlit as st

# ==========================================
# TOXIBODY — THE BODY NEVER LIES
# ==========================================

st.set_page_config(
    page_title="TOXIBODY | The Body Never Lies",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# GLOBAL DESIGN
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #101827;
    color: #FFFDF8;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* General text */
.stApp p,
.stApp li,
.stApp label,
.stApp span {
    color: #FFFDF8;
}

/* Headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #D99AA8;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #182235;
}

/* Alert boxes */
div[data-testid="stAlert"] {
    background-color: #182235 !important;
    border: 1px solid #8A4054 !important;
    border-radius: 12px;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #FFFDF8 !important;
}

/* Buttons */
.stButton > button {
    background-color: #8A4054;
    color: #FFFDF8 !important;
    border: 1px solid #D99AA8;
    border-radius: 10px;
    padding: 0.65rem 1.5rem;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #D99AA8;
    color: #101827 !important;
    border-color: #FFFDF8;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background-color: #182235 !important;
    color: #FFFDF8 !important;
    border: 1px solid #8A4054 !important;
}

/* Cards */
.toxi-card {
    background-color: #182235;
    border: 1px solid #8A4054;
    border-radius: 15px;
    padding: 22px;
    min-height: 150px;
    margin-bottom: 15px;
}

.toxi-card h3 {
    color: #D99AA8;
    font-size: 19px;
    margin-bottom: 12px;
}

.toxi-card p {
    color: #FFFDF8;
    font-size: 14px;
    line-height: 1.6;
}

/* Header */
.hero {
    text-align: center;
    padding: 35px 15px;
    background: linear-gradient(135deg, #182235, #26334A);
    border: 1px solid #8A4054;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #D99AA8;
    font-size: 48px;
    letter-spacing: 3px;
    margin-bottom: 5px;
}

.hero h3 {
    color: #FFFDF8;
    font-size: 20px;
    font-weight: 400;
}

.hero p {
    color: #C6A17B;
    font-size: 15px;
}

/* Footer */
.footer {
    text-align: center;
    color: #D99AA8;
    border-top: 1px solid #8A4054;
    padding-top: 18px;
    margin-top: 40px;
    font-size: 13px;
}

/* Hide Streamlit branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}
/* SINGLE ALERT FRAME */
div[data-testid="stAlert"] {
    background-color: #182235 !important;
    border: 1px solid #D99AA8 !important;
    border-radius: 12px !important;
    box-shadow: none !important;
}

/* Remove inner borders */
div[data-testid="stAlert"] > div,
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    background: transparent !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}

/* Alert text */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #FFFDF8 !important;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# PAGE NAVIGATION
# ==========================================

if "current_page" not in st.session_state:
    st.session_state.current_page = "welcome"

if "briefing_step" not in st.session_state:
    st.session_state.briefing_step = 1


# ==========================================
# BRIEFING PAGE
# ==========================================

if st.session_state.current_page == "briefing":
    from pages.briefing import show_briefing

    show_briefing()
    st.stop()


# ==========================================
# WELCOME PAGE
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🔬 TOXIBODY</h1>
    <h3>THE BODY NEVER LIES</h3>
    <p>Every clue has a story.</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# CASE INTRODUCTION
# ==========================================

st.markdown("""
<div style="
    text-align:center;
    padding:15px;
    margin-bottom:20px;
">
    <h2 style="color:#D99AA8;">
        CASE 001 — INVESTIGATION REQUIRED
    </h2>
    <p style="color:#FFFDF8;">
        An unexpected death. A hidden truth.
        Can you uncover what really happened?
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# CASE INFORMATION
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="toxi-card">
        <h3>📁 THE CASE</h3>
        <p>
            Dr. Adam Morel has been found dead
            in his office under suspicious circumstances.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="toxi-card">
        <h3>🧪 THE SCIENCE</h3>
        <p>
            Examine laboratory findings, medical
            records and biological evidence.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="toxi-card">
        <h3>🕵️ THE MISSION</h3>
        <p>
            Analyze the clues, answer the challenges
            and discover the truth behind the case.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# AVAILABLE EVIDENCE
# ==========================================

st.markdown("""
<h2 style="color:#D99AA8; text-align:center; margin-top:30px;">
    INITIAL EVIDENCE
</h2>
""", unsafe_allow_html=True)

e1, e2 = st.columns(2)

with e1:
    st.markdown("""
    <div class="toxi-card">
        <h3>📋 Official Medical Report</h3>
        <p>
            Initial information about the victim
            and the circumstances of his death.
        </p>
    </div>
    """, unsafe_allow_html=True)

with e2:
    st.markdown("""
    <div class="toxi-card">
        <h3>🔍 Crime Scene Evidence</h3>
        <p>
            Objects and documents collected
            from Dr. Morel's office.
        </p>
    </div>
    """, unsafe_allow_html=True)

e3, e4 = st.columns(2)

with e3:
    st.markdown("""
    <div class="toxi-card">
        <h3>🧬 Laboratory Records</h3>
        <p>
            Scientific results and unexpected
            findings requiring further investigation.
        </p>
    </div>
    """, unsafe_allow_html=True)

with e4:
    st.markdown("""
    <div class="toxi-card">
        <h3>👥 Suspect Profiles</h3>
        <p>
            Identify possible motives by examining
            the people connected to the case.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# INVESTIGATION BUTTON
# ==========================================

st.markdown("""
<div style="text-align:center; margin-top:30px;">
    <p style="color:#D99AA8; font-size:17px;">
        Every detail matters. Every clue counts.
    </p>
</div>
""", unsafe_allow_html=True)

_, center, _ = st.columns([1, 2, 1])

with center:
    if st.button("🚨 START INVESTIGATION", use_container_width=True):
        st.session_state.current_page = "briefing"
        st.session_state.briefing_step = 1
        st.rerun()


# ==========================================
# FOOTER
# ==========================================

# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="footer">
        <p>TOXIBODY — THE BODY NEVER LIES</p>
        <p>Educational Forensic Toxicology Investigation</p>
    </div>
    """,
    unsafe_allow_html=True
)



