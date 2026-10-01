# TP Analyse de données : Dataset 3, ventes

M2 Informatique, Université de Lorraine. Matière : Algorithmes d'analyse de données.

Analyse d'environ 10 000 ventes d'un site de e-commerce pour comprendre les profils des articles vendus (ACP, classification), puis une analyse au choix.

- Énoncé : [`enonce/Dataset3_ventes.pdf`](enonce/Dataset3_ventes.pdf)
- Cours (AHP et ACP) : [`cours/Ch4_AHP_ACP.pdf`](cours/Ch4_AHP_ACP.pdf)

## Équipe

Hugo Morlet, Chaïma Kacem, Rayan Slimani, Kerrian, Merouane Meddad.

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

Ouvrir ensuite le dossier dans VS Code ou Antigravity (extensions Python et Jupyter), ouvrir un notebook et choisir le noyau **.venv**. Les notebooks marchent aussi avec `jupyter lab` si on préfère.

## Organisation

| Dossier | Contenu |
|---|---|
| `notebooks/` | le travail, un notebook par étape |
| `src/` | les fonctions communes (chargement, ACP, classification) |
| `data/raw/` | les données d'origine, à ne pas modifier |
| `data/processed/` | les tableaux préparés, si on en sauvegarde |
| `figures/` | les graphiques gardés pour le rapport |
| `rapport/` | le rendu final |

| Notebook | Rôle |
|---|---|
| `00_exemple_cours_crimes` | L'exemple du cours refait avec nos fonctions, mêmes chiffres que les slides. À lire en premier pour revoir la méthode. |
| `01_exploration` | Comprendre les données, repérer les anomalies, décider quoi en faire. |
| `02_tache1_acp` | Tâche 1 : profils d'articles, ACP, interprétation, groupes et cas particuliers, puis question 2. |
| `03_tache2_libre` | Tâche 2 : besoin d'analyse au choix. |

Les cases **Interprétation**, **Groupes identifiés** et **Réponse** des notebooks sont à rédiger.

## Les données

`data/raw/ventes.csv` : séparateur `;`, 9 999 ventes, 6 colonnes, renommées au chargement par `charger_ventes()` :

| Colonne d'origine | Nom dans le code | Contenu |
|---|---|---|
| article | `article` | identifiant (texte), 1 361 articles différents |
| date | `date` | 12 jours, du 13 au 31 décembre 2019 |
| client secteur1 | `client` | 13 valeurs : Client_A à Client_L et EXPORT |
| Quantite | `quantite` | médiane 1, maximum 568 : très asymétrique |
| PU net | `pu_net` | prix unitaire net |
| remise | `remise` | en %, 13 valeurs distinctes |

À trancher ensemble pendant l'exploration :
- 3 225 lignes sont strictement identiques à une autre : vraies ventes répétées ou doublons ?
- 28 ventes ont un prix unitaire à 0.
- L'énoncé demande des profils d'**articles** : il faut regrouper les ventes par article et traduire date et client en nombres avant l'ACP.

## Les fonctions (`src/`)

`acp.py` suit la méthode du cours : variables centrées réduites, matrice des corrélations, vecteurs propres. Vérifié sur l'exemple du cours (notebook `00`).

| Fonction | Ce qu'elle donne | Slides |
|---|---|---|
| `acp(tableau)` | valeurs propres, vecteurs propres, coordonnées, corrélations, contributions, cos² | 21 |
| `res.inertie` | part d'information de chaque axe | 23 |
| `eboulis(res)`, `kaiser(res)` | choix du nombre d'axes (coude, Kaiser) | 23-24 |
| `cercle_correlations(res)` | les variables sur un plan | 26, 40 |
| `plan_individus(res, groupes=..., etiqueter=...)` | les individus sur un plan | 26, 40 |
| `interpretation_axe(res, k)` | tableau - / + avec les seuils √λₖ (individus) et 1/√p (variables) | 28 à 39 |
| `individus_dominants(res)` | individus qui pèsent plus de 25 % d'un axe | 28 |

`groupes.py` : `cah`, `dendrogramme`, `couper`, `coude_kmeans`, `kmeans`, `profil_groupes`, à lancer sur les coordonnées des axes retenus.

`donnees.py` : `charger_ventes()`, `charger_exemple_cours()`.

## Travailler à plusieurs

Les notebooks se fusionnent mal quand deux personnes modifient le même en même temps. Pour l'éviter :

- `git pull` avant de commencer ;
- se répartir les notebooks, ou travailler chacun sur une copie (`02_tache1_acp_rayan.ipynb`) puis regrouper ;
- les fonctions réutilisables vont dans `src/`, pas copiées d'un notebook à l'autre ;
- commits courts et fréquents.
