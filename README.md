# Data Job : que révèlent 20 000 réponses sur les métiers de la data ?

Analyse de l'enquête Kaggle 2020 pour identifier ce qui distingue les métiers
de la data (outils, langages, activités), puis tester si l'on peut reconnaître
un métier à partir de ces pratiques.

## En une phrase

**Peut-on, à partir des outils, langages et activités déclarés par les répondants
à l'enquête Kaggle 2020, distinguer les métiers de la Data et recommander des
pistes professionnelles pertinentes ?**

## Structure du projet

```
data-job-kaggle-2020/
├── data/
│   ├── raw/          # données brutes Kaggle (non versionnées)
│   └── processed/    # données nettoyées produites par le pipeline
├── notebooks/        # un notebook par étape, dans l'ordre
├── src/              # fonctions Python réutilisables
│   ├── config.py           # chemins, constantes, mappings
│   ├── preprocessing.py    # pipeline de prétraitement
│   ├── visualization.py    # graphiques (radar, confusion, etc.)
│   └── modeling.py         # modèles, baseline, évaluation
├── app/              # application Streamlit
│   ├── app.py              # page d'accueil
│   └── pages/              # pages de l'application
│       ├── 01_exploration.py
│       ├── 02_analyse_interactive.py
│       └── 03_machine_learning.py
├── reports/
│   └── figures/      # graphiques exportés
├── cadrage.md
├── journal_decisions.md
└── requirements.txt
```

## Fonctionnalités

### Pipeline de prétraitement (`src/preprocessing.py`)
- Chargement et nettoyage des données brutes
- Renommage des colonnes (Qxx → noms lisibles)
- Suppression des colonnes inutiles (pays, genre, +10k valeurs manquantes)
- Filtrage des 5 métiers cibles (Data Scientist, Data Analyst, Data Engineer,
  ML Engineer, Research Scientist)
- Regroupement des tranches d'âge et de salaire
- Encodage (label → frequency → one-hot)
- Imputation KNN des valeurs manquantes

### Application Streamlit (`app/`)
- **Exploration** : visualisation étape par étape du prétraitement
- **Analyse interactive** : radar chart par métier + recommandation
- **Machine Learning** : entraînement avec baseline, 4 modèles, métriques F1

### Corrections apportées par rapport à la version initiale
- ✅ **Data leakage corrigé** : la colonne cible est exclue des features
- ✅ **Baseline systématique** : comparaison avec la classe majoritaire
- ✅ **Métriques complètes** : accuracy + F1 macro + recall macro
- ✅ **Code modulaire** : séparation src/ (logique) / app/ (interface)
- ✅ **Pipeline reproductible** : un seul point d'entrée pour le prétraitement

## Reproduire le projet

1. Télécharger `kaggle_survey_2020_responses.csv` sur [Kaggle](https://www.kaggle.com/c/kaggle-survey-2020)
   et le placer dans `data/raw/`.
2. Créer un environnement virtuel et installer les dépendances :

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

3. Lancer l'application Streamlit :

```bash
streamlit run app/app.py
```

4. (Optionnel) Exécuter le pipeline de prétraitement en ligne de commande :

```bash
python -m src.preprocessing
```

## Auteur

Koudjo Jean-Louis ADJEÏ, Data Analyst (certification DataScientest).
