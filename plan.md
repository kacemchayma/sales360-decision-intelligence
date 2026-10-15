# Projet Data Analytics — Proposition de cadrage

## Système intelligent d’analyse et d’optimisation des ventes e-commerce

ACP • Clustering • Détection d’anomalies • Prédiction • LLM • Agents IA • Automatisation

### Idée centrale

Passer d’une analyse ponctuelle du fichier `ventes.csv` à une chaîne complète : comprendre les profils d’articles, réduire la dimension par ACP, identifier les groupes et cas atypiques, anticiper les évolutions, puis rendre les résultats interactifs et automatisables grâce à un LLM et des agents.

Projet de groupe — 5 personnes

Document de cadrage à présenter à l’enseignant.

## Aperçu du dataset réel

* 9 999 lignes

* 1 361 articles

* 13 segments clients

* 12 dates distinctes

* Période : du 13/12/2019 au 31/12/2019

## 1. Ce que demande le sujet — et comment nous y répondons

Le sujet demande d’abord d’analyser les profils des articles à partir de la date, du client, de la quantité et de la remise, puis d’identifier des groupes et des cas particuliers. Il demande ensuite de rechercher les caractéristiques qui décrivent le mieux les données et de refaire les groupes si nécessaire. Enfin, la Tâche 2 est libre : le groupe peut définir un besoin d’analyse supplémentaire.

| Exigence  | Question du sujet                                         | Réponse proposée                                                                                 |
| --------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| Tâche 1.1 | Profiler les articles avec date, client, quantité, remise | Agrégation par article, variables comportementales, EDA et clustering                            |
| Tâche 1.1 | Identifier groupes et cas particuliers                    | K-Means / silhouette + Isolation Forest / IQR                                                    |
| Tâche 1.2 | Identifier les caractéristiques les plus descriptives     | ACP : variance expliquée, contributions, cercle des corrélations                                 |
| Tâche 1.2 | Réidentifier les groupes après sélection/réduction        | Clustering dans l’espace ACP + comparaison avant/après                                           |
| Tâche 2   | Définir un besoin libre et réaliser l’analyse             | Optimisation intelligente du catalogue : prédiction, prescription, LLM, agents et automatisation |

## 2. Problématique proposée

Question directrice

Comment exploiter les données historiques de ventes pour identifier les profils d’articles, repérer les produits atypiques, déterminer les variables qui expliquent le mieux les différences entre articles et construire un système intelligent capable d’aider à l’optimisation du catalogue ?

## 3. Hypothèse de travail

* Les variables brutes décrivent les transactions, mais des variables agrégées par article (fréquence, récence, nombre de clients, quantité totale, remise moyenne, prix moyen) décrivent mieux les profils commerciaux.

* L’ACP permettra d’identifier des dimensions synthétiques, par exemple une dimension de performance/popularité et une dimension de politique prix/remise — à confirmer par les résultats réels.

* Les clusters issus de l’espace ACP pourront être plus simples à visualiser et parfois plus stables, mais cela devra être vérifié par des métriques plutôt que supposé.

## 4. Pipeline global du projet

Le pipeline est conçu pour couvrir intégralement la Tâche 1 tout en donnant à la Tâche 2 une dimension plus innovante et démontrable. Les calculs statistiques et le machine learning restent en Python ; le LLM intervient pour l’interaction, l’explication et l’orchestration.

### 4.1. Variables construites par article

| Famille           | Variables proposées                                                | Pourquoi ?                                                              |
| ----------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------- |
| Volume            | Quantité totale, quantité moyenne, nombre de transactions          | Mesurer l’intensité des ventes                                          |
| Clientèle         | Nombre de clients uniques, concentration par client                | Distinguer un produit diffus d’un produit dépendant de quelques clients |
| Temps             | Récence, fréquence, activité par période                           | Intégrer correctement la date                                           |
| Prix et promotion | Prix moyen, remise moyenne, remise maximale                        | Caractériser la politique commerciale                                   |
| Valeur            | Chiffre d’affaires approximatif si la définition du prix le permet | Relier volume et valeur                                                 |

Point méthodologique important

Les identifiants article et client ne sont pas utilisés comme grandeurs numériques. Le client est transformé en indicateurs (nombre de clients uniques, concentration, etc.) ; la date est transformée en récence, fréquence et variables temporelles.

## 5. Tâche 1 — ACP, clustering et cas particuliers

### 5.1. Analyse en composantes principales (ACP)

L’ACP est la pièce centrale pour répondre à la question « quelles caractéristiques décrivent le mieux ces données ? ». Après standardisation, elle permet de réduire la redondance entre variables corrélées et de mesurer la contribution de chaque caractéristique aux axes principaux.

| Étape | Action                   | Résultat attendu                                                          |
| ----- | ------------------------ | ------------------------------------------------------------------------- |
| 1     | Standardiser             | `StandardScaler` sur les variables quantitatives agrégées                 |
| 2     | Calculer l’ACP           | Obtenir les composantes, valeurs propres et variance expliquée            |
| 3     | Choisir le nombre d’axes | Scree plot + variance cumulée ; seuil justifié, pas imposé arbitrairement |
| 4     | Interpréter              | Loadings, contributions, cercle des corrélations                          |
| 5     | Projeter les articles    | Plan PC1-PC2, puis PC1-PC3 si nécessaire                                  |
| 6     | Comparer les groupes     | Clustering dans l’espace original et dans l’espace ACP                    |

### 5.2. Clustering et anomalies

* K-Means comme méthode principale, avec choix de K par méthode du coude et silhouette score.

* Projection des clusters sur PC1-PC2 pour une visualisation claire et une interprétation des profils.

* Détection des cas particuliers par IQR et Isolation Forest, puis analyse métier des observations atypiques.

* Comparaison avant/après ACP : silhouette, stabilité des groupes, lisibilité des profils et liste des anomalies.

Réponse attendue à la Tâche 1

Le rapport ne dira pas seulement « nous avons 3 ou 4 clusters ». Il expliquera quelles variables contribuent aux axes, ce que représentent les clusters, quels articles sont atypiques et si les groupes changent après l’ACP. Les valeurs numériques seront produites à partir de `ventes.csv`.

### Éléments déjà vérifiés dans `ventes.csv`

* 9 999 lignes

* 1 361 articles

* 13 modalités de client/secteur

* 12 dates distinctes entre le 13/12/2019 et le 31/12/2019

* Quantité moyenne : environ 4,24

* Prix unitaire net moyen : environ 7,87

* Remise moyenne : environ 28,17

## 6. Tâche 2 — Dimension innovante : prédiction, LLM, agents et automatisation

### Besoin d’analyse proposé

Construire un assistant d’optimisation du catalogue capable de détecter des évolutions importantes, d’expliquer les profils d’articles et de déclencher automatiquement les analyses pertinentes pour produire une synthèse exploitable.

### 6.1. Du descriptif au prescriptif

| Niveau       | Question                | Méthodes                           | Sortie              |
| ------------ | ----------------------- | ---------------------------------- | ------------------- |
| Descriptif   | Que s’est-il passé ?    | KPIs, distributions, séries        | État des ventes     |
| Diagnostique | Pourquoi ?              | Segments, corrélations, anomalies  | Facteurs associés   |
| Prédictif    | Que peut-il se passer ? | Modèle choisi selon la granularité | Tendance / quantité |
| Prescriptif  | Que faire ?             | Règles métier + scores             | Priorités catalogue |

### 6.2. Architecture agentique

Le LLM orchestre des outils analytiques, il ne remplace pas les calculs.

## 7. Automatisation et démonstration finale

### 7.1. Workflow automatisé

Une exécution automatique peut être prévue chaque semaine ou à chaque mise à jour du fichier :

1. Ingestion du nouveau fichier de ventes.

2. Contrôle qualité et recalcul des variables article.

3. Mise à jour ACP / clusters / anomalies.

4. Mise à jour du modèle prédictif si nécessaire.

5. Génération d’un résumé LLM basé uniquement sur les résultats calculés.

6. Publication dans un dashboard Streamlit ou export d’un rapport.

### 7.2. Démonstration possible devant l’enseignant

Scénario de démo en 3 minutes

1. Ouvrir le dashboard et montrer les KPIs.

2. Montrer le plan ACP avec les clusters et un article atypique.

3. Poser à l’assistant : « Explique le profil de cet article et pourquoi il est à surveiller ».

L’agent appelle les résultats de l’ACP, du cluster et de l’anomalie, puis génère une réponse justifiée.

## 8. Répartition du travail — groupe de 5

| Membre             | Responsabilité principale                          | Livrables                       | Lien avec le reste               |
| ------------------ | -------------------------------------------------- | ------------------------------- | -------------------------------- |
| 1 — Data/EDA       | Nettoyage, qualité, variables, descriptif          | `01_cleaning`, `02_EDA`         | Alimente ACP et ML               |
| 2 — ACP            | Standardisation, variance, contributions, cercle   | `03_ACP`                        | Fournit l’espace factoriel       |
| 3 — Clustering     | K-Means, silhouette, anomalies, comparaison        | `04_clusters`                   | Profils + cas atypiques          |
| 4 — Prédiction     | Problématique prédictive, validation, prescription | `05_prediction`                 | Alimente les recommandations     |
| 5 — IA/Intégration | LLM, agents, automatisation, dashboard             | Application + agents + workflow | Assemble la démonstration finale |

## 9. Stack technique et critères de réussite

### 9.1. Stack technique

| Domaine        | Technologies                              |
| -------------- | ----------------------------------------- |
| Analyse        | Python, pandas, NumPy                     |
| ACP / ML       | scikit-learn                              |
| Visualisation  | Matplotlib, Plotly                        |
| Interface      | Streamlit                                 |
| LLM / Agents   | API LLM + LangGraph/LangChain (optionnel) |
| Automatisation | Python scheduler / n8n / GitHub Actions   |

### 9.2. Critères mesurables

* Qualité : données nettoyées et transformations justifiées.

* ACP : variance expliquée, contributions et interprétation des axes clairement documentées.

* Clustering : K justifié par métriques ; profils interprétables ; comparaison avant/après ACP.

* Anomalies : cas particuliers identifiés et expliqués, sans confondre automatiquement anomalie statistique et erreur.

* Prédiction : une métrique adaptée et une validation claire ; pas de modèle inutilement complexe.

* LLM/agents : réponses ancrées dans les résultats calculés ; aucune valeur analytique inventée par le modèle.

* Automatisation : pipeline reproductible et démontrable.

## 10. Livrables finaux envisagés

* Notebook de préparation et EDA.

* Notebook ACP avec scree plot, contributions et plan factoriel.

* Notebook clustering/anomalies et comparaison avant/après ACP.

* Analyse prédictive et recommandations.

* Dashboard interactif.

* Assistant agentique de démonstration.

* Rapport final + présentation orale.

### Pitch de 30 secondes pour le professeur

« Nous voulons répondre exactement aux deux tâches du sujet, mais dans une architecture cohérente. La Tâche 1 sera traitée avec des profils d’articles, une ACP, du clustering et de la détection d’anomalies. Pour la Tâche 2, nous proposons un système d’aide à l’optimisation du catalogue : prédiction, recommandations, puis un LLM agentique capable d’appeler nos outils analytiques et d’expliquer les résultats. Enfin, le pipeline sera automatisable et présenté dans un dashboard. »

Remarque : ce document présente le cadrage et la méthode. Les résultats numériques finaux (axes ACP, nombre de clusters, anomalies, performance prédictive) seront calculés à partir du fichier `ventes.csv` et ne sont pas préjugés ici.
