"""Sales Intelligence 360 : point d'entrée du tableau de bord.

Lancer depuis la racine du projet :  streamlit run app/app.py
Chaque onglet vit dans app/tabs/ ; les fichiers lus sont dans data/processed/.
"""
import streamlit as st

st.set_page_config(page_title="Sales Intelligence | Lorraine Edition", page_icon="🟡", layout="wide", initial_sidebar_state="expanded")

from context import sidebar_and_filter  # noqa: E402
from loaders import load  # noqa: E402
from tabs import anticipate, decision_lab, discover, overview  # noqa: E402
from ui import inject_css  # noqa: E402

inject_css()
sales, items = load()

st.markdown("""<div class="hero">
<div class="eyebrow">ANAD | VERSION FINALE &nbsp; / &nbsp; ÉTUDE UNIVERSITAIRE • LORRAINE EDITION</div>
<h1>Sales Intelligence<br>Decision Cockpit <span style="color:#B59E00">360°</span></h1>
<p>Explorez la performance. Décodez les profils produits. Anticipez avec prudence. Transformez les analyses en décisions.</p>
<div class="hero-chips"><span class="hero-chip">4 dimensions d’analyse</span><span class="hero-chip">◎ Segmentation &amp; ACP</span><span class="hero-chip">↗ Simulation stratégique en direct</span><span class="hero-chip">● Décembre 2019</span></div>
</div>""", unsafe_allow_html=True)

ctx = sidebar_and_filter(sales, items)

st.info("**Convention métier :** le fichier contient un « PU net ». Le montant observé est calculé par **quantité × PU net**, sans retirer une deuxième fois la remise. Les résultats sont descriptifs : aucune marge ni stock réel n'est connu.")

T1, T2, T3, T4 = st.tabs(["◈ 01  OVERVIEW", "◎ 02  DISCOVER", "✧ 03  ANTICIPATE", "↗ 04  DECISION LAB"])
with T1:
    overview.render(ctx)
with T2:
    discover.render(ctx)
with T3:
    anticipate.render(ctx)
with T4:
    decision_lab.render(ctx)

st.divider()
st.markdown('<div class="footer">SALES INTELLIGENCE 360° &nbsp; • &nbsp; ANAD | VERSION FINALE &nbsp; • &nbsp; DECISION INTELLIGENCE DEMO &nbsp; • &nbsp; DÉCEMBRE 2019</div>', unsafe_allow_html=True)
