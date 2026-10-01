# Organisation du travail

## Les quatre analyses

| Analyse | Question | Partie du TP | Qui |
|---|---|---|---|
| Descriptive | Qu'est-ce qui arrive ? | Tâche 1 : profils des articles, groupes, cas particuliers | Kerrian (1.1), Rayan (1.2) |
| Diagnostique | Pourquoi est-ce arrivé ? | Tâche 2 : ce qui fait vendre un article, ce qui distingue les groupes | Hugo |
| Prédictive | Que va-t-il se produire ? | Tâche 2 : prédire les ventes d'un article | Merouane |
| Prescriptive | Comment le provoquer ? | Tâche 2 : articles à mettre en avant, garder ou retirer (AHP) | Chaïma |

Besoin proposé pour la Tâche 2, tiré de l'énoncé : *quels articles mettre en avant, garder ou retirer du catalogue ?* À confirmer à l'étape 0.

## Étape 0 : tous ensemble, 30 minutes

Le seul moment où tout le monde doit être là. On remplit [`DECISIONS.md`](DECISIONS.md) : doublons et prix à 0, colonnes du tableau des profils, besoin de la Tâche 2, rendu.

## Qui fait quoi

| Qui | Partie | Ses fichiers | Dépend de | Produit |
|---|---|---|---|---|
| **Kerrian** | Question 1.1 : ACP sur date, client, quantité, remise ; axes ; groupes ; cas particuliers | `02_tache1_acp` | profils (provisoires au départ) | `groupes_t1.csv` |
| **Rayan** | Exploration, puis question 1.2 : meilleures caractéristiques, nouvelle ACP, nouveaux groupes, comparaison avec la 1.1 | `01_exploration`, `03_tache1_q2` | rien pour l'exploration ; `groupes_t1.csv` pour la comparaison finale | `groupes_t1q2.csv` |
| **Hugo** | Préparation des données, puis diagnostic, puis assemblage du rapport | `src/preparation.py`, `04_diagnostic`, `rapport/` | étape 0 ; les groupes pour finir le diagnostic | profils définitifs, causes retenues |
| **Merouane** | Prédictif : modèle, séparation entraînement et test, mesures de qualité | `05_predictif` | profils étendus ; groupes en option | `predictions.csv` |
| **Chaïma** | Prescriptif : outil AHP, questionnaire des cinq experts, classement des articles | `06_prescriptif`, `src/ahp.py` | rien pour l'outil ; groupes, causes et prédictions pour le classement | `classement_catalogue.csv` |

Les rôles peuvent s'échanger : l'important est que les cinq parties soient couvertes.

## Les dépendances

```mermaid
flowchart LR
  E0["Étape 0<br>tous"] --> EX["Rayan<br>exploration"]
  E0 --> PREP["Hugo<br>préparation"]
  E0 --> QA["Les cinq<br>questionnaire AHP"]
  PREP --> Q11["Kerrian<br>question 1.1"]
  PREP --> Q12["Rayan<br>question 1.2"]
  PREP --> DIAG["Hugo<br>diagnostic"]
  PREP --> PRED["Merouane<br>prédictif"]
  Q11 -. comparaison finale .-> Q12
  Q11 -- groupes --> PRESC["Chaïma<br>prescriptif AHP"]
  Q12 -- groupes --> PRESC
  DIAG -- causes --> PRESC
  PRED -- prédictions --> PRESC
  QA -- avis des experts --> PRESC
  PRESC --> R["Hugo<br>rapport"]
  EX -- statistiques --> R
```

Personne n'attend la préparation pour commencer : tous les notebooks tournent déjà sur `profils_provisoires()`.

## Les règles pour travailler en parallèle

- **Chacun ne modifie que ses fichiers.** Aucun conflit Git sur les notebooks.
- **On échange par des fichiers aux noms fixés** dans `data/processed/` :

  | Fichier | Écrit par | Colonnes | Lu par |
  |---|---|---|---|
  | `groupes_t1.csv` | Kerrian | `article`, `groupe` | Rayan, Hugo, Chaïma |
  | `groupes_t1q2.csv` | Rayan | `article`, `groupe` | Hugo, Chaïma |
  | `predictions.csv` | Merouane | `article`, `prediction` (et `probabilite`) | Chaïma |
  | `classement_catalogue.csv` | Chaïma | `article`, `score`, `decision` | Hugo |

  Les causes trouvées par Hugo sont écrites en conclusion de `04_diagnostic`.
- **Version provisoire.** Chaque notebook charge `profils_provisoires()`. Quand la préparation est poussée, on remplace cette seule ligne par `profils_articles()` ou `profils_etendus()`.
- **L'AHP se prépare tôt.** Chaïma pose la hiérarchie et le questionnaire, chacun le remplit en 5 minutes ; seule la notation finale attend les autres résultats.
- **Chacun rédige sa partie** dans les cases de son notebook ; l'assemblage du rapport ne réécrit rien.
- **Routine Git** : `git pull` avant de commencer, commits courts et fréquents, fonctions réutilisables dans `src/`.

## Les quatre rendez-vous

1. **Fin de l'étape 0** : `DECISIONS.md` est poussé.
2. **Préparation poussée** : tout le monde fait `git pull` et passe sur les vrais profils.
3. **Résultats figés** : groupes (Kerrian, Rayan), causes (Hugo), prédictions (Merouane).
4. **Classement final** par Chaïma, puis assemblage du rapport.
