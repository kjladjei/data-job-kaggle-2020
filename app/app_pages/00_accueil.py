"""Présentation et lancement de l’analyse."""
from pathlib import Path
import sys

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

st.title("Métiers de la data : enquête Kaggle 2020")
st.write("Explorez les données, comparez les profils déclarés et consultez les résultats reproductibles.")
st.info("Les résultats décrivent un échantillon déclaratif de 2020. Ils ne constituent ni une évaluation individuelle ni un conseil d’orientation.")
if st.button("Exécuter l’analyse complète", type="primary"):
    from main import run

    with st.spinner("Préparation des données et comparaison des modèles..."):
        results = run()
    st.success(f"Analyse terminée : {results['best_name']} est le meilleur modèle hors baseline.")

scores = ROOT / "reports" / "comparaison_modeles.csv"
if scores.exists():
    st.subheader("Dernière comparaison enregistrée")
    st.dataframe(pd.read_csv(scores), hide_index=True, alt="Métriques des modèles de classification")
else:
    st.warning("Aucun résultat enregistré. Lancez l’analyse avec le bouton ci-dessus ou la commande `python main.py`.")
