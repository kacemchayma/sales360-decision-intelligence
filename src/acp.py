"""ACP normée, calculée comme dans le cours (cours/Ch4_AHP_ACP.pdf, slides 21 à 41)."""

from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


@dataclass
class ResultatACP:
    valeurs_propres: pd.Series
    vecteurs_propres: pd.DataFrame
    coordonnees: pd.DataFrame
    correlations: pd.DataFrame
    contributions: pd.DataFrame
    cos2: pd.DataFrame

    @property
    def p(self) -> int:
        return len(self.valeurs_propres)

    @property
    def inertie(self) -> pd.DataFrame:
        part = 100 * self.valeurs_propres / self.valeurs_propres.sum()
        return pd.DataFrame({
            "valeur propre": self.valeurs_propres.round(3),
            "% inertie": part.round(1),
            "% cumulé": part.cumsum().round(1),
        })


def acp(donnees: pd.DataFrame, ddof: int = 1) -> ResultatACP:
    """ACP sur variables centrées réduites (matrice des corrélations).

    ddof=1 reproduit la sortie SAS du cours (slide 30), ddof=0 la sortie R princomp (slide 31).
    """
    X = donnees.astype(float)
    if X.isna().any().any():
        raise ValueError(f"Valeurs manquantes dans : {list(X.columns[X.isna().any()])}")
    constantes = list(X.columns[X.std(ddof=ddof) == 0])
    if constantes:
        raise ValueError(f"Variables constantes, impossibles à réduire : {constantes}")

    Z = (X - X.mean()) / X.std(ddof=ddof)
    lam, U = np.linalg.eigh(np.corrcoef(Z.values, rowvar=False))
    ordre = np.argsort(lam)[::-1]
    lam, U = lam[ordre], U[:, ordre]
    # Le signe d'un vecteur propre est arbitraire : on oriente chaque axe pour que ses coefficients soient majoritairement positifs.
    U = U * np.where(U.sum(axis=0) < 0, -1, 1)

    axes = [f"Axe {k + 1}" for k in range(len(lam))]
    C = Z.values @ U
    carres = C ** 2

    return ResultatACP(
        valeurs_propres=pd.Series(lam, index=axes),
        vecteurs_propres=pd.DataFrame(U, index=X.columns, columns=axes),
        coordonnees=pd.DataFrame(C, index=X.index, columns=axes),
        correlations=pd.DataFrame(U * np.sqrt(np.clip(lam, 0, None)), index=X.columns, columns=axes),
        contributions=pd.DataFrame(100 * carres / carres.sum(axis=0), index=X.index, columns=axes),
        cos2=pd.DataFrame(carres / carres.sum(axis=1, keepdims=True), index=X.index, columns=axes),
    )


def kaiser(res: ResultatACP) -> int:
    """Nombre d'axes dont la valeur propre dépasse la moyenne (= 1 en ACP normée)."""
    return int((res.valeurs_propres > res.valeurs_propres.mean()).sum())


def eboulis(res: ResultatACP, ax=None):
    ax = ax or plt.subplots(figsize=(7, 4))[1]
    rangs = np.arange(1, res.p + 1)
    ax.bar(rangs, res.valeurs_propres.values, color="#4C72B0")
    ax.axhline(res.valeurs_propres.mean(), color="#C44E52", linestyle="--", label="Kaiser (moyenne)")
    for r, part in zip(rangs, res.inertie["% inertie"]):
        ax.annotate(f"{part:.0f}%", (r, res.valeurs_propres.iloc[r - 1]), ha="center", va="bottom", fontsize=9)
    ax.set(xticks=rangs, xlabel="Axe", ylabel="Valeur propre", title="Éboulis des valeurs propres")
    ax.legend()
    return ax


def cercle_correlations(res: ResultatACP, axes=(1, 2), ax=None):
    a, b = (f"Axe {k}" for k in axes)
    ax = ax or plt.subplots(figsize=(6, 6))[1]
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color="grey"))
    ax.axhline(0, color="grey", lw=0.5)
    ax.axvline(0, color="grey", lw=0.5)
    for var, (x, y) in res.correlations[[a, b]].iterrows():
        ax.annotate("", xy=(x, y), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="#C44E52"))
        ax.text(x * 1.08, y * 1.08, var, ha="center", va="center", fontsize=9)
    inertie = res.inertie["% inertie"]
    ax.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), aspect="equal",
           xlabel=f"{a} ({inertie[a]:.1f}%)", ylabel=f"{b} ({inertie[b]:.1f}%)",
           title="Cercle des corrélations")
    return ax


def plan_individus(res: ResultatACP, axes=(1, 2), groupes=None, etiqueter=0, ax=None):
    """Nuage des individus. `etiqueter=True` nomme tout le monde, un entier n nomme les n plus contributeurs."""
    a, b = (f"Axe {k}" for k in axes)
    ax = ax or plt.subplots(figsize=(8, 6))[1]
    coord = res.coordonnees[[a, b]]
    couleurs = None if groupes is None else pd.Series(groupes, index=coord.index).astype("category").cat.codes
    if couleurs is None:
        ax.scatter(coord[a], coord[b], s=14, alpha=0.7)
    else:
        nuage = ax.scatter(coord[a], coord[b], c=couleurs, cmap="tab10", s=14, alpha=0.7)
        ax.legend(*nuage.legend_elements(), title="Groupe", fontsize=8)
    ax.axhline(0, color="grey", lw=0.5)
    ax.axvline(0, color="grey", lw=0.5)
    if etiqueter is True:
        a_nommer = coord.index
    elif etiqueter:
        a_nommer = res.contributions[[a, b]].sum(axis=1).nlargest(int(etiqueter)).index
    else:
        a_nommer = []
    for nom in a_nommer:
        ax.annotate(str(nom), coord.loc[nom], fontsize=8, xytext=(3, 3), textcoords="offset points")
    inertie = res.inertie["% inertie"]
    ax.set(xlabel=f"{a} ({inertie[a]:.1f}%)", ylabel=f"{b} ({inertie[b]:.1f}%)", title="Plan des individus")
    return ax


def interpretation_axe(res: ResultatACP, axe: int = 1) -> dict:
    """Tableau « - / + » du cours pour un axe, avec ses deux seuils.

    Individus retenus si |c_ik| > sqrt(λ_k), variables retenues si |u_jk| > 1/sqrt(p).
    """
    nom = f"Axe {axe}"
    seuil_ind = float(np.sqrt(res.valeurs_propres[nom]))
    seuil_var = float(1 / np.sqrt(res.p))
    c = res.coordonnees[nom]
    u = res.vecteurs_propres[nom]
    return {
        "seuil individus": round(seuil_ind, 3),
        "seuil variables": round(seuil_var, 3),
        "individus -": list(c[c < -seuil_ind].sort_values().index),
        "individus +": list(c[c > seuil_ind].sort_values(ascending=False).index),
        "variables -": list(u[u < -seuil_var].sort_values().index),
        "variables +": list(u[u > seuil_var].sort_values(ascending=False).index),
    }


def individus_dominants(res: ResultatACP, nb_axes: int = 2, seuil_pct: float = 25.0) -> pd.DataFrame:
    """Individus qui pèsent à eux seuls plus de `seuil_pct` % d'un des axes retenus (à regarder avec prudence, slide 28)."""
    contrib = res.contributions.iloc[:, :nb_axes]
    return contrib[(contrib > seuil_pct).any(axis=1)].round(1)
