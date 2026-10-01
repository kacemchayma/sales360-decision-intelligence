# TP Analyse de données : Dataset 3, ventes

M2 Informatique, Université de Lorraine. Matière : Algorithmes d'analyse de données.

Système d'analyse et d'optimisation des ventes d'un site de e-commerce : profils d'articles, ACP, clustering et cas particuliers pour la Tâche 1 ; prédiction, recommandations, assistant LLM et dashboard pour la Tâche 2.

- Énoncé : [`enonce/Dataset3_ventes.pdf`](enonce/Dataset3_ventes.pdf)
- Cadrage du projet (pipeline, répartition, livrables) : [`enonce/Projet_Ventes_ACP_LLM_Agents_Automatisation.pdf`](enonce/Projet_Ventes_ACP_LLM_Agents_Automatisation.pdf)
- Cours (AHP et ACP) : [`cours/Ch4_AHP_ACP.pdf`](cours/Ch4_AHP_ACP.pdf)

## Qui fait quoi

| # | Qui | Partie | Ses fichiers |
|---|---|---|---|
| 1 | Rayan Slimani | Données, qualité, variables par article, analyse descriptive | `notebooks/01_cleaning`, `notebooks/02_EDA` |
| 2 | Kerrian | ACP | `notebooks/03_ACP` |
| 3 | Hugo Morlet | Clustering et cas particuliers | `notebooks/04_clusters` |
| 4 | Merouane Meddad | Prédiction et prescription | `notebooks/05_prediction` |
| 5 | Chaïma Kacem | LLM, agents, automatisation, dashboard | `app/` |

**Dépendances, fichiers d'échange et règles de travail : [`ORGANISATION.md`](ORGANISATION.md).**

Les notebooks sont des squelettes : les étapes viennent du cadrage, le code et les interprétations sont à écrire.

## Installation

Python 3.12 conseillé.

Avec [uv](https://docs.astral.sh/uv/) :

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -r requirements.txt
```

Ou avec pip :

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

Ouvrir ensuite le dossier dans VS Code ou Antigravity (extensions Python et Jupyter), ouvrir un notebook et choisir le noyau **.venv**. Les notebooks marchent aussi avec `jupyter lab`.

Le dashboard se lance depuis la racine, environnement activé : `streamlit run app/app.py`.

## Arborescence

| Dossier | Contenu |
|---|---|
| `notebooks/` | un notebook par étape du pipeline, chacun à son responsable |
| `app/` | dashboard Streamlit, assistant LLM, automatisation |
| `data/raw/` | `ventes.csv` d'origine, à ne jamais modifier |
| `data/processed/` | les fichiers d'échange entre membres |
| `figures/` | les graphiques gardés pour le rapport |
| `rapport/` | le rapport final et la présentation |
| `enonce/`, `cours/` | le sujet, le cadrage, le cours |

## Les données

`data/raw/ventes.csv` : 9 999 ventes, séparateur `;`, dates au format jour/mois/année.

| Colonne | Contenu |
|---|---|
| `article` | identifiant de l'article vendu |
| `date` | date de vente |
| `client secteur1` | identifiant client |
| `Quantite` | quantité du produit vendu |
| `PU net` | prix unitaire net |
| `remise` | remise appliquée |
