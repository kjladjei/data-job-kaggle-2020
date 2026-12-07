"""Analyse reproductible de l'enquête Kaggle Survey 2020.

Depuis la racine du projet :
    python main.py
    python main.py --input chemin/vers/reponses.csv

Le fichier brut n'est jamais modifié. Les transformations sont appliquées à
une copie en mémoire, et les prétraitements des modèles sont appris sur le train.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
DEFAULT_INPUT = ROOT / "data" / "raw" / "kaggle_survey_2020_responses.csv"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"
PROCESSED = ROOT / "data" / "processed"
TARGET_ROLES = [
    "Data Scientist",
    "Data Analyst",
    "Data Engineer",
    "Machine Learning Engineer",
    "Research Scientist",
]
RANDOM_STATE = 42


def load_survey(path: str | Path = DEFAULT_INPUT) -> tuple[pd.DataFrame, pd.Series]:
    """Charge les réponses et conserve séparément les libellés de questions."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Fichier d'enquête introuvable : {path}")
    raw = pd.read_csv(path, low_memory=False)
    if "Q5" not in raw.columns or raw.empty:
        raise ValueError("Le fichier ne correspond pas au format attendu (colonne Q5 absente).")
    question_labels = raw.iloc[0].fillna("").astype(str)
    responses = raw.iloc[1:].reset_index(drop=True).copy()
    return responses, question_labels


def question_code(column: str) -> str:
    """Extrait le code de question, y compris les volets A/B des choix multiples."""
    match = re.match(r"^(Q\d+(?:_[AB])?)", str(column))
    return match.group(1) if match else ""


def variable_label(column: str, question_labels: pd.Series) -> str:
    """Construit un nom lisible et stable à partir de l'en-tête du CSV."""
    code = question_code(column)
    label = str(question_labels.get(column, "")).strip()
    option = label.rsplit(" - ", 1)[-1].strip() if label else ""
    if option.lower() in {"selected choice", "other", ""}:
        option = str(column).split("_")[-1]
    option = re.sub(r"[^\w]+", "_", option, flags=re.UNICODE).strip("_")
    return f"{code} — {option}" if option else str(column)


def build_variable_dictionary(
    responses: pd.DataFrame, question_labels: pd.Series
) -> pd.DataFrame:
    """Produit un dictionnaire qui distingue questions simples et multisélections."""
    groups: dict[str, list[str]] = {}
    for column in responses.columns:
        code = question_code(column)
        if code:
            groups.setdefault(code, []).append(column)
    rows = []
    for code, columns in groups.items():
        prompt = str(question_labels.get(columns[0], "")).strip()
        prompt = prompt.split(" - Selected Choice")[0].strip()
        multi = any("_Part_" in col or "_OTHER" in col for col in columns)
        rows.append(
            {
                "code": code,
                "question": prompt,
                "type": "choix multiples" if multi else "choix unique",
                "nb_colonnes": len(columns),
                "taux_reponse_pct": round(responses[columns].notna().any(axis=1).mean() * 100, 1),
            }
        )
    return pd.DataFrame(rows).sort_values("code").reset_index(drop=True)


def prepare_dataset(
    responses: pd.DataFrame, question_labels: pd.Series, roles: list[str] | None = None
) -> pd.DataFrame:
    """Construit les features sans utiliser les informations de métier ou de salaire.

    Les cases vides des colonnes à choix multiples deviennent 0 (option non cochée).
    Les réponses simples restent catégorielles et seront imputées/encodées dans
    une pipeline ajustée exclusivement sur les données d'apprentissage.
    """
    roles = roles or TARGET_ROLES
    if "Q5" not in responses.columns:
        raise ValueError("La colonne Q5 (métier déclaré) est absente.")
    selected = responses.loc[responses["Q5"].isin(roles)].copy()
    if selected.empty:
        raise ValueError("Aucun répondant ne correspond aux métiers cibles.")

    feature_columns = []
    for column in selected.columns:
        code = question_code(column)
        number_match = re.match(r"^Q(\d+)", code)
        if not number_match:
            continue
        number = int(number_match.group(1))
        if number == 5 or number in {24, 25}:
            continue
        if 6 <= number <= 23 or 26 <= number <= 39:
            feature_columns.append(column)

    frame = selected[feature_columns].copy()
    for column in feature_columns:
        if "_Part_" in column or "_OTHER" in column:
            frame[column] = selected[column].notna().astype("int8")
        else:
            frame[column] = selected[column].replace(r"^\s*$", pd.NA, regex=True)
    frame = pd.concat(
        [selected["Q5"].astype(str).rename("metier"), frame], axis=1
    )
    frame.attrs["question_labels"] = question_labels
    return frame.reset_index(drop=True)


def _preprocessor(features: pd.DataFrame) -> ColumnTransformer:
    categorical = features.select_dtypes(include=["object", "string", "category"]).columns.tolist()
    numeric = [column for column in features.columns if column not in categorical]
    categorical_pipeline = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    ) if categorical else "drop"
    numeric_pipeline = Pipeline(
        [("imputer", SimpleImputer(strategy="most_frequent")), ("scale", StandardScaler(with_mean=False))]
    )
    return ColumnTransformer(
        [("categorical", categorical_pipeline, categorical), ("numeric", numeric_pipeline, numeric)],
        remainder="drop",
    )


def train_and_evaluate(data: pd.DataFrame) -> dict[str, Any]:
    """Compare une baseline et deux classifieurs avec une séparation stratifiée."""
    y = data["metier"].astype(str)
    X = data.drop(columns="metier")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y
    )
    model_factories = {
        "Référence majoritaire": lambda: DummyClassifier(strategy="most_frequent"),
        "Régression logistique": lambda: LogisticRegression(
            max_iter=1200, class_weight="balanced", random_state=RANDOM_STATE
        ),
        "Forêt aléatoire": lambda: RandomForestClassifier(
            n_estimators=200, min_samples_leaf=2, class_weight="balanced_subsample",
            random_state=RANDOM_STATE, n_jobs=-1,
        ),
    }
    metrics = []
    fitted = {}
    predictions = {}
    for name, factory in model_factories.items():
        model = Pipeline([("preparation", _preprocessor(X_train)), ("modele", factory())])
        model.fit(X_train, y_train)
        prediction = model.predict(X_test)
        metrics.append(
            {
                "modele": name,
                "accuracy": accuracy_score(y_test, prediction),
                "f1_macro": f1_score(y_test, prediction, average="macro", zero_division=0),
                "recall_macro": recall_score(y_test, prediction, average="macro", zero_division=0),
            }
        )
        fitted[name] = model
        predictions[name] = prediction
    scores = pd.DataFrame(metrics).sort_values("f1_macro", ascending=False).reset_index(drop=True)
    best_name = (
        scores.loc[scores["modele"] != "Référence majoritaire"]
        .iloc[0]["modele"]
    )
    return {
        "scores": scores,
        "models": fitted,
        "predictions": predictions,
        "best_name": best_name,
        "y_test": y_test,
        "classes": sorted(y.unique()),
        "report": classification_report(
            y_test, predictions[best_name], labels=sorted(y.unique()), zero_division=0,
            output_dict=True,
        ),
        "confusion": confusion_matrix(y_test, predictions[best_name], labels=sorted(y.unique())),
    }


def role_profiles(data: pd.DataFrame) -> pd.DataFrame:
    """Calcule les profils d'utilisation des réponses à choix multiples."""
    columns = [column for column in data.columns if "_Part_" in column or "_OTHER" in column]
    if not columns:
        return pd.DataFrame(index=sorted(data["metier"].unique()))
    binary = data[columns].apply(pd.to_numeric, errors="coerce").fillna(0)
    binary["metier"] = data["metier"].values
    return binary.groupby("metier").mean().mul(100).round(1)


def recommend_roles(profile: dict[str, int], profiles: pd.DataFrame, top_n: int = 3) -> pd.Series:
    """Classe les métiers selon la fréquence des compétences cochées par l'utilisateur."""
    available = [name for name, selected in profile.items() if selected and name in profiles.columns]
    if not available:
        raise ValueError("Sélectionnez au moins une compétence disponible dans les profils.")
    return profiles[available].mean(axis=1).sort_values(ascending=False).head(top_n)


def _save_reports(data: pd.DataFrame, responses: pd.DataFrame, labels: pd.Series) -> dict[str, Any]:
    REPORTS.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)

    dictionary = build_variable_dictionary(responses, labels)
    dictionary.to_csv(REPORTS / "dictionnaire_variables.csv", index=False, encoding="utf-8-sig")
    data.to_csv(PROCESSED / "donnees_analyse.csv", index=False, encoding="utf-8-sig")
    profiles = role_profiles(data)
    profiles.to_csv(REPORTS / "frequences_competences_par_metier.csv", encoding="utf-8-sig")

    counts = data["metier"].value_counts().reindex(TARGET_ROLES).dropna()
    fig, ax = plt.subplots(figsize=(9, 5))
    counts.sort_values().plot.barh(ax=ax, color="#2878a5")
    ax.set(title="Répondants par métier cible — Kaggle Survey 2020", xlabel="Effectif", ylabel="")
    fig.tight_layout()
    fig.savefig(FIGURES / "01_repartition_metiers.png", dpi=160)
    plt.close(fig)

    results = train_and_evaluate(data)
    results["scores"].to_csv(REPORTS / "comparaison_modeles.csv", index=False, encoding="utf-8-sig")
    fig, ax = plt.subplots(figsize=(7, 6))
    image = ax.imshow(results["confusion"], cmap="Blues")
    ax.set_xticks(range(len(results["classes"])), results["classes"], rotation=35, ha="right")
    ax.set_yticks(range(len(results["classes"])), results["classes"])
    ax.set(xlabel="Métier prédit", ylabel="Métier observé", title=f"Matrice de confusion — {results['best_name']}")
    for row in range(len(results["classes"])):
        for col in range(len(results["classes"])):
            ax.text(col, row, str(results["confusion"][row, col]), ha="center", va="center")
    fig.colorbar(image, ax=ax, label="Effectif")
    fig.tight_layout()
    fig.savefig(FIGURES / "02_matrice_confusion.png", dpi=160)
    plt.close(fig)
    results["profiles"] = profiles
    return results


def run(input_path: str | Path = DEFAULT_INPUT) -> dict[str, Any]:
    """Exécute le parcours complet et écrit les résultats reproductibles."""
    responses, labels = load_survey(input_path)
    data = prepare_dataset(responses, labels)
    results = _save_reports(data, responses, labels)
    print(f"Répondants bruts : {len(responses):,} | colonnes : {responses.shape[1]}")
    print(f"Répondants des cinq métiers : {len(data):,} | variables explicatives : {data.shape[1] - 1}")
    print("\nComparaison sur le même jeu de test stratifié :")
    print(results["scores"].to_string(index=False, float_format=lambda value: f"{value:.3f}"))
    print(f"\nMeilleur modèle hors baseline : {results['best_name']}")
    print(f"Rapports enregistrés dans : {REPORTS}")
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="Chemin du CSV Kaggle brut")
    args = parser.parse_args()
    run(args.input)


if __name__ == "__main__":
    main()
