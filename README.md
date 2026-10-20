# Analyse des ventes d'un site e-commerce

TP d'algorithmes d'analyse de données, M2 Informatique, Université de Lorraine (dataset 3, ventes).

On analyse environ 10 000 ventes de décembre 2019 (1 361 articles, 13 secteurs clients) pour décrire les profils d'articles, trouver des groupes et des cas particuliers (tâche 1), puis aider à piloter le catalogue (tâche 2 : prédiction de la revente, priorités commerciales, tableau de bord et assistant).

- Énoncé : [`enonce/Dataset3_ventes.pdf`](enonce/Dataset3_ventes.pdf)
- Cadrage du projet : [`enonce/Projet_Ventes_ACP_LLM_Agents_Automatisation.pdf`](enonce/Projet_Ventes_ACP_LLM_Agents_Automatisation.pdf)
- Cours (ACP et AHP) : [`cours/Ch4_AHP_ACP.pdf`](cours/Ch4_AHP_ACP.pdf)

## Équipe

| Qui | Partie | Fichiers |
|---|---|---|
| Rayan Slimani | nettoyage, variables par article, analyse descriptive | `notebooks/01_cleaning`, `notebooks/02_EDA` |
| Kerrian Gresnel | ACP | `notebooks/03_ACP` |
| Hugo Morlet | groupes (K-means) et cas particuliers | `notebooks/04_clusters` |
| Merouane Meddad | prédiction de la revente | `notebooks/05_prediction` |
| Chaïma Kacem | priorités commerciales, tableau de bord, assistant | `notebooks/05b_prescription`, `app/` |

## Organisation du dépôt

```
data/raw/ventes.csv      les données d'origine
data/processed/          les résultats de chaque notebook, lus par le suivant
notebooks/               un notebook par étape
src/ventes_lib.py        les fonctions communes (chargement, préparation, classes ABC)
app/                     le tableau de bord Streamlit et l'assistant
run_pipeline.py          exécute tous les notebooks dans l'ordre
```

Les notebooks s'enchaînent en échangeant des fichiers de `data/processed/` :

| Notebook | Lit | Écrit |
|---|---|---|
| `01_cleaning` | `data/raw/ventes.csv` | `ventes_propres.csv`, `articles.csv` |
| `02_EDA` | `ventes_propres.csv`, `articles.csv` | rien (graphiques et commentaires) |
| `03_ACP` | `articles.csv` | `acp_articles.csv`, `acp_axes.csv`, `acp_variables.csv` |
| `04_clusters` | `articles.csv`, `acp_*.csv` | `clusters.csv` |
| `05_prediction` | `ventes_propres.csv` | `predictions.csv`, `backtest_*.csv`, `importance_variables.csv`, `diagnostic_remise.csv` |
| `05b_prescription` | `ventes_propres.csv`, `articles.csv`, `clusters.csv` | `recommandations.csv`, `priorisation_articles_abc.csv` |

Quand un fichier change, ceux qui le lisent relancent leur notebook. Chacun ne modifie que ses fichiers pour éviter les conflits Git.

## Installation

Python 3.12 conseillé.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Utilisation

```bash
python run_pipeline.py             # exécute les notebooks 01 à 05b (environ 2 minutes)
python run_pipeline.py 04          # ou un seul notebook
streamlit run app/app.py           # tableau de bord
```

Les résultats déjà calculés sont dans `data/processed/` : le tableau de bord marche sans relancer les notebooks.

### Assistant

La page « Assistant IA » du tableau de bord interroge les résultats en langage naturel avec l'API Groq. Elle a besoin d'une clé personnelle : créer un fichier `.env` à la racine (déjà ignoré par Git) avec

```
GROQ_API_KEY=votre_cle
GROQ_MODEL=openai/gpt-oss-120b
```

`GROQ_MODEL` est facultatif ; il faut un modèle accessible avec votre compte Groq. Sans clé, le reste du tableau de bord fonctionne. L'assistant ne calcule rien : il appelle des fonctions Python qui lisent les fichiers de `data/processed/`, puis il rédige sa réponse.

## Les données

`data/raw/ventes.csv` : 9 999 ventes, séparateur `;`, dates au format jour/mois/année.

| Colonne | Contenu |
|---|---|
| `article` | identifiant de l'article |
| `date` | date de la vente (13 au 31 décembre 2019, 12 jours) |
| `client secteur1` | secteur client (13 valeurs) |
| `Quantite` | quantité vendue |
| `PU net` | prix unitaire net |
| `remise` | remise appliquée (%) |

Les 3 225 lignes en double sont gardées : sans numéro de commande, deux lignes identiques peuvent être deux ventes différentes. `01_cleaning` vérifie que les résultats ne changent pas sans elles.

## Limites

- Seulement 12 jours de ventes : la prédiction reste exploratoire.
- Pas de marge ni de stock dans les données : les recommandations sont des pistes à vérifier, pas des décisions.
- La colonne client contient 13 secteurs, pas des clients individuels.
