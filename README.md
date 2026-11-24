# Data Job : que révèlent 20 000 réponses sur les métiers de la data ?

> Projet en cours : ce README sera complété le jour 6 avec les résultats, les visuels et le lien de l'application.

## En une phrase

Analyse de l'enquête Kaggle 2020 pour identifier ce qui distingue les métiers de la data (outils, langages, activités), puis tester si l'on peut reconnaître un métier à partir de ces pratiques.

## Structure du projet

```
data-job-kaggle-2020/
├── data/
│   ├── raw/          # données brutes Kaggle (non versionnées)
│   └── processed/    # données nettoyées produites par les notebooks
├── notebooks/        # un notebook par étape, dans l'ordre
├── src/              # fonctions Python réutilisables
├── app/              # application Streamlit
├── reports/
│   └── figures/      # graphiques exportés
├── cadrage.md
├── journal_decisions.md
└── requirements.txt
```

## Reproduire le projet

1. Télécharger `kaggle_survey_2020_responses.csv` sur [Kaggle](https://www.kaggle.com/c/kaggle-survey-2020) et le placer dans `data/raw/`.
2. Créer un environnement virtuel et installer les dépendances :

```bash
python -m venv .venv
pip install -r requirements.txt
```

3. Exécuter les notebooks dans l'ordre (`00`, `01`, ...).

## Auteur

Koudjo Jean-Louis ADJEÏ, Data Analyst (certification DataScientest).
