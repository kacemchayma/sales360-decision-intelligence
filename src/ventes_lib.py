"""Fonctions et constantes partagées par les notebooks 01 à 05 et par l'application.

Règle : tout ce qui est utilisé par plus d'une personne vit ici. Si vous modifiez une
fonction, prévenez ceux qui la lisent (voir ORGANISATION.md).
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

DATE_REFERENCE = pd.Timestamp("2019-12-31")

# Variables par article (articles.csv, écrit par 01_cleaning)
FEATURES_16 = [
    "qte_totale", "qte_moy_ligne", "qte_max_ligne", "nb_lignes",
    "nb_jours", "recence_j", "duree_j", "nb_secteurs",
    "hhi_secteur", "remise_moy", "remise_max", "remise_std",
    "pu_moy", "pu_cv", "ca_total", "part_fin_periode",
]
# Les 12 variables imposées de la Tâche 1.1 (ACP et clustering)
FEATURES_12 = FEATURES_16[:12]
LOG_FEATURES_12 = ["qte_totale", "qte_moy_ligne", "qte_max_ligne",
                   "nb_lignes", "nb_jours", "nb_secteurs"]
LOG_FEATURES_16 = ["qte_totale", "qte_moy_ligne", "qte_max_ligne",
                   "nb_lignes", "nb_jours", "nb_secteurs", "pu_moy", "ca_total"]
# Les 5 variables de la Tâche 1.2 (segmentation réduite)
FEATURES_REDUITES = ["nb_jours", "nb_secteurs", "qte_totale", "remise_moy", "hhi_secteur"]


# --------------------------------------------------------------------- lecture
def load_raw():
    """ventes.csv brut, colonnes renommées en article, date, client, qte, pu, remise."""
    raw = pd.read_csv(RAW / "ventes.csv", sep=";", encoding="utf-8-sig")
    raw.columns = ["article", "date", "client", "qte", "pu", "remise"]
    return raw


def load_ventes_propres():
    """ventes_propres.csv (écrit par 01_cleaning) : une ligne par vente."""
    d = pd.read_csv(PROCESSED / "ventes_propres.csv", encoding="utf-8-sig", parse_dates=["date"])
    return d


def load_articles():
    """articles.csv (écrit par 01_cleaning) : une ligne par article, `article` en index."""
    return pd.read_csv(PROCESSED / "articles.csv", encoding="utf-8-sig", index_col="article")


def load_clusters():
    """clusters.csv (écrit par 04_clusters), `article` en index."""
    return pd.read_csv(PROCESSED / "clusters.csv", encoding="utf-8-sig", index_col="article")


# ------------------------------------------------------------- transformations
def prepare_matrix(articles, features=FEATURES_12, log_features=LOG_FEATURES_12):
    """Log1p sur les variables asymétriques, puis standardisation.

    Retourne (X, Z) : X = tableau transformé non standardisé (DataFrame),
    Z = matrice standardisée (ndarray). Même préparation pour l'ACP et le clustering.
    """
    from sklearn.preprocessing import StandardScaler

    X = articles[features].copy()
    for col in log_features:
        if col in X.columns:
            X[col] = np.log1p(X[col].clip(lower=0))
    X = X.replace([np.inf, -np.inf], np.nan).fillna(0)
    Z = StandardScaler().fit_transform(X)
    return X, Z


def abc_classes(d):
    """Classe ABC sur le CA net observé (A : jusqu'à 80 %, B : jusqu'à 95 %, C : le reste)."""
    priorites = (
        d.groupby("article")
        .agg(ca=("ca", "sum"), quantite=("qte", "sum"),
             nb_lignes=("qte", "size"), nb_jours=("date", "nunique"))
        .sort_values("ca", ascending=False)
    )
    priorites["part_ca"] = priorites["ca"] / priorites["ca"].sum()
    priorites["part_cumulee"] = priorites["part_ca"].cumsum()
    part_avant = priorites["part_cumulee"] - priorites["part_ca"]
    priorites["classe_abc"] = np.select([part_avant < 0.80, part_avant < 0.95], ["A", "B"], default="C")
    return priorites


def relabel_by_size(labels):
    """Renomme les groupes par taille décroissante (0 = le plus grand)."""
    tailles = np.bincount(labels)
    ordre = np.argsort(-tailles)
    correspondance = {ancien: nouveau for nouveau, ancien in enumerate(ordre)}
    return np.array([correspondance[x] for x in labels])


# ------------------------------------------------------------------- affichage
def setup_plots():
    """Réglages matplotlib / seaborn / pandas communs à tous les notebooks."""
    import warnings
    import matplotlib.pyplot as plt
    import seaborn as sns

    warnings.filterwarnings("ignore")
    plt.rcParams.update({
        "figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
        "axes.titlesize": 12, "axes.titleweight": "bold", "font.size": 10,
    })
    sns.set_palette("deep")
    pd.set_option("display.width", 200)
    pd.set_option("display.max_columns", 40)
