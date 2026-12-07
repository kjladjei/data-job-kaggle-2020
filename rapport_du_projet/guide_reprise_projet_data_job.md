# Guide de reprise du projet « Data Job »

## Pourquoi ce document

Ce guide rassemble les explications et les pistes d’amélioration discutées pour reprendre le projet de bout en bout. Il est écrit pour être relu, exporté ou imprimé. Il ne modifie pas le code du projet.

**Projet source :** `C:\Users\koudj\OneDrive\Bureau\projet_fil_rouge\final`

**Script principal :** `stream2.py`  
**Rapport consulté :** `Rapport_data_job_mis en forme_1.docx`

> Le PDF joint n’a pas pu être ouvert directement dans cette conversation. Les explications du rapport s’appuient sur le document Word associé, ainsi que sur l’inspection du script et des fichiers CSV du dossier du projet.

---

## 1. Le projet en quelques mots

Le projet « Data Job » étudie les métiers de la Data à partir des réponses à l’enquête Kaggle 2020 sur la science des données et le machine learning. Il cherche à comprendre quels outils, langages et activités sont associés aux différents métiers, puis à explorer la prédiction ou la recommandation de métiers.

L’application est écrite en Python avec Streamlit : le programme affiche une interface web comprenant plusieurs pages accessibles par un menu.

### Les deux questions à ne pas confondre

1. **Analyse des métiers :** quels outils et activités apparaissent dans les réponses des personnes exerçant chaque métier ?
2. **Recommandation personnalisée :** compte tenu du profil et des préférences d’une personne, quelles pistes professionnelles pourrait-elle explorer ?

Prédire le métier déclaré par un répondant à partir des autres colonnes n’est pas automatiquement une recommandation d’orientation. Il faut concevoir et évaluer ces deux usages séparément.

---

## 2. Les données et les fichiers

L’enquête comprend des renseignements tels que l’âge, la formation, le métier déclaré, l’expérience, les outils, les langages, les activités et le salaire.

Le dossier comprend notamment :

- `kaggle_survey_2020_responses.csv` : réponses originales ;
- `preprocessed_survey_data.csv` : données transformées utilisées dans l’analyse interactive ;
- `survey_final.csv` : autre fichier préparé, chargé dans la page de machine learning ;
- `stream2.py` : script de l’application ;
- un rapport de projet.

Les deux fichiers préparés ne sont pas identiques : ils ont des nombres de lignes et de colonnes différents. Toute reprise sérieuse doit donc établir précisément quelle source est utilisée pour chaque analyse et quelle transformation l’a produite.

Le sondage est déclaratif et date de 2020. Les personnes qui répondent à un sondage Kaggle ne représentent pas nécessairement l’ensemble des professionnels de la Data. Les conclusions doivent être formulées comme des observations sur les répondants, et non comme des vérités universelles sur le marché.

---

## 3. Ce que fait actuellement le script

### A. Introduction

Présente l’objectif du projet et les grandes étapes : exploration, préparation, visualisation et machine learning.

### B. Exploration et prétraitement

Le script charge les réponses originales, supprime deux premières lignes, renomme plusieurs colonnes pour les rendre plus lisibles et retire certaines colonnes, notamment le pays, le genre et celles ayant un nombre important de valeurs manquantes.

Il filtre ensuite cinq métiers : Data Scientist, Data Analyst, Data Engineer, Machine Learning Engineer et Research Scientist. Il regroupe certaines catégories d’âge et de salaire et transforme des catégories textuelles en valeurs numériques. Il écrit un fichier nommé `preprocessed_survey_data.csv`.

Une étape affiche un résultat de remplacement de valeurs manquantes par KNN, mais ce résultat n’est pas utilisé pour créer le fichier préparé que les autres pages chargent. Il faut donc vérifier le parcours réel des données avant de présenter ce traitement comme appliqué à toute l’application.

### C. Visualisations et suggestions

La page permet de choisir un métier et affiche un graphique radar fondé sur une partie des colonnes. L’utilisateur peut aussi sélectionner des caractéristiques ; le programme calcule un score moyen regroupé par métier et présente un classement.

Cette suggestion est basée sur les valeurs disponibles dans le tableau. L’utilisateur ne renseigne pas directement son propre niveau de compétence ou ses préférences : ce n’est donc pas encore un vrai profil d’orientation personnalisé. Le sens des moyennes du radar doit également être défini avant toute interprétation comme un niveau de compétence.

### D. Machine learning

Cette page lit `survey_final.csv`, permet de sélectionner les caractéristiques et une colonne cible, sépare les données en échantillons d’entraînement et de test, puis entraîne un modèle choisi parmi Random Forest, KNN, XGBoost et Gradient Boosting.

Elle affiche l’accuracy, un rapport de classification, une matrice de confusion et un graphique de comparaison des valeurs réelles et prédites.

Dans le code, la cible peut être choisie librement : il n’est donc pas garanti que le modèle prédise le métier. De plus, il faut empêcher que la colonne cible soit utilisée comme caractéristique d’entrée, sinon le modèle peut recevoir la réponse qu’il est censé deviner.

---

## 4. Ce que le rapport apporte

Le rapport décrit une démarche d’exploration et de prétraitement : renommage des questions, retrait de colonnes, sélection de métiers, regroupement de tranches d’âge et de salaire, encodage et traitement de valeurs absentes.

Pour la modélisation, il présente notamment un essai de Random Forest pour prédire le métier déclaré. Il décrit l’ajustement des paramètres et un essai restreint aux cinq métiers les plus représentés. Le rapport indique un score de test d’environ 58 % pour cet essai restreint.

Ce score est un résultat de l’expérience rapportée, pas une garantie de performance de l’application actuelle. Il ne mesure pas à lui seul la qualité d’une recommandation d’orientation. Le code et le rapport doivent être alignés sur le même fichier, les mêmes colonnes, la même cible, le même partage des données et les mêmes mesures.

---

## 5. Plan de reprise, pas à pas

### Étape 1 — Définir le besoin

Écrire une phrase qui dit clairement : qui utilisera l’application, quelles informations cette personne donnera et ce que l’application lui rendra.

Décider si le projet comporte deux volets distincts :

- décrire les profils observés dans l’enquête ;
- proposer des pistes à un utilisateur selon ses compétences et ses intérêts.

**Pourquoi ?** Cette décision détermine les données, les traitements, le modèle et les critères d’évaluation.

### Étape 2 — Comprendre et contrôler les données

Inventorier les colonnes, leur signification, leur type, les valeurs possibles, les réponses absentes, les doublons et le nombre de réponses par métier. Constituer un dictionnaire de données. Vérifier la provenance et la version de chaque CSV.

Conserver le fichier original intact ; faire les transformations dans un traitement reproductible. Documenter les limites de l’enquête et ne pas généraliser abusivement ses résultats.

### Étape 3 — Refaire le prétraitement proprement

Pour chaque colonne utilisée : expliquer pourquoi elle est gardée ou supprimée et comment elle est transformée. Distinguer les réponses catégorielles, numériques et à choix multiples. Décrire comment les valeurs manquantes sont traitées.

Ne pas interpréter un code numérique ou une fréquence comme une note de compétence, sauf si la donnée mesure effectivement ce niveau. Enregistrer les règles de transformation afin qu’une autre personne puisse reproduire le résultat.

### Étape 4 — Renforcer l’analyse descriptive

Présenter les effectifs par métier, la fréquence des outils et langages par métier, les activités déclarées et les valeurs manquantes. Utiliser des graphiques avec des titres, des unités, des dénominateurs et des légendes compréhensibles.

Pour le graphique radar, définir explicitement les indicateurs et leur sens. Une fréquence d’utilisation d’un outil n’est pas nécessairement un niveau de maîtrise.

### Étape 5 — Évaluer une prédiction de métier correctement

Si la cible est le métier déclaré :

1. fixer cette cible et choisir des caractéristiques disponibles sans inclure la réponse ;
2. séparer entraînement et test en gardant autant que possible les proportions des métiers ;
3. établir une référence simple, par exemple prédire systématiquement le métier le plus courant ;
4. comparer les modèles sur les mêmes données et la même séparation ;
5. éviter que les transformations apprennent à partir des données de test ;
6. observer les erreurs par métier, la matrice de confusion et des mesures complémentaires à l’accuracy, notamment le F1 macro et le rappel par métier ;
7. documenter les réglages, la graine aléatoire et le résultat final.

**Pourquoi ?** Un score global peut cacher de mauvais résultats pour des métiers moins représentés. La comparaison à une référence indique si le modèle apporte réellement quelque chose.

### Étape 6 — Concevoir une véritable recommandation

Faire saisir à l’utilisateur des compétences, outils et activités qui l’intéressent. Produire plusieurs métiers possibles, expliquer pourquoi chacun ressort et signaler les compétences à développer.

Présenter le résultat comme des pistes à explorer, jamais comme une décision automatique sur la carrière. Évaluer la pertinence avec des utilisateurs ou des critères de validation adaptés. Un modèle qui reconnaît les métiers des répondants n’est pas, à lui seul, la preuve qu’il sait orienter de nouvelles personnes.

### Étape 7 — Simplifier et fiabiliser l’application

Organiser le code en fonctions claires pour le chargement, la préparation, l’analyse et l’évaluation. Éviter de refaire des traitements différents selon la page ouverte. Vérifier les fichiers requis et afficher des erreurs compréhensibles s’ils manquent.

Séparer l’interface de la préparation et de l’entraînement. Vérifier les entrées utilisateur et empêcher la cible de figurer parmi les caractéristiques. Garder le même processus de données dans les visualisations, le modèle et le rapport.

### Étape 8 — Réécrire le rapport et préparer la présentation

Le rapport doit expliquer, dans le même ordre que le projet :

1. le besoin et les utilisateurs visés ;
2. les données, leur provenance et leurs limites ;
3. le prétraitement et sa justification ;
4. l’analyse descriptive ;
5. la cible, les caractéristiques et le choix des modèles ;
6. le protocole d’évaluation et les résultats ;
7. les limites, les risques d’interprétation et les améliorations futures.

Chaque chiffre doit pouvoir être reproduit à partir du code et des données indiqués. Ne pas laisser de résultats incomplets ou d’affirmations non vérifiées.

---

## 6. Comment l’expliquer à un recruteur

### Pitch de départ

> « Mon projet étudie les métiers de la Data à partir des réponses à l’enquête Kaggle 2020. J’ai préparé les données, analysé les outils et activités associés aux métiers et exploré la prédiction du métier déclaré. J’ai aussi identifié qu’une vraie recommandation personnalisée est un problème distinct : elle doit partir du profil fourni par l’utilisateur, expliquer ses suggestions et être évaluée spécifiquement. »

### Explication étape par étape

**1. Le besoin**  
> « Je voulais mieux comprendre les profils de métiers de la Data et explorer comment aider une personne à identifier des pistes professionnelles. »

**2. Les données**  
> « J’ai utilisé les réponses d’un sondage Kaggle 2020 sur les métiers, les outils et les pratiques. Comme il s’agit d’un sondage déclaratif, je présente les conclusions comme des tendances observées chez les répondants, pas comme une photographie complète du marché. »

**3. La préparation**  
> « J’ai rendu les colonnes lisibles, sélectionné les métiers d’intérêt et préparé les réponses pour l’analyse. Chaque transformation doit être expliquée et reproductible. »

**4. L’analyse**  
> « J’ai comparé les outils, langages et activités selon les métiers pour décrire les profils. Les graphiques servent à explorer ces différences, pas à prétendre mesurer le niveau individuel. »

**5. Le modèle**  
> « J’ai exploré la classification, où les caractéristiques servent à prédire une catégorie, ici le métier déclaré. J’évalue le modèle sur des données qu’il n’a pas utilisées à l’entraînement et j’examine aussi les erreurs par métier. »

**6. La recommandation**  
> « Une recommandation d’orientation demande une étape supplémentaire : l’utilisateur décrit son propre profil, et l’application propose des pistes en expliquant les correspondances. Je distingue cette recommandation de la simple prédiction du métier d’un répondant. »

**7. Les limites et la suite**  
> « Le sondage est ancien et non nécessairement représentatif ; les métiers sont inégalement présents. La suite consiste à fiabiliser le parcours des données, renforcer l’évaluation, puis tester la recommandation auprès d’utilisateurs. »

---

## 7. Petit glossaire

- **Donnée manquante :** information qui n’a pas été renseignée.
- **Prétraitement :** opérations qui rendent les données cohérentes et utilisables.
- **Variable / caractéristique :** information fournie au modèle, par exemple un outil utilisé.
- **Cible :** réponse que le modèle tente de prédire, par exemple le métier.
- **Classification :** prédiction d’une catégorie plutôt que d’un nombre continu.
- **Entraînement :** période où le modèle apprend à partir d’exemples.
- **Test :** vérification du modèle sur des exemples gardés à part.
- **Surapprentissage :** quand le modèle mémorise trop les exemples d’entraînement et généralise mal à de nouveaux cas.
- **Matrice de confusion :** tableau qui montre quelles catégories le modèle reconnaît ou confond.
- **Recommandation :** proposition de pistes en fonction des préférences ou du profil d’un utilisateur ; ce n’est pas automatiquement la même chose qu’une prédiction.

---

## 8. Ordre de travail conseillé pour notre reprise

1. Fixer ensemble l’objectif exact et les utilisateurs visés.
2. Inventorier les fichiers et comprendre les colonnes.
3. Définir un parcours unique et reproductible de préparation des données.
4. Refaire l’analyse descriptive et ses visualisations.
5. Définir une cible de prédiction et un protocole d’évaluation fiable.
6. Concevoir la recommandation personnalisée comme un volet séparé.
7. Refaire l’application et le rapport pour qu’ils racontent exactement la même démarche.
8. Préparer une démonstration et s’entraîner à l’expliquer simplement.

**Principe directeur :** comprendre chaque étape suffisamment bien pour pouvoir répondre à trois questions en entretien : « Pourquoi l’avez-vous faite ? », « Comment l’avez-vous vérifiée ? » et « Quelles sont ses limites ? »
