# Organisation du travail

Le détail du dépôt (arborescence, lancement, correspondance avec l'ancien notebook unique) est dans [`README.md`](README.md).

## Qui fait quoi

| # | Qui | Rôle | Livrables | Étapes du pipeline | Répond à |
|---|---|---|---|---|---|
| 1 | **Rayan** | Data / EDA : nettoyage, qualité, variables par article, descriptif | `01_cleaning`, `02_EDA` | 1 et 2 | la base de tout le reste ; le niveau descriptif de la Tâche 2 |
| 2 | **Kerrian** | ACP : standardisation, variance, contributions, cercle des corrélations | `03_ACP` | 3 | question 1.2 : les caractéristiques qui décrivent le mieux |
| 3 | **Hugo** | Clustering : K-Means, silhouette, anomalies, comparaison avant / après ACP | `04_clusters` | 4 | questions 1.1 et 1.2 : groupes et cas particuliers |
| 4 | **Merouane** | Prédiction : problématique prédictive, validation et évaluation | `05_prediction` | 5 | Tâche 2 : analyse prédictive |
| 5 | **Chaïma** | Prescription et IA / intégration : priorités commerciales, LLM, agents, automatisation, dashboard | `05b_prescription`, `app/` | 6 à 8 | Tâche 2 : recommandations, assistant et démonstration finale |

## Les dépendances

```mermaid
flowchart LR
  R1["1 · Rayan<br>01_cleaning"] -- articles.csv --> K["2 · Kerrian<br>03_ACP"]
  R1 -- articles.csv --> H["3 · Hugo<br>04_clusters"]
  R1 -- "ventes_propres.csv, articles.csv" --> M["4 · Merouane<br>05_prediction"]
  R1 --> R2["1 · Rayan<br>02_EDA"]
  K -- acp_articles.csv --> H
  H -- clusters.csv --> M
  M -- predictions.csv --> C
  H -- clusters.csv --> C
  R1 -- articles.csv --> C
  R1 --> C["5 · Chaïma<br>app/"]
  K --> C
  H --> C
  C -- recommandations.csv --> APP["Dashboard et assistant LLM"]
```

## Les fichiers d'échange

Tous dans `data/processed/`, poussés sur le dépôt (`python run_pipeline.py` les régénère). Une ligne par article, avec `article` en index, sauf `ventes_propres.csv` (une ligne par vente) et les deux petits fichiers de l'ACP.

| Fichier | Écrit par | Contenu | Lu par |
|---|---|---|---|
| `ventes_propres.csv` | Rayan | les ventes après nettoyage | Rayan (EDA), Merouane, Chaïma |
| `articles.csv` | Rayan | les variables numériques de chaque article | Kerrian, Hugo, Merouane, Chaïma |
| `acp_articles.csv` | Kerrian | les coordonnées sur les axes retenus : `PC1`, `PC2`... | Hugo, Chaïma |
| `acp_axes.csv` | Kerrian | variance expliquée et cumulée de chaque axe | Chaïma |
| `acp_variables.csv` | Kerrian | corrélations et contributions des variables aux axes | Chaïma |
| `clusters.csv` | Hugo | `cluster_origine`, `cluster_acp`, `anomalie` (0 ou 1) | Merouane, Chaïma |
| `predictions.csv` | Merouane (`05_prediction`) | `prediction` (= `proba_revente`), `qte_prevue`, `classe_abc`, `priorite` | Chaïma |
| `recommandations.csv` | Chaïma (`05b_prescription`) | `priorite`, `action`, `justification`, plus les colonnes lues par l'app (`classe_ABC`, `segment_complet`, `ca_observe`...) | Chaïma |
| `backtest_*.csv`, `importance_variables.csv`, `diagnostic_remise.csv` | Merouane (`05_prediction`) | résultats de validation affichés dans l'onglet « Anticipate » | Chaïma |

Le code partagé (chargement, liste des variables, préparation log + standardisation, classes ABC) est dans `src/ventes_lib.py` : le modifier, c'est modifier ce que lisent tous les notebooks, donc on prévient.

Le responsable d'un fichier peut y ajouter des colonnes ; s'il en renomme ou en retire une, il prévient ceux qui le lisent.

## Qui commence quoi, tout de suite

- **Rayan** démarre sur les ventes brutes. Sa priorité : pousser une première version de `articles.csv` dès qu'elle tient debout, même incomplète, car trois personnes l'attendent. Il l'améliore ensuite et fait l'EDA.
- **Kerrian** et **Hugo** écrivent leur code dès cette première version. Hugo commence par la question 1.1 et les anomalies, puis passe à l'espace ACP quand Kerrian pousse `acp_articles.csv`.
- **Merouane** cadre sa problématique prédictive sur `data/raw/ventes.csv` en attendant `ventes_propres.csv`.
- **Chaïma** prend en charge `05b_prescription.ipynb` à partir des résultats d’articles, de clusters et de prédiction, puis intègre `recommandations.csv` au dashboard et à l’assistant LLM.

## Les règles

- **Chacun ne modifie que ses fichiers.** Les notebooks se fusionnent mal dans Git.
- **`git pull` avant de commencer**, commits courts et fréquents, et on pousse ses fichiers d'échange.
- **Chaque notebook tourne de bout en bout** (« Restart » puis « Run All ») et écrit ses fichiers d'échange. C'est ce qui permet à Chaïma d'automatiser la chaîne 01 → 05b.
- **Quand un fichier d'échange change**, ceux qui le lisent relancent leur notebook.
- **Chacun rédige ses interprétations** dans les cases de son notebook ; le rapport reprend ces textes.
- **Les chiffres viennent des notebooks.** Le LLM explique les résultats calculés, il n'invente aucune valeur (cadrage, section 9.1).
- **La clé d'API LLM va dans un fichier `.env`** à la racine, ignoré par Git, jamais dans le code ni dans un notebook.

## À décider ensemble

- La date et le format du rendu (rapport, présentation orale).
- Qui assemble le rapport et la présentation : le cadrage ne l'attribue à personne.
- L'API LLM de l'assistant, et qui fournit la clé (elle peut être payante).
