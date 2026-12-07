# Journal des décisions

| N° | Jour | Décision | Pourquoi | Vérification | Limite |
|---|---|---|---|---|---|
| 1 | J1 | Parcours actuel (main.py + app/ + Les_parties/) | Garder le pipeline, l'interface et les notebooks pédagogiques identifiables | Exécution de main.py et démarrage de l'application Streamlit | La logique du pipeline est centralisée dans main.py |
| 2 | J1 | Pipeline de prétraitement reproductible | Éviter les divergences entre fichiers CSV (preprocessed vs survey_final) | run_pipeline() produit le même résultat à chaque exécution | Les mappings (âge, salaire) sont codés en dur |
| 3 | J1 | La colonne cible est exclue des features | Éviter le data leakage (la cible ne doit pas être utilisée pour se prédire elle-même) | Vérification dans le code : feature_columns exclut target_column | L'utilisateur peut encore sélectionner manuellement la cible dans les features |
| 4 | J1 | Baseline systématique (classe majoritaire) | Savoir si le modèle apporte réellement quelque chose par rapport à une prédiction naïve | Comparaison F1 macro modèle vs baseline | Baseline 'most_frequent' ne fonctionne pas bien si les classes sont équilibrées |
| 5 | J1 | Métriques : accuracy + F1 macro + recall macro | L'accuracy seule peut masquer de mauvais résultats sur les classes minoritaires | Calcul automatique dans main.py | — |
| 6 | J1 | Conservation de 5 métiers cibles | Se concentrer sur les métiers Data principaux | Filtrage dans main.py | Les métiers moins représentés (ex: DBA) sont exclus |
