# Sales Intelligence 360° — Assistant IA Groq

Ce guide explique comment installer et lancer **l'assistant IA de Sales Intelligence 360°** sur Windows avec VS Code. L'assistant utilise l'API **Groq** pour expliquer les résultats calculés par le pipeline Python (articles, clusters, anomalies, prédictions, recommandations et ACP). **Les valeurs analytiques proviennent des fichiers CSV ; le LLM ne doit pas inventer de chiffres.**

## 1. Structure attendue

Depuis la racine du dépôt `tp-acp-ventes/` :

```text
tp-acp-ventes/
├── .env                           # Clé Groq : local, jamais sur GitHub
├── .gitignore
├── requirements.txt
├── run_pipeline.py
├── data/
│   ├── raw/ventes.csv
│   └── processed/                 # Exports produits par les notebooks
│       ├── articles.csv
│       ├── clusters.csv
│       ├── predictions.csv
│       ├── recommandations.csv
│       ├── acp_articles.csv
│       ├── acp_axes.csv
│       └── acp_variables.csv
└── app/
    ├── app.py                    # Dashboard + bouton jaune de chat
    ├── context.py
    ├── loaders.py
    ├── ui.py
    ├── style.css
    ├── tabs/                     # Les 4 vues métier existantes
    ├── llm/
    │   └── assistant.py          # Groq, outils Python et conversation
    └── pages/
        └── 1_Assistant_IA.py     # Page assistant + retour dashboard
```

Les CSV listés sont des **exports attendus**. Le programme peut utiliser ceux qui existent ; certaines réponses ne seront pas disponibles si un fichier manque. La page assistant est une page Streamlit : on y accède par le bouton **💬 jaune** fixé en bas à droite du dashboard. Il n'est pas nécessaire d'installer `floating_chat.py` ni `agent_core.py` dans cette architecture.

## 2. Prérequis

- **Windows / VS Code** et Python (le projet a été utilisé avec Python 3.12).
- Une connexion Internet pour joindre l'API Groq.
- Un compte Groq et une **clé API personnelle**. La disponibilité des modèles et les limites d'utilisation dépendent du compte.
- Le dépôt du projet contenant `app/`, `notebooks/`, `run_pipeline.py` et les données brutes.

## 3. Installer Python et les dépendances

Ouvrir **PowerShell dans VS Code**, à la racine de `tp-acp-ventes` :

```powershell
# À faire seulement si l'environnement n'existe pas déjà :
py -3.12 -m venv .venv

# Activer l'environnement :
.\.venv\Scripts\Activate.ps1

# Installer les dépendances communes et l'assistant :
python -m pip install -r requirements.txt
python -m pip install groq python-dotenv streamlit pandas nbconvert
```

Si PowerShell refuse l'activation, on peut utiliser l'exécutable sans activer l'environnement : ` .\.venv\Scripts\python.exe -m pip install ... ` et ` .\.venv\Scripts\python.exe -m streamlit run app/app.py `.

**Pour l'équipe :** ajouter `groq`, `python-dotenv`, `streamlit`, `pandas` et `nbconvert` dans `requirements.txt` s'ils n'y figurent pas encore, pour éviter de devoir les installer séparément.

## 4. Configurer Groq sans exposer la clé

1. Créer une clé dans la [console Groq](https://console.groq.com/keys).
2. À la **racine du dépôt**, créer un fichier nommé `.env` (et non `.env.txt`).
3. Y écrire :

```dotenv
GROQ_API_KEY=gsk_VOTRE_CLE_ICI
GROQ_MODEL=openai/gpt-oss-120b
```

`openai/gpt-oss-120b` est un **identifiant de modèle à utiliser uniquement s'il est accessible à votre compte Groq**. Si vous recevez `404 model_not_found`, afficher les modèles accessibles avec la commande ci-dessous et adapter `GROQ_MODEL` :

```powershell
python -c "from dotenv import load_dotenv; from groq import Groq; load_dotenv(); print('\n'.join(m.id for m in Groq().models.list().data))"
```

Vérifier impérativement que le fichier `.gitignore` contient :

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

**Ne jamais** coller une vraie clé dans le code, le README, un notebook, une capture d'écran publique ou un commit. Chaque membre de l'équipe crée son propre `.env`. Si une clé a déjà été publiée, la révoquer et en créer une nouvelle.

## 5. Produire les fichiers d'analyse

Le dashboard principal lit notamment `data/processed/ventes_propres.csv` et `data/processed/recommandations.csv`. Pour régénérer les fichiers à partir des notebooks :

```powershell
python run_pipeline.py
```

Les notebooks sont exécutés dans l'ordre `01_cleaning`, `02_EDA`, `03_ACP`, `04_clusters`, `05_prediction`, `05b_prescription`. L'exécution peut durer plusieurs minutes. Si les fichiers traités existent déjà et sont à jour, cette étape peut être évitée.

## 6. Lancer le dashboard et ouvrir l'assistant

Toujours à la racine du dépôt :

```powershell
python -m streamlit run app/app.py
```

Ouvrir l'adresse locale affichée, généralement **http://localhost:8501**.

1. Le dashboard présente les quatre espaces d'analyse.
2. Cliquer sur le **bouton jaune 💬 en bas à droite**.
3. La page `1_Assistant_IA.py` ouvre l'assistant IA ; elle propose un **retour au dashboard**.
4. Sélectionner éventuellement un article dans la barre latérale, puis poser une question dans le champ de chat.
5. Consulter, lorsqu'elles s'affichent, les **traces des outils Python** pour identifier les sources et calculs utilisés.

> **Attention :** dans cette version, `app/pages/1_Assistant_IA.py` configure la page Streamlit. `app/llm/assistant.py` ne doit **pas** appeler une seconde fois `st.set_page_config()`.

## 7. Questions pour la démonstration

- « Combien d'articles appartiennent à chaque classe ABC ? »
- « Analyse le cluster 0 et les anomalies qui lui sont associées. »
- « Explique la recommandation commerciale pour l'article [identifiant existant]. »
- « Compare les articles [ID 1] et [ID 2]. »
- « Quels sont les articles prioritaires ? » : **si l'ordre métier de `priorite` n'est pas défini, l'assistant doit le signaler et ne pas inventer un classement**.
- « Quelles sont les limites des prédictions sur cette période de vente ? »

Selon la version du code installée, l'assistant peut utiliser les outils `rechercher_article`, `comparer_articles`, `analyser_cluster`, `top_articles_prioritaires` et `vue_globale`. Le modèle choisit les outils ; Python fournit les résultats ; Groq formule l'explication. Aucune nouvelle prédiction n'est entraînée par le chatbot.

## 8. Problèmes courants

| Message | Vérification et solution |
|---|---|
| `No module named 'dotenv'` | `python -m pip install python-dotenv` |
| `No module named 'groq'` | `python -m pip install groq` |
| `jupyter-nbconvert not found` | `python -m pip install nbconvert`, puis relancer le pipeline |
| `GROQ_API_KEY manquante` | Vérifier l'emplacement et le nom exact du `.env`, puis redémarrer Streamlit |
| `404 model_not_found` | Vérifier les modèles autorisés par le compte Groq et modifier `GROQ_MODEL` |
| `401 Unauthorized` | Vérifier que la clé est valide ; ne pas la partager |
| `429 rate_limit` | Attendre ou respecter les limites du compte Groq |
| `data/processed` ou CSV absent | Lancer `python run_pipeline.py` et vérifier les fichiers générés |
| `cannot import name 'repondre' from 'llm.agent_core'` | Le dashboard utilise probablement une ancienne version `floating_chat.py` : retirer ses imports de `app.py` dans cette architecture |
| Page Assistant IA introuvable | Vérifier `app/pages/1_Assistant_IA.py` et `st.switch_page('pages/1_Assistant_IA.py')` |
| `set_page_config()` appelé plusieurs fois | Garder la configuration dans `1_Assistant_IA.py`, la retirer du module `assistant.py` |

Pour vérifier les modules Python installés dans **le même environnement que Streamlit** :

```powershell
python -c "import groq, dotenv, streamlit, pandas; print('Dépendances LLM OK')"
```

## 9. Sécurité et limites méthodologiques

Les résultats proviennent des exports du pipeline ; toute réponse doit être recoupable avec ces fichiers. Le LLM ne remplace pas les calculs de l'ACP, le clustering, la prédiction ou la prescription. Les données historiques concernent **une courte période de décembre 2019** : il ne faut pas extrapoler sans précaution. Les coûts, les marges et les stocks réels ne sont pas disponibles dans ces exports. La clé Groq reste privée, et les données envoyées au modèle sont transmises à un service externe : ne pas utiliser de données sensibles sans autorisation.

