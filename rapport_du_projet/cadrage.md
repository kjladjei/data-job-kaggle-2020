# Cadrage du projet Data Job

## Le problème

Les métiers de la Data (Data Scientist, Data Analyst, Data Engineer, etc.) utilisent
des outils, langages et méthodes qui se recoupent en partie. Pour un apprenant ou un
jeune professionnel, il est difficile de savoir quel métier correspond le mieux à ses
compétences et à ses centres d'intérêt.

Par ailleurs, les recruteurs peinent à définir précisément les contours de chaque poste.
Une analyse fondée sur les pratiques réelles déclarées par les professionnels peut aider
à clarifier ces profils.

## Pour qui ?

1. **Apprenants en Data** (étudiants, reconversion) : souhaitent identifier le métier
   qui correspond à leurs compétences et préférences.
2. **Professionnels de la Data** : veulent situer leur profil par rapport au marché.
3. **Recruteurs / formateurs** : cherchent à mieux comprendre les compétences associées
   à chaque métier.

## La question principale

**Peut-on, à partir des outils, langages et activités déclarés par les répondants
à l'enquête Kaggle 2020, distinguer les métiers de la Data et recommander des pistes
professionnelles pertinentes ?**

Cette question se décompose en deux sous-questions :
1. **Analyse descriptive** : quels outils, langages et activités caractérisent chaque métier ?
2. **Prédiction / recommandation** : peut-on prédire le métier d'un répondant à partir
   de ses pratiques, et peut-on recommander un métier à un utilisateur qui décrit son profil ?

## Les données

- **Source** : [Kaggle Survey 2020](https://www.kaggle.com/c/kaggle-survey-2020/overview)
- **Contenu** : 20 036 répondants, 355 colonnes
  - Profil : âge, genre, pays, diplôme, métier, expérience
  - Outils : langages, IDE, frameworks ML, bases de données, cloud, BI
  - Pratiques : activités du poste, méthodes ML, CV/NLP
  - Salaire, taille d'entreprise, dépenses cloud
- **Limites** :
  - Enquête déclarative et datée (2020)
  - Les répondants Kaggle ne représentent pas l'ensemble des professionnels
  - Déséquilibre entre métiers (beaucoup plus de Data Scientists)
  - Questions à choix multiples : une case vide n'est pas une donnée manquante

## Ce que je fais / ce que je ne fais pas

### Ce que je fais
- Analyser les outils, langages et activités par métier (5 métiers cibles)
- Construire un pipeline de prétraitement reproductible
- Entraîner des modèles de classification pour prédire le métier déclaré
- Proposer une recommandation de poste basée sur les compétences sélectionnées
- Évaluer les modèles avec des métriques adaptées (F1 macro, matrice de confusion)
- Comparer les modèles à une baseline (classe majoritaire)

### Ce que je ne fais pas
- Prédiction de salaire (régression)
- Analyse des souhaits d'évolution (questions B)
- Analyse de séries temporelles ou tendances
- Recommandation personnalisée avec saisie libre du profil utilisateur
  (le système actuel se base sur les données existantes, pas sur un profil externe)

## Comment je saurai que c'est réussi

1. **Pipeline reproductible** : `main.py` produit les mêmes résultats à chaque
   exécution sur les mêmes données brutes.
2. **Analyse descriptive claire** : les graphiques radar et les distributions sont
   interprétables et documentés.
3. **Modèle utile** : le meilleur modèle surpasse significativement la baseline
   (classe majoritaire) en F1 macro.
4. **Pas de data leakage** : la colonne cible n'est jamais utilisée comme feature.
5. **Parcours clair** : `main.py` exécute l'analyse, `app/` fournit l'interface et
   `Les_parties/` contient les notebooks pédagogiques.

## Livrables

1. **Script Python** (`main.py`) : analyse, modélisation et production des rapports
2. **Application Streamlit** (`app/`) : interface interactive avec 4 pages
3. **Notebooks Jupyter** (`Les_parties/`) : exploration pas à pas
4. **Rapport final** : synthèse des résultats et interprétations
5. **Présentation** : support pour la soutenance
