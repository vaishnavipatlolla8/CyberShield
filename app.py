import streamlit as st
import re
from urllib.parse import urlparse
from datetime import datetime

st.set_page_config(
    page_title="CyberShield",
    page_icon="🛡️",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #0b0f19;
    color: white;
}
h1 {
    color: #00ffff;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ CYBERSHIELD")
st.subheader("Phishing URL Detector")
st.write("Protect yourself from suspicious websites.")

def detect_phishing(url):
    score = 0

    suspicious_words = [
        "login", "verify", "banking",
        "secure", "update", "free",
        "signin", "account", "password"
    ]

    parsed_url = urlparse(url)

    if parsed_url.scheme != "https":
        score += 1

    for word in suspicious_words:
        if word in url.lower():
            score += 1

    if "@" in url:
        score += 2

    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        score += 2

    if len(url) > 75:
        score += 1

    return score


url = st.text_input("Enter URL to scan")

if "history" not in st.session_state:
    st.session_state.history = []

if st.button("🔍 SCAN URL"):

    if not url:
        st.warning("Please enter a URL.")

    else:
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        score = detect_phishing(url)

        if score >= 4:
            st.error("🚨 SUSPICIOUS URL - POSSIBLE PHISHING")

        elif score >= 2:
            st.warning("⚠️ POTENTIALLY RISKY URL")

        else:
            st.success("✅ NO OBVIOUS THREATS DETECTED")

        st.metric("Risk Score", score)

        st.session_state.history.append({
            "URL": url,
            "Risk Score": score,
            "Time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })

st.markdown("---")

st.subheader("📜 Scan History")

if st.session_state.history:
    st.dataframe(
        st.session_state.history,
        use_container_width=True
    )
else:
    st.info("No scans performed yet.")

st.caption("CyberShield | Cybersecurity Mini Project")
st.caption("This tool uses basic heuristic checks. It cannot guarantee a URL is safe.")
