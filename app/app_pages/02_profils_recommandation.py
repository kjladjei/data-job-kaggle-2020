"""Profils observés et recommandation exploratoire."""
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from main import load_survey, prepare_dataset, recommend_roles, role_profiles

st.title("Profils et pistes professionnelles")
try:
    responses, labels = load_survey()
    data = prepare_dataset(responses, labels)
except (FileNotFoundError, ValueError) as error:
    st.error(str(error))
    st.stop()

profiles = role_profiles(data)
roles = profiles.index.tolist()
selected_role = st.selectbox("Métier à examiner", roles)
role_counts = data["metier"].value_counts().rename("effectif")
st.bar_chart(role_counts, horizontal=True, x_label="Nombre de répondants", alt="Effectifs des cinq métiers étudiés")

options = [column for column in profiles.columns if column.startswith("Q7_") or column.startswith("Q23_")]
labels_by_option = {
    column: f"{labels.get(column, column).rsplit(' - ', 1)[-1]} ({column})"
    for column in options
}
st.subheader("Fréquences des compétences cochées")
st.caption("Les fréquences décrivent les réponses au questionnaire ; elles ne mesurent pas une maîtrise individuelle.")
if options:
    selected_profile = profiles.loc[[selected_role], options].T.rename(
        columns={selected_role: "% des répondants"}
    ).sort_values("% des répondants", ascending=False).head(30)
    st.dataframe(selected_profile, alt="Compétences déclarées par le métier sélectionné")
    st.subheader("Recommandation exploratoire")
    selected = st.multiselect(
        "Compétences que vous souhaitez explorer",
        options,
        format_func=lambda value: labels_by_option[value],
    )
    if selected:
        try:
            recommendations = recommend_roles(
                {option: int(option in selected) for option in options}, profiles
            )
            st.dataframe(
                recommendations.rename(
                    "fréquence moyenne des compétences sélectionnées"
                ).to_frame(),
                alt="Métiers classés selon la fréquence des compétences sélectionnées",
            )
        except ValueError as error:
            st.warning(str(error))
else:
    st.info("Aucune colonne de réponses multiples n’a été trouvée pour ces thèmes.")
