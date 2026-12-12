"""CHE-2 · Tennessee Eastman fault diagnosis: Streamlit front page.

Serves the project's static pages (dashboard, game, video) from this repository
behind one branded page at https://<your-subdomain>.streamlit.app
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).parent
REPO = "https://github.com/s141411-svg/che2-tep-fault-diagnosis"
NOTEBOOK = f"{REPO}/blob/main/notebook/CHE2_TEP_XGBoost_vs_MLP.ipynb"
COLAB = ("https://colab.research.google.com/github/s141411-svg/che2-tep-fault-diagnosis/"
         "blob/main/notebook/CHE2_TEP_XGBoost_vs_MLP.ipynb")

st.set_page_config(page_title="CHE-2 · Smarter than the alarm", layout="wide",
                   initial_sidebar_state="collapsed")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap');
html, body, [class*="css"], .stMarkdown, .stTabs {font-family: 'Inter', sans-serif;}
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none !important;}
.block-container {padding: 0 2.2rem 2rem; max-width: 1320px;}
.hero {background: #0b2622; color: #eef5f3; border-radius: 0 0 26px 26px; padding: 46px 48px 40px; margin: 0 -2.2rem 26px;
       display: grid; grid-template-columns: minmax(0, 1fr) 300px; gap: 40px; align-items: end;}
.hero .kick {color: #8ccfc3; font-size: 13px; font-weight: 600; letter-spacing: 1.2px; text-transform: uppercase;}
.hero h1 {font-family: 'Space Grotesk', sans-serif; font-size: clamp(38px, 5vw, 64px); line-height: 1; margin: 12px 0 14px; color: #fff; padding: 0;}
.hero p {color: #cfe2de; font-size: 18px; line-height: 1.5; margin: 0; max-width: 760px;}
.hero .team {color: #8ccfc3; font-size: 14px; margin-top: 16px;}
.score {border-left: 2px solid #24534c; padding-left: 26px;}
.score .lbl {color: #8ccfc3; font-size: 13px;}
.score .big {font-family: 'Space Grotesk', sans-serif; font-size: 64px; font-weight: 700; line-height: 1; color: #7fe0cf;}
.score .small {font-family: 'Space Grotesk', sans-serif; font-size: 34px; font-weight: 700; color: #a7b0ac;}
.score span.t {color: #cfe2de; font-size: 15px; margin-left: 8px;}
.kpis {display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; margin-bottom: 22px;}
.kpi {background: #fff; border: 1px solid #dfe4e0; border-radius: 16px; padding: 18px 20px; border-top: 4px solid var(--c);}
.kpi .v {font-family: 'Space Grotesk', sans-serif; font-size: 32px; font-weight: 700; color: #15201d; line-height: 1.1;}
.kpi .l {font-size: 13.5px; color: #535b57; margin-top: 4px;}
.stTabs [data-baseweb="tab-list"] {gap: 6px; border-bottom: 1px solid #dfe4e0;}
.stTabs [data-baseweb="tab"] {height: 48px; padding: 0 18px; font-weight: 600; font-size: 15px; border-radius: 10px 10px 0 0;}
.stTabs [aria-selected="true"] {background: #e6efec; color: #0b2622 !important;}
.stTabs [data-baseweb="tab-highlight"] {background-color: #0f766e;}
.card {background: #fff; border: 1px solid #dfe4e0; border-radius: 16px; padding: 22px 24px; height: 100%;}
.card h3 {font-family: 'Space Grotesk', sans-serif; font-size: 20px; margin: 0 0 6px; color: #0b2622;}
.card p {color: #535b57; font-size: 15px; margin: 0 0 14px;}
.card a {display: inline-block; background: #0f766e; color: #fff !important; text-decoration: none; padding: 10px 16px; border-radius: 10px; font-weight: 600; font-size: 14px;}
.card a:hover {background: #0b5a54;}
.foot {color: #535b57; font-size: 13px; border-top: 1px solid #dfe4e0; margin-top: 28px; padding-top: 16px;}
@media (max-width: 860px) {.hero {grid-template-columns: 1fr; padding: 32px 24px;} .score {border-left: 0; padding-left: 0;}
  .kpis {grid-template-columns: repeat(2, minmax(0, 1fr));}}
</style>
""", unsafe_allow_html=True)


def page(name: str) -> str:
    """Read one of the repository's HTML pages."""
    return (ROOT / name).read_text(encoding="utf-8")


st.markdown("""
<div class="hero">
  <div>
    <div class="kick">CHE-2 · Machine Learning in Petroleum &amp; Chemical Engineering Symposium</div>
    <h1>Smarter than the alarm</h1>
    <p>Diagnosing 17 faults in the Tennessee Eastman chemical plant with XGBoost and a neural network,
       tested on 180 simulation runs the models never saw.</p>
    <div class="team">[TEAM MEMBER NAMES] · Supervisor: [SUPERVISOR NAME]</div>
  </div>
  <div class="score">
    <div class="lbl">Macro-F1 on unseen test runs</div>
    <div><span class="big">0.97</span><span class="t">learned models</span></div>
    <div><span class="small">0.69</span><span class="t">fixed alarms</span></div>
  </div>
</div>
<div class="kpis">
  <div class="kpi" style="--c:#6d4fc2"><div class="v">0.973</div><div class="l">Macro-F1 · neural network (MLP)</div></div>
  <div class="kpi" style="--c:#0f766e"><div class="v">0.972</div><div class="l">Macro-F1 · XGBoost (a statistical tie)</div></div>
  <div class="kpi" style="--c:#8a918c"><div class="v">0.685</div><div class="l">Macro-F1 · fixed alarm baseline</div></div>
  <div class="kpi" style="--c:#b7791f"><div class="v">1.5 h vs 2.8 h</div><div class="l">Mean time to first correct diagnosis</div></div>
</div>
""", unsafe_allow_html=True)

tab_dash, tab_game, tab_video, tab_code = st.tabs(["Dashboard", "Control Room game", "Project video", "Code & notebook"])

with tab_dash:
    components.html(page("dashboard.html"), height=1500, scrolling=True)

with tab_game:
    components.html(page("game.html"), height=1100, scrolling=True)

with tab_video:
    video = ROOT / "media" / "CHE2_Project_Video_XGBoost_vs_MLP.mp4"
    left, mid, right = st.columns([1, 6, 1])
    with mid:
        if video.exists():
            st.video(str(video))
        else:
            st.info("Add media/CHE2_Project_Video_XGBoost_vs_MLP.mp4 to the repository to show the video here.")

with tab_code:
    a, b, c = st.columns(3)
    a.markdown(f"""<div class="card"><h3>Notebook</h3><p>The full, reproducible project with every result.
      The Gradio demo is in Part 8.</p><a href="{NOTEBOOK}" target="_blank">View on GitHub</a></div>""",
               unsafe_allow_html=True)
    b.markdown(f"""<div class="card"><h3>Run it yourself</h3><p>Opens the notebook in Google Colab.
      A T4 GPU runtime runs it in about 35 minutes.</p><a href="{COLAB}" target="_blank">Open in Colab</a></div>""",
               unsafe_allow_html=True)
    c.markdown(f"""<div class="card"><h3>Repository</h3><p>All pages, the raw results (JSON),
      the video and the README.</p><a href="{REPO}" target="_blank">Open repository</a></div>""",
               unsafe_allow_html=True)

st.markdown("""<div class="foot">Data: Rieth, C. A., Amsel, B. D., Tran, R., &amp; Cook, M. B. (2017). Additional Tennessee
Eastman process simulation data for anomaly detection evaluation. Harvard Dataverse, doi:10.7910/DVN/6C3JR1.
All numbers come from the project notebook (random_state = 42).</div>""", unsafe_allow_html=True)
