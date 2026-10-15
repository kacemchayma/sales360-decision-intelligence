"""Lecture des fichiers d'échange (data/processed/) et contrôles de cohérence."""
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))
from ventes_lib import PROCESSED  # noqa: E402

COLONNES_VENTES = {"article", "date", "client", "qte", "pu_net", "ca", "remise"}
COLONNES_RECO = {"article", "qte_totale", "nb_lignes", "nb_jours", "nb_clients",
                 "remise_moyenne", "ca_observe", "segment_complet", "segment_reduit",
                 "anomalie_confirmee", "classe_ABC", "action"}


@st.cache_data
def load():
    """Retourne (ventes, articles). Arrête l'application si les fichiers manquent ou divergent."""
    path_ventes = PROCESSED / "ventes_propres.csv"          # écrit par 01_cleaning
    path_reco = PROCESSED / "recommandations.csv"           # écrit par 05b_prescription
    if not path_ventes.exists() or not path_reco.exists():
        st.error("Fichiers nécessaires dans data/processed/ : ventes_propres.csv et recommandations.csv. "
                 "Exécuter les notebooks 01 à 05b (python run_pipeline.py).")
        st.stop()

    ventes = pd.read_csv(path_ventes, encoding="utf-8-sig")
    resultats = pd.read_csv(path_reco, encoding="utf-8-sig")
    for nom, table, attendues in [("ventes_propres.csv", ventes, COLONNES_VENTES),
                                  ("recommandations.csv", resultats, COLONNES_RECO)]:
        manquantes = attendues - set(table.columns)
        if manquantes:
            st.error(f"Colonnes manquantes dans {nom} : {sorted(manquantes)}")
            st.stop()

    ventes["date"] = pd.to_datetime(ventes["date"], errors="coerce")
    if ventes["date"].isna().any():
        st.error("Certaines dates du fichier ventes_propres.csv sont invalides.")
        st.stop()
    ventes["article"] = ventes["article"].astype(int)
    resultats["article"] = resultats["article"].astype(int)
    if resultats["article"].duplicated().any():
        st.error("recommandations.csv doit contenir une seule ligne par article.")
        st.stop()
    if not set(ventes["article"]).issubset(set(resultats["article"])):
        st.error("Des articles des ventes sont absents de recommandations.csv.")
        st.stop()

    controle = ventes.groupby("article").agg(qte_totale=("qte", "sum"), nb_lignes=("article", "size"))
    controle = controle.join(resultats.set_index("article")[["qte_totale", "nb_lignes"]], rsuffix="_export")
    if not ((controle["qte_totale"] == controle["qte_totale_export"]).all() and
            (controle["nb_lignes"] == controle["nb_lignes_export"]).all()):
        st.error("recommandations.csv ne correspond pas aux ventes. Réexécuter les notebooks.")
        st.stop()
    ventes["montant_net_observe"] = ventes["qte"] * ventes["pu_net"]
    resultats["anomalie_confirmee"] = resultats["anomalie_confirmee"].fillna(False).astype(bool)
    return ventes, resultats


def load_optional(name):
    """Fichier d'échange facultatif (prédictions, backtests...) ou None s'il n'existe pas."""
    path = PROCESSED / name
    return pd.read_csv(path, encoding="utf-8-sig") if path.exists() else None
