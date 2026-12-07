"""Exploration des données sources et dictionnaire des variables."""
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from main import build_variable_dictionary, load_survey

st.title("Découverte et préparation")
try:
    responses, labels = load_survey()
except (FileNotFoundError, ValueError) as error:
    st.error(str(error))
    st.stop()

left, right = st.columns(2)
left.metric("Réponses", f"{len(responses):,}")
right.metric("Colonnes", f"{responses.shape[1]:,}")
st.caption("La première ligne descriptive a été séparée des réponses. Le fichier brut n’est pas modifié.")
st.subheader("Aperçu des réponses")
st.dataframe(responses[["Q1", "Q4", "Q5"]].head(10), hide_index=True, alt="Extrait des réponses à trois questions")
st.subheader("Dictionnaire des variables")
dictionary = build_variable_dictionary(responses, labels)
st.dataframe(dictionary, hide_index=True, alt="Questions, types et taux de réponse")
