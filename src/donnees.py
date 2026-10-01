"""Chargement des données du TP."""

from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parents[1]
VENTES = RACINE / "data" / "raw" / "ventes.csv"
EXEMPLE_COURS = RACINE / "data" / "raw" / "exemple_cours_crimes.csv"

COLONNES = {
    "article": "article",
    "date": "date",
    "client secteur1": "client",
    "Quantite": "quantite",
    "PU net": "pu_net",
    "remise": "remise",
}


def charger_ventes(chemin: Path = VENTES) -> pd.DataFrame:
    """Une ligne par vente. L'identifiant article est gardé en texte : c'est un nom, pas une quantité."""
    df = pd.read_csv(chemin, sep=";").rename(columns=COLONNES)
    df["article"] = df["article"].astype(str)
    df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y")
    df["client"] = df["client"].astype("category")
    return df


def charger_exemple_cours(chemin: Path = EXEMPLE_COURS) -> pd.DataFrame:
    """Les 20 États et 6 délits de la slide 22 du cours."""
    return pd.read_csv(chemin, index_col="etat")
