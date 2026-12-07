# Rapport de projet — Data Job

## Résumé des résultats

Le script principal a été exécuté avec Python 3.12 sur l’enquête Kaggle Survey 2020. Après séparation de la ligne descriptive du questionnaire, le jeu de réponses comprend 20 036 répondants et 355 colonnes. Parmi eux, 6 844 déclarent l’un des cinq métiers retenus.

Une partition train/test stratifiée (70 % / 30 %, graine 42) a donné les résultats suivants :

| Modèle | Accuracy | F1 macro | Rappel macro |
|---|---:|---:|---:|
| Forêt aléatoire | 0,526 | 0,440 | 0,432 |
| Régression logistique | 0,458 | 0,435 | 0,469 |
| Baseline majoritaire | 0,391 | 0,112 | 0,200 |

Ces résultats montrent un signal par rapport à une prédiction toujours égale au métier le plus fréquent, mais les erreurs restent importantes. Une seule partition ne suffit pas à certifier la performance générale ; une validation croisée est nécessaire avant tout usage opérationnel.

## Objectif

Le projet étudie cinq métiers : Data Scientist, Data Analyst, Data Engineer, Machine Learning Engineer et Research Scientist. Il cherche à comprendre les pratiques et outils déclarés par ces groupes, puis à vérifier si ces informations aident à prédire le métier déclaré.

Une recommandation exploratoire compare certaines compétences choisies par un utilisateur aux fréquences observées par métier. Elle ouvre une réflexion, mais ne détermine pas le meilleur métier pour une personne.

## Données et précautions

La source est le fichier Kaggle Survey 2020, à placer localement dans `data/raw/`. Il rassemble des réponses sur les profils, la formation, le métier, les langages, les outils, les activités professionnelles et le cloud. La ligne descriptive des questions est séparée des réponses. Le CSV original n’est jamais modifié.

Plusieurs questions à choix multiples sont représentées par une colonne par option. Pour ces questions, une case vide signifie généralement que l’option n’a pas été cochée ; le script transforme ces cases en 0 et les sélections en 1. Pour les questions à choix unique, les absences restent des valeurs à imputer.

## Méthode

Le script [`main.py`](../main.py) :

1. charge les réponses et les libellés du questionnaire ;
2. construit le dictionnaire des variables ;
3. conserve les répondants correspondant aux cinq métiers ;
4. utilise les réponses sur les outils, les langages et les activités comme variables ;
5. exclut le métier cible et le salaire des variables explicatives ;
6. sépare les données en ensembles d’apprentissage et de test stratifiés ;
7. apprend l’imputation et l’encodage dans une pipeline ajustée sur l’ensemble d’apprentissage ;
8. compare une baseline, une régression logistique et une forêt aléatoire ;
9. enregistre les tableaux et figures dans `reports/` et les données préparées dans `data/processed/`.

L’accuracy mesure la part totale de prédictions correctes. Le F1 macro et le rappel macro donnent le même poids à chacun des métiers, ce qui est important lorsque les groupes ont des tailles différentes. La matrice de confusion montre quels métiers sont le plus souvent confondus.

## Figures

### Répartition des répondants

![Nombre de répondants par métier cible](../reports/figures/01_repartition_metiers.png)

### Matrice de confusion — forêt aléatoire

![Matrice de confusion du meilleur modèle hors baseline](../reports/figures/02_matrice_confusion.png)

## Conclusion

Les réponses sur les outils et activités contiennent de l’information permettant de distinguer partiellement les métiers. La forêt aléatoire dépasse la baseline sur le jeu de test ; toutefois, son F1 macro de 0,440 indique que la distinction entre les cinq groupes reste imparfaite. La régression logistique obtient un rappel macro légèrement supérieur, ce qui rappelle qu’un seul indicateur ne suffit pas à choisir un modèle.

Le modèle apprend à reconnaître le métier déclaré dans une enquête. Il ne mesure pas les compétences réelles et ne prouve pas qu’une personne est faite pour un poste.

## Limites et améliorations

- Les données datent de 2020 et les outils évoluent rapidement.
- Les participants à une enquête Kaggle ne représentent pas tous les professionnels.
- Les réponses sont déclaratives et ne mesurent pas la maîtrise des outils.
- Les métiers sont déséquilibrés ; les résultats par classe doivent être examinés.
- Les résultats reposent sur une seule partition train/test.
- La recommandation n’a pas été validée par des professionnels ou des utilisateurs.

Les prochaines étapes pourraient inclure une validation croisée répétée, l’analyse des erreurs par métier, la mesure de l’incertitude des scores et une validation de la recommandation auprès d’utilisateurs et d’experts de l’orientation.

## Reproduire l’analyse

Depuis la racine du dépôt, avec Python 3.12 sous Windows :

```powershell
py -3.12 -m venv .venv-datajob
.\.venv-datajob\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-datajob\Scripts\python.exe main.py
```

Le fichier CSV source doit être placé dans `data/raw/`. Pour lancer l’application :

```powershell
.\.venv-datajob\Scripts\python.exe -m streamlit run app/app.py
```

Les cinq notebooks pédagogiques se trouvent dans [`Les_parties/`](../Les_parties/). Pour les exécuter dans VS Code/Jupyter, installer le noyau du projet :

```powershell
.\.venv-datajob\Scripts\python.exe -m ipykernel install --user --name datajob --display-name "Python (datajob)"
```

Le [README](../README.md) présente le dépôt et les commandes de démarrage.
