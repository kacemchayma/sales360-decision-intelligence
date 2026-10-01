"""Préparation commune des données. Responsable : Hugo.

Tant que l'étape 0 n'est pas tranchée (DECISIONS.md), tout le monde travaille sur
`profils_provisoires()`. Ensuite, chacun remplace cet appel par `profils_articles()`
ou `profils_etendus()`, sans rien changer d'autre dans son notebook.
"""

import pandas as pd

from .donnees import charger_ventes


def profils_provisoires(ventes: pd.DataFrame | None = None) -> pd.DataFrame:
    """Une ligne par article, calculée sur les ventes brutes : doublons et prix à 0 ne sont pas encore traités."""
    v = charger_ventes() if ventes is None else ventes
    return v.groupby("article").agg(
        nb_ventes=("article", "size"),
        quantite_totale=("quantite", "sum"),
        remise_moyenne=("remise", "mean"),
        pu_moyen=("pu_net", "mean"),
        nb_clients=("client", "nunique"),
        nb_jours=("date", "nunique"),
    )


def ventes_propres() -> pd.DataFrame:
    raise NotImplementedError("À écrire après l'étape 0 : traitement des doublons et des prix à 0 (voir DECISIONS.md).")


def profils_articles() -> pd.DataFrame:
    """Tableau de la question 1.1 : date, client, quantité et remise traduits en colonnes numériques."""
    raise NotImplementedError("À écrire après l'étape 0 : colonnes fixées dans DECISIONS.md.")


def profils_etendus() -> pd.DataFrame:
    """Profils d'articles avec toutes les caractéristiques utiles (prix, chiffre d'affaires...), pour la 1.2 et la Tâche 2."""
    raise NotImplementedError("À écrire après l'étape 0 : colonnes fixées dans DECISIONS.md.")
