# Sales Intelligence 360° — ventes décembre 2019

Le projet est découpé en notebooks courts, un par personne, qui s'échangent des fichiers CSV.
La répartition des rôles est dans [`ORGANISATION.md`](ORGANISATION.md).

## Arborescence

```
data/
  raw/ventes.csv              données brutes (non modifiées)
  processed/                  fichiers d'échange, écrits par les notebooks
src/
  ventes_lib.py               code partagé : chemins, variables, préparation log + standardisation, ABC
notebooks/
  01_cleaning.ipynb           Rayan     qualité, nettoyage, variables par article
  02_EDA.ipynb                Rayan     distributions, temps, clients, Pareto, corrélations
  03_ACP.ipynb                Kerrian   ACP, contributions, cercle des corrélations
  04_clusters.ipynb           Hugo      K-means, validation, anomalies, segmentation réduite
  05_prediction.ipynb         Merouane  revente et quantités (backtest), diagnostic des remises
  05b_prescription.ipynb      Merouane  classes ABC, carte valeur x régularité, actions
app/
  app.py                      point d'entrée Streamlit (40 lignes)
  loaders.py  context.py      lecture + contrôles, filtres de la barre latérale
  ui.py  style.css            utilitaires d'affichage, thème
  tabs/                       overview.py, discover.py, anticipate.py, decision_lab.py
run_pipeline.py               exécute 01 -> 05b de bout en bout
```

## Lancer

```bash
pip install -r requirements.txt
python run_pipeline.py              # régénère data/processed/ (ou un seul notebook : python run_pipeline.py 04)
streamlit run app/app.py
```

Ordre de dépendance : `01 → 03 → 04 → 05b`, `01 → 05`, puis `app`. `02` ne produit aucun fichier.

## D'où vient chaque notebook (cellules de l'ancien notebook unique, numérotées à partir de 0)

| Nouveau notebook | Cellules d'origine |
|---|---|
| `01_cleaning` | 4 à 12 (qualité, nettoyage), 25 à 30 (variables par article), 36 à 38 (sensibilité aux doublons) |
| `02_EDA` | 13 à 24 (distributions, temps, clients, Pareto), 31 à 35 (log, corrélations) |
| `03_ACP` | 59 et 60, plus le cercle des corrélations et les trois exports (nouveau) |
| `04_clusters` | 39 à 58 (Tâche 1.1 : K, K-means, stabilité, anomalies), 61 à 64 (Tâche 1.2 : 5 variables) |
| `05_prediction` | 70 à 83 (revente, backtest, quantités, liste d'action, remises) |
| `05b_prescription` | 65 à 69 (ABC, KPI), 84 à 87 (table décisionnelle, export) |

## Ce qui a changé par rapport au notebook unique

- Le code des cellules est conservé ; seuls les passages qui lisaient des variables globales (`d`, `f`, `profils`, `an`...) lisent maintenant un fichier d'échange.
- La préparation « log1p + standardisation » et les classes ABC, qui étaient recopiées à plusieurs endroits, sont dans `src/ventes_lib.py`.
- Les profils de 12 variables (ancienne cellule 42) sont lus dans `articles.csv` au lieu d'être recalculés : mêmes valeurs.
- La carte ACP de `04_clusters` lit `acp_articles.csv` (écrit par `03_ACP`) au lieu de refaire une ACP.
- Nouveau : `acp_*.csv`, `clusters.csv`, `predictions.csv`, `recommandations.csv` (avec `priorite` et `justification`), tels que décrits dans `ORGANISATION.md`.
- L'app lit `data/processed/` (`ventes_propres.csv`, `recommandations.csv`, `predictions.csv`, backtests) au lieu des CSV placés à côté d'`app.py`. Son comportement et ses textes sont inchangés.

## Vérification

Les notebooks ont été exécutés de bout en bout et comparés aux exports de l'ancien notebook :
`recommandations` (segments, anomalies, ABC, actions), `predictions` et `diagnostic_remise` sont identiques.
Les scores de backtest et l'importance par permutation diffèrent de 0,001 environ : variation numérique d'une
version de scikit-learn à l'autre, sans effet sur les conclusions.
