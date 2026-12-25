
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    GridSearchCV
)

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "dataset" / "heart.csv"
OUTPUT_PATH = Path(__file__).resolve().parent

df = pd.read_csv(DATA_PATH)

X = df.drop(columns=["target"])
y = df["target"]

# --------------------------------------------------
# 2. TRAIN-TEST SPLIT
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# --------------------------------------------------
# 3. DEFINE PIPELINES AND PARAMETER GRIDS
# --------------------------------------------------

experiments = {

    "Random Forest": {
        "pipeline": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("model", RandomForestClassifier(random_state=42))
        ]),
        "params": {
            "model__n_estimators": [200, 300, 500],
            "model__max_depth": [None, 4, 6, 8],
            "model__min_samples_split": [2, 5, 10],
            "model__min_samples_leaf": [1, 2, 4],
            "model__max_features": ["sqrt", 0.8]
        }
    },

    "SVM": {
        "pipeline": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("model", SVC(probability=True, random_state=42))
        ]),
        "params": [
            {
                "model__kernel": ["linear"],
                "model__C": [0.01, 0.1, 1, 10, 100]
            },
            {
                "model__kernel": ["rbf"],
                "model__C": [0.1, 1, 10, 100],
                "model__gamma": ["scale", 0.01, 0.1, 1]
            }
        ]
    },

    "Logistic Regression": {
        "pipeline": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("model", LogisticRegression(max_iter=3000))
        ]),
        "params": {
            "model__C": [0.01, 0.1, 1, 10, 100],
            "model__solver": ["liblinear", "lbfgs"],
            "model__class_weight": [None, "balanced"]
        }
    }
}

# --------------------------------------------------
# 4. GRID SEARCH AND EVALUATION
# --------------------------------------------------

results = []

for name, experiment in experiments.items():

    print("\n" + "=" * 55)
    print("TUNING:", name)
    print("=" * 55)

    grid = GridSearchCV(
        estimator=experiment["pipeline"],
        param_grid=experiment["params"],
        scoring="f1",
        cv=cv,
        n_jobs=-1,
        verbose=1
    )

    grid.fit(X_train, y_train)

    best_model = grid.best_estimator_

    predictions = best_model.predict(X_test)
    probabilities = best_model.predict_proba(X_test)[:, 1]

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)
    auc = roc_auc_score(y_test, probabilities)

    print("\nBest CV F1:", grid.best_score_)
    print("Best parameters:", grid.best_params_)

    print("\nTEST RESULTS")
    print("Accuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1-score:", f1)
    print("ROC-AUC:", auc)

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    # Save each tuned pipeline
    filename = name.lower().replace(" ", "_") + "_heart_tuned.joblib"
    joblib.dump(best_model, OUTPUT_PATH / filename)

    results.append({
        "Model": name,
        "Best CV F1": grid.best_score_,
        "Test Accuracy": accuracy,
        "Test Precision": precision,
        "Test Recall": recall,
        "Test F1": f1,
        "Test ROC-AUC": auc,
        "Best Parameters": str(grid.best_params_)
    })

# --------------------------------------------------
# 5. SAVE FINAL COMPARISON
# --------------------------------------------------

results_df = pd.DataFrame(results)

results_df.to_csv(
    OUTPUT_PATH / "heart_tuned_comparison.csv",
    index=False
)

print("\n" + "=" * 55)
print("TUNED HEART DISEASE MODEL COMPARISON")
print("=" * 55)

print(results_df.round(4).to_string(index=False))

print("\nTUNING EXPERIMENT COMPLETED!")
 