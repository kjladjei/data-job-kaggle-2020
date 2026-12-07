"""Résultats d’évaluation du script reproductible."""
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
st.title("Classification et évaluation")
results_path = ROOT / "reports" / "comparaison_modeles.csv"
figure_path = ROOT / "reports" / "figures" / "02_matrice_confusion.png"
if not results_path.exists():
    st.info("Les résultats ne sont pas encore disponibles. Exécutez `python main.py` depuis la racine du projet.")
    st.stop()

scores = pd.read_csv(results_path).sort_values("f1_macro", ascending=False)
st.dataframe(scores, hide_index=True, alt="Comparaison de la baseline et des classifieurs")
st.caption("Le F1 macro accorde le même poids à chacun des cinq métiers. La séparation train/test est stratifiée et les transformations sont apprises sur le train.")
if figure_path.exists():
    st.image(figure_path, caption="Modèle ayant obtenu le meilleur F1 macro hors baseline", alt="La forêt aléatoire obtient le meilleur F1 macro hors baseline.")
