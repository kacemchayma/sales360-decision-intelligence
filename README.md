# SALES INTELLIGENCE 360°

### Beyond the Dashboard. Into Intelligence.

**Python Computes. AI Explains. Humans Decide.**

> **See deeper. Think ahead. Decide with clarity.**

TP d'algorithmes d'analyse de données — **Master 2 Informatique, Université de Lorraine**  
Dataset 3 — Ventes e-commerce, décembre 2019.

**Sales Intelligence 360°** analyse **9 999 lignes de ventes**, **1 361 articles** et **13 secteurs clients**, sur **12 dates observées**. Le projet permet de décrire les profils d'articles, identifier les groupes et cas atypiques (tâche 1), puis explorer les reventes et les priorités commerciales dans un dashboard Streamlit avec assistant IA (tâche 2).

**Documents du projet :**
- [Énoncé — Dataset 3](enonce/Dataset3_ventes.pdf)
- [Cadrage du projet](enonce/Projet_Ventes_ACP_LLM_Agents_Automatisation.pdf)
- [Cours — ACP et AHP](cours/Ch4_AHP_ACP.pdf)

---

## Vue d'ensemble

| Dimension | Objectif | Méthodes / Interface |
|---|---|---|
| **Descriptive** | Observer les volumes et la concentration commerciale | EDA, KPI, ABC |
| **Diagnostic** | Comprendre les profils et identifier les cas particuliers | ACP, K-Means, IQR, Isolation Forest |
| **Predictive** | Estimer la revente future des articles | Régression logistique, Random Forest, Gradient Boosting |
| **Prescriptive** | Transformer les résultats en pistes d'action | ABC, valeur × régularité, KPI de suivi |

Le **dashboard Streamlit** rassemble quatre espaces : **Performance**, **Insights**, **Forecast** et **Strategy Lab**. Une page **AI Sales Copilot** permet d'interroger les résultats par l'API Groq et le Tool Calling.

---

## PRODUCT SHOWCASE | See It in Action

*A visual journey through the four pillars of analytics and AI-powered decision intelligence.*

### The Decision Intelligence Cockpit

Une interface unifiée offrant une vision synthétique des performances commerciales et un accès aux quatre dimensions analytiques.

<img width="900" alt="Sales Intelligence 360 - Decision Intelligence Cockpit" src="https://github.com/user-attachments/assets/304d05d7-6848-4670-a27b-9f9dac59729f" />

### 01 - Descriptive Intelligence | Performance

Visualisation des ventes, évolution du montant net observé, répartition des clients et concentration commerciale.

<img width="900" alt="Descriptive Intelligence - Sales Performance and Commercial KPIs" src="https://github.com/user-attachments/assets/e2d5da21-7a58-4748-8367-fdc42ca8037b" />

### 02 - Diagnostic Intelligence | Insights

Exploration de la segmentation, des résultats ACP et des anomalies pour comprendre les profils d'articles.

<img width="900" alt="Diagnostic Intelligence - PCA Clustering and Anomaly Detection" src="https://github.com/user-attachments/assets/31d8d8b1-2e69-41e6-8a8f-98461b2ab00b" />

### 03 - Predictive Intelligence | Forecast

Présentation des résultats prédictifs, des métriques d'évaluation et des limites méthodologiques des modèles.

<img width="900" alt="Predictive Intelligence - Model Validation and Forecast Analytics" src="https://github.com/user-attachments/assets/9a718cca-5006-45cb-93c6-79488c054a9e" />

### 04 - Prescriptive Intelligence | Strategy Lab

Exploration des priorités commerciales grâce à des indicateurs, des visualisations et des pondérations interactives.

<img width="900" alt="Prescriptive Intelligence - Strategy Lab and Commercial Prioritization" src="https://github.com/user-attachments/assets/cb6f8311-8fdd-4d30-af03-02959565260a" />

### AI Sales Copilot | Powered by Groq

Assistant conversationnel permettant d'interroger les résultats du pipeline, d'explorer les articles et d'obtenir des explications contextualisées à partir des données disponibles.

<img width="900" alt="AI Sales Copilot - Groq Conversational Analytics and Explainable Results" src="https://github.com/user-attachments/assets/8f550658-6efc-419a-8ea6-605b08f83289" />

---

## Équipe

| Membre | Responsabilité | Notebooks / Dossier |
|---|---|---|
| Rayan Slimani | Nettoyage, variables par article, analyse descriptive | `notebooks/01_cleaning.ipynb`, `notebooks/02_EDA.ipynb` |
| Kerrian Gresnel | Analyse en composantes principales | `notebooks/03_ACP.ipynb` |
| Hugo Morlet | K-Means et détection d'anomalies | `notebooks/04_clusters.ipynb` |
| Merouane Meddad | Prédiction de la revente | `notebooks/05_prediction.ipynb` |
| Chaïma Kacem | Prescription, tableau de bord et assistant IA | `notebooks/05b_prescription.ipynb`, `app/` |

## Organisation du dépôt

```text
data/raw/ventes.csv           Données d'origine
data/processed/               Sorties échangées entre les notebooks
notebooks/                    Notebooks d'analyse
src/ventes_lib.py             Fonctions communes : chargement, préparation, ABC
app/                          Tableau de bord et assistant Streamlit
run_pipeline.py               Exécution des notebooks dans l'ordre
requirements.txt              Dépendances Python
```

### Pipeline et échanges de fichiers

| Notebook | Entrées | Sorties |
|---|---|---|
| `01_cleaning` | `data/raw/ventes.csv` | `ventes_propres.csv`, `articles.csv` |
| `02_EDA` | `ventes_propres.csv`, `articles.csv` | Graphiques et commentaires ; aucun CSV exporté |
| `03_ACP` | `articles.csv` | `acp_articles.csv`, `acp_axes.csv`, `acp_variables.csv` |
| `04_clusters` | `articles.csv`, `acp_*.csv` | `clusters.csv` |
| `05_prediction` | `ventes_propres.csv` | `predictions.csv`, `backtest_*.csv`, `importance_variables.csv`, `diagnostic_remise.csv` |
| `05b_prescription` | `ventes_propres.csv`, `articles.csv`, `clusters.csv` | `recommandations.csv`, `priorisation_articles_abc.csv` |

Les notebooks s'enchaînent grâce aux CSV de `data/processed/`. Lorsqu'un fichier change, relancer les notebooks en aval qui en dépendent. Chaque membre modifie principalement ses propres fichiers afin de limiter les conflits Git.

---

## Installation

**Python 3.12 conseillé.**

```bash
python3 -m venv .venv
source .venv/bin/activate         # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

### Exécuter les analyses et l'application

```bash
python run_pipeline.py            # Exécuter les notebooks 01 à 05b
python run_pipeline.py 04         # Exécuter un notebook spécifique
streamlit run app/app.py          # Lancer le dashboard
```

Les résultats déjà calculés sont stockés dans `data/processed/` : il n'est pas nécessaire de relancer les notebooks pour consulter le tableau de bord si ces exports sont présents.

### Assistant IA — API Groq

La page **Assistant IA** interroge les données analytiques en langage naturel. Créer un fichier `.env` à la racine, non suivi par Git :

```dotenv
GROQ_API_KEY=votre_cle_personnelle
GROQ_MODEL=openai/gpt-oss-120b
```

`GROQ_MODEL` est facultatif ; utiliser un modèle accessible avec votre compte Groq. Sans clé, le tableau de bord reste utilisable, mais l'assistant IA nécessite la connexion API.

**Architecture :** la question de l'utilisateur est traitée par un modèle via Groq. Le modèle peut demander l'exécution d'une fonction Python contrôlée (`rechercher_article`, `comparer_articles`, `analyser_cluster`, `top_articles_prioritaires`, `vue_globale`). Python lit les CSV et renvoie des résultats structurés ; le LLM les explique en français. Il ne se substitue ni aux calculs ni à la validation métier.

**Principe : Python Computes. AI Explains. Humans Decide.**

---

## Données

`data/raw/ventes.csv` : **9 999 lignes**, séparateur `;`, dates au format jour/mois/année.

| Colonne | Contenu |
|---|---|
| `article` | Identifiant de l'article |
| `date` | Date de la vente, entre le 13 et le 31 décembre 2019 ; 12 dates observées |
| `client secteur1` | Secteur client, 13 valeurs distinctes |
| `Quantite` | Quantité vendue |
| `PU net` | Prix unitaire net |
| `remise` | Remise appliquée (%) |

**Qualité :** 3 225 lignes exactement identiques sont conservées, car l'absence d'identifiant unique de commande ne permet pas de conclure qu'il s'agit d'enregistrements erronés. Le notebook `01_cleaning` inclut une analyse de sensibilité à ce choix.

---

## Résultats analytiques — points de repère

| Étape | Résultat observé |
|---|---|
| ACP | Deux axes : **66,8 %** de variance ; cinq axes : **94,2 %** |
| Clustering initial | **3 groupes** : 722 occasionnels, 561 réguliers, 78 gros volumes |
| Anomalies (IQR ∩ Isolation Forest) | **16 articles**, **37,3 %** du montant net observé |
| Prédiction | AUC moyenne **0,699** en régression logistique, contre **0,679** pour la règle de vente récente |
| ABC | **158 articles A** représentent **80,07 %** du montant net observé |
| Prescription | **464 protéger**, **216 enquêter**, **51 développer**, **630 surveiller** |

Les recommandations sont des **pistes d'action à examiner**, non des gains financiers démontrés.

---

## Technologies

**Analyse :** Python, Pandas, NumPy, Matplotlib, scikit-learn, Jupyter Notebooks  
**Application :** Streamlit, Plotly  
**Assistant :** API Groq, LLM, Tool Calling et fonctions analytiques Python  
**Collaboration :** Git et GitHub

## Limites

- Les données ne couvrent que **12 dates de vente** : la prédiction reste exploratoire et ne valide pas une saisonnalité à long terme.
- Les fichiers ne contiennent ni **marges**, ni **coûts**, ni **stocks** : les recommandations n'établissent pas une rentabilité et certaines vérifications exigent des données supplémentaires.
- La colonne « client » correspond à **13 secteurs**, et non à des identifiants individuels de clients.
- Le LLM utilise des outils Python et des CSV produits par le pipeline ; il n'a pas été entraîné spécifiquement sur ces ventes.

---

## Vision

**Sales Intelligence 360° — Beyond the Dashboard. Into Intelligence.**

### See deeper. Think ahead. Decide with clarity.

*Projet universitaire — M2 Informatique, Université de Lorraine.*
