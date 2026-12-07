"""Navigation de l’application Streamlit Data Job."""
import streamlit as st

st.set_page_config(page_title="Data Job : enquête Kaggle 2020", page_icon=":material/bar_chart:", layout="wide")
pages = [
    st.Page("app_pages/00_accueil.py", title="Accueil", icon=":material/home:", help="Présentation du projet et lancement de l’analyse reproductible."),
    st.Page("app_pages/01_decouverte.py", title="Découverte", icon=":material/search:", help="Explorez l’enquête et le dictionnaire des variables."),
    st.Page("app_pages/02_profils_recommandation.py", title="Profils", icon=":material/groups:", help="Comparez les profils déclarés et explorez une recommandation indicative."),
    st.Page("app_pages/03_modelisation.py", title="Modélisation", icon=":material/model_training:", help="Consultez les métriques et la matrice de confusion."),
]
page = st.navigation(pages, position="top")
page.run()
