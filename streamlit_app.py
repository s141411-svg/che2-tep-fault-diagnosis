"""CHE-2 · Tennessee Eastman fault diagnosis.

Shows the project's GitHub Pages site full screen, so https://smarter-than-the-alarm.streamlit.app
looks and works exactly like https://s141411-svg.github.io/che2-tep-fault-diagnosis/
"""
import time

import streamlit as st
import streamlit.components.v1 as components

SITE = "https://s141411-svg.github.io/che2-tep-fault-diagnosis/"

st.set_page_config(page_title="CHE-2 · Smarter than the alarm", layout="wide",
                   initial_sidebar_state="collapsed")

st.markdown("""
<style>
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none !important;}
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {background: #0e3b36; overflow: hidden;}
.block-container, [data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: 100% !important;}
[data-testid="stVerticalBlock"] {gap: 0 !important;}
iframe {display: block; width: 100vw !important; height: 100vh !important; border: 0;}
</style>
""", unsafe_allow_html=True)

# A fresh query string on every visit, so the browser never shows an old cached copy of the site
components.iframe(f"{SITE}?v={int(time.time())}", height=900, scrolling=True)
