# Data Job — métiers de la data et enquête Kaggle 2020

Projet d’analyse des pratiques et outils déclarés par cinq métiers de la data dans l’enquête Kaggle 2020. Le dépôt contient un parcours reproductible, des notebooks pédagogiques et une application Streamlit de découverte et de recommandation exploratoire.

## Résultats principaux

| Modèle | Accuracy | F1 macro | Rappel macro |
|---|---:|---:|---:|
| Forêt aléatoire | 0,526 | 0,440 | 0,432 |
| Régression logistique | 0,458 | 0,435 | 0,469 |
| Baseline majoritaire | 0,391 | 0,112 | 0,200 |

Évaluation sur une partition stratifiée 70/30, avec une graine fixée à 42. La forêt aléatoire dépasse la baseline en F1 macro, mais les erreurs restent importantes : ces résultats exploratoires ne valident pas un usage opérationnel.

### Répartition des répondants

![Nombre de répondants par métier cible](reports/figures/01_repartition_metiers.png)

### Matrice de confusion — forêt aléatoire

![Matrice de confusion du meilleur modèle hors baseline](reports/figures/02_matrice_confusion.png)

Les figures sont conservées dans [`reports/figures/`](reports/figures/) et régénérées par le script principal.

## Données

Le CSV Kaggle n’est pas inclus dans le dépôt. Téléchargez l’enquête [Kaggle Survey 2020](https://www.kaggle.com/c/kaggle-survey-2020/overview) et placez le fichier `kaggle_survey_2020_responses.csv` dans `data/raw/`. Le script laisse ce fichier source intact.

## Installation et exécution

Prérequis : Python 3.12. Depuis la racine du projet, sous Windows :

```powershell
py -3.12 -m venv .venv-datajob
.\.venv-datajob\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-datajob\Scripts\python.exe main.py
```

Le script écrit les tableaux et figures dans `reports/` et les données préparées dans `data/processed/`.

Pour lancer l’application :

```powershell
.\.venv-datajob\Scripts\python.exe -m streamlit run app/app.py
```

Pour exécuter les notebooks dans VS Code/Jupyter, installer et sélectionner le noyau du projet :

```powershell
.\.venv-datajob\Scripts\python.exe -m ipykernel install --user --name datajob --display-name "Python (datajob)"
```

## Méthode et limites

Le métier cible et le salaire sont exclus des variables explicatives. L’imputation et l’encodage sont ajustés dans une pipeline après la séparation train/test afin de limiter les fuites d’information. Les modèles comparés sont une baseline majoritaire, une régression logistique et une forêt aléatoire.

L’enquête date de 2020, repose sur des déclarations et ne représente pas l’ensemble des professionnels. La recommandation est une démonstration exploratoire, pas un conseil d’orientation validé. Les scores reposent sur une seule partition ; une validation croisée et une analyse plus approfondie des erreurs seraient nécessaires avant tout usage opérationnel.

## Organisation du dépôt

- [`main.py`](main.py) : analyse, modélisation et génération des résultats.
- [`app/`](app/) : application Streamlit.
- [`Les_parties/`](Les_parties/) : cinq notebooks pédagogiques.
- [`data/raw/`](data/raw/) : données Kaggle locales, non versionnées.
- [`data/processed/`](data/processed/) : données préparées par le script.
- [`reports/`](reports/) : résultats tabulaires et figures.
- [`docs/`](docs/) : cadrage, décisions, guide de reprise et [rapport détaillé](docs/rapport_projet.md).

Les dépendances Python sont listées dans [`requirements.txt`](requirements.txt).
