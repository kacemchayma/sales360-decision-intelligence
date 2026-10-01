"""Classification des individus, à lancer sur les coordonnées de l'ACP."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import dendrogram, fcluster, linkage
from sklearn.cluster import KMeans


def cah(coordonnees: pd.DataFrame, methode: str = "ward"):
    return linkage(coordonnees.values, method=methode)


def dendrogramme(liens, ax=None, feuilles: int = 30):
    ax = ax or plt.subplots(figsize=(10, 4))[1]
    dendrogram(liens, truncate_mode="lastp", p=feuilles, ax=ax, color_threshold=None)
    ax.set(title="Dendrogramme (CAH)", ylabel="Distance d'agrégation")
    return ax


def couper(liens, k: int, index) -> pd.Series:
    return pd.Series(fcluster(liens, k, criterion="maxclust"), index=index, name="groupe")


def coude_kmeans(coordonnees: pd.DataFrame, k_max: int = 10, ax=None, graine: int = 0):
    ks = range(1, k_max + 1)
    inerties = [KMeans(k, n_init=10, random_state=graine).fit(coordonnees.values).inertia_ for k in ks]
    ax = ax or plt.subplots(figsize=(6, 4))[1]
    ax.plot(list(ks), inerties, marker="o")
    ax.set(xlabel="Nombre de groupes k", ylabel="Inertie intra-groupe", title="Méthode du coude (k-means)")
    return ax


def kmeans(coordonnees: pd.DataFrame, k: int, graine: int = 0) -> pd.Series:
    etiquettes = KMeans(k, n_init=10, random_state=graine).fit_predict(coordonnees.values)
    return pd.Series(etiquettes + 1, index=coordonnees.index, name="groupe")


def profil_groupes(donnees: pd.DataFrame, groupes: pd.Series) -> pd.DataFrame:
    """Moyenne de chaque variable par groupe, avec l'effectif."""
    profil = donnees.groupby(groupes).mean(numeric_only=True)
    profil.insert(0, "effectif", groupes.value_counts().sort_index())
    return profil.round(2)
