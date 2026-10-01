"""Dashboard et assistant du projet. Responsable : Chaïma.

Lancer depuis la racine du dépôt : streamlit run app/app.py
"""

from pathlib import Path

import streamlit as st

TRAITE = Path(__file__).resolve().parents[1] / "data" / "processed"

st.set_page_config(page_title="Ventes e-commerce", layout="wide")
st.title("Analyse et optimisation des ventes")

fichiers = sorted(p.name for p in TRAITE.glob("*.csv"))
st.caption("Fichiers d'échange disponibles : " + (", ".join(fichiers) if fichiers else "aucun pour l'instant"))
