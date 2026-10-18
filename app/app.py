"""Sales Intelligence 360° — plateforme d'intelligence commerciale.

Lancement : python -m streamlit run app/app.py
"""
import streamlit as st

st.set_page_config(
    page_title="Sales Intelligence 360° | Decision Intelligence",
    page_icon="🟡",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.set_option("client.showSidebarNavigation", False)

from context import sidebar_and_filter  # noqa: E402
from loaders import load  # noqa: E402
from tabs import anticipate, decision_lab, discover, overview  # noqa: E402
from ui import inject_css  # noqa: E402

inject_css()
sales, items = load()

# Garder les classes HTML utilisées par style.css : hero, eyebrow, hero-chips.
st.markdown("""<div class="hero">
<div class="eyebrow">SALES INTELLIGENCE 360° &nbsp; / &nbsp; LORRAINE EDITION &nbsp; • &nbsp; DECISION INTELLIGENCE</div>
<h1>From Data to Decisions <span style="color:#B59E00">360°</span></h1>
<p>Transformez vos données commerciales en perspectives stratégiques. Explorez les performances, identifiez les opportunités et pilotez vos décisions avec précision.</p>
<div class="hero-chips"><span class="hero-chip">◈ Performance commerciale</span><span class="hero-chip">◎ Segmentation &amp; ACP</span><span class="hero-chip">↗ Analyse prédictive</span><span class="hero-chip">✦ Décision augmentée</span></div>
</div>""", unsafe_allow_html=True)

ctx = sidebar_and_filter(sales, items)

st.info(
    "**Note méthodologique —** Le chiffre d’affaires observé est calculé à partir "
    "de la quantité et du prix unitaire net, sans appliquer une seconde fois la remise. "
    "Les données portent sur décembre 2019 ; marges et stocks réels ne sont pas disponibles. "
    "Les recommandations constituent une aide à la décision."
)

T1, T2, T3, T4 = st.tabs([
    "◈ 01  PERFORMANCE",
    "◎ 02  INSIGHTS",
    "↗ 03  FORECAST",
    "✦ 04  STRATEGY LAB",
])
with T1:
    overview.render(ctx)
with T2:
    discover.render(ctx)
with T3:
    anticipate.render(ctx)
with T4:
    decision_lab.render(ctx)

st.divider()
st.markdown(
    '<div class="footer">SALES INTELLIGENCE 360° &nbsp; • &nbsp; '
    'DECISION INTELLIGENCE &nbsp; • &nbsp; '
    'LORRAINE EDITION &nbsp; • &nbsp; DONNÉES : DÉCEMBRE 2019</div>',
    unsafe_allow_html=True,
)

# Bouton flottant : lien vers la page existante de l'assistant (pas de pop-up).
st.markdown("""<style>
.st-key-chat_navigation {
    position: fixed !important;
    right: 24px !important;
    bottom: 24px !important;
    z-index: 9999 !important;
    width: 68px !important;
}
.st-key-chat_navigation button {
    width: 64px !important;
    height: 64px !important;
    min-height: 64px !important;
    border-radius: 50% !important;
    background: #FFED45 !important;
    border: 2px solid #171717 !important;
    color: #171717 !important;
    box-shadow: 0 6px 20px rgba(0,0,0,.2) !important;
    padding: 0 !important;
}
.st-key-chat_navigation button:hover {
    background: #F3D800 !important;
    transform: scale(1.06);
}
.st-key-chat_navigation button p {
    color: #171717 !important;
    font-size: 25px !important;
}
</style>""", unsafe_allow_html=True)

with st.container(key="chat_navigation"):
    if st.button("💬", key="ouvrir_assistant", help="Ouvrir AI Copilot — Assistant commercial"):
        st.switch_page("pages/1_Assistant_IA.py")
