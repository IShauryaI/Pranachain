"""Check the main scores in the README on records held back from training.

    pip install pandas scikit-learn==1.7.2 joblib
    python check_results.py
"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent


def show(name: str, answer, guess) -> None:
    print(f"{name}: {accuracy_score(answer, guess):.1%} accuracy, finds {recall_score(answer, guess):.1%}, {len(answer):,} held-back records")


def kidney() -> None:
    data = pd.read_csv(ROOT / "ML Models/Week-8-CKD/ckd_40k_with_creatinine.csv")
    inputs, answer = data.drop(columns="class"), (data["class"] == "ckd").astype(int)
    train_x, test_x, train_y, test_y = train_test_split(inputs, answer, test_size=0.2, random_state=42, stratify=answer)
    models = [
        ("forest", RandomForestClassifier(200, max_depth=20, random_state=42, n_jobs=-1)),
        ("boosting", GradientBoostingClassifier(random_state=42)),
        ("logistic", LogisticRegression(max_iter=1000)),
    ]
    model = make_pipeline(StandardScaler(), VotingClassifier(models, voting="soft")).fit(train_x, train_y)
    show("Kidney disease (records made by a script)", test_y, model.predict(test_x))


def diabetes() -> None:
    folder = ROOT / "Diabetes/Updated final diabetes"
    data = pd.read_csv(folder / "diabetes_dataset.csv")
    inputs = data[joblib.load(folder / "rf_features.pkl")].to_numpy()
    _, test_x, _, test_y = train_test_split(inputs, data.diagnosed_diabetes.to_numpy(), test_size=0.2, random_state=42)
    show("Diabetes", test_y, joblib.load(folder / "random_forest_model.pkl").predict(test_x))


if __name__ == "__main__":
    kidney()
    diabetes()
