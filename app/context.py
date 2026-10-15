"""Filtres de la barre latérale, appliqués une seule fois puis transmis aux onglets."""
from dataclasses import dataclass

import pandas as pd
import streamlit as st


@dataclass
class Ctx:
    s: pd.DataFrame        # ventes filtrées
    items: pd.DataFrame    # tous les articles (recommandations.csv)
    f: pd.DataFrame        # articles actifs après filtres
    active_ids: set
    abc: list
    segments: list


def sidebar_and_filter(sales, items):
    with st.sidebar:
        st.markdown('<div class="brand"><small>SALES INTELLIGENCE</small><br><strong>ANALYTICS STUDIO</strong><br><small>ÉDITION LORRAINE · PROJET ÉTUDIANT</small></div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-label">AFFINER LES DONNÉES</div>', unsafe_allow_html=True)
        all_dates = (sales["date"].min().date(), sales["date"].max().date())
        dates = st.date_input("Période de vente", value=all_dates, min_value=all_dates[0], max_value=all_dates[1])
        if isinstance(dates, (list, tuple)) and len(dates) == 2:
            start, end = dates
        else:
            start, end = all_dates
        clients = st.multiselect("Secteurs clients", sorted(sales["client"].dropna().unique()), default=[])
        abc = st.multiselect("Classes ABC", ["A", "B", "C"], default=["A", "B", "C"])
        segments = st.multiselect("Segments K-means du notebook", sorted(items["segment_complet"].unique()),
                                  default=sorted(items["segment_complet"].unique()))
        st.divider()
        st.caption("Source : data/processed/ (notebooks 01 à 05b), décembre 2019. La période courte ne permet pas de conclure à une saisonnalité annuelle.")

    s = sales.loc[sales["date"].between(pd.Timestamp(start), pd.Timestamp(end))].copy()
    if clients:
        s = s[s["client"].isin(clients)]
    allowed = items.loc[items["classe_ABC"].isin(abc) & items["segment_complet"].isin(segments), "article"]
    s = s[s["article"].isin(allowed)]
    active_ids = set(s["article"].unique())
    f = items[items["article"].isin(active_ids) & items["classe_ABC"].isin(abc) & items["segment_complet"].isin(segments)].copy()
    if s.empty:
        st.warning("Aucune vente pour ces filtres. Modifiez la sélection dans le panneau latéral.")
        st.stop()
    return Ctx(s=s, items=items, f=f, active_ids=active_ids, abc=abc, segments=segments)
