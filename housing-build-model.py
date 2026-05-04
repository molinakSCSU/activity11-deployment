import io
import pickle
from pathlib import Path

import pandas as pd
import requests
from sklearn.ensemble import RandomForestRegressor
from sklearn.neighbors import KNeighborsRegressor


DATASET_URL = (
    "https://raw.githubusercontent.com/moderndive/moderndive/master/data-raw/"
    "kc_house_data.csv"
)
FEATURE_COLUMNS = ["bedrooms", "bathrooms", "sqft_living", "sqft_lot"]
TARGET_COLUMN = "price"


def load_training_data():
    response = requests.get(DATASET_URL, timeout=60)
    response.raise_for_status()
    data = pd.read_csv(io.StringIO(response.text))
    clean = data[FEATURE_COLUMNS + [TARGET_COLUMN]].dropna()
    return clean[FEATURE_COLUMNS], clean[TARGET_COLUMN]


def save_model(model, destination: Path) -> None:
    with destination.open("wb") as model_file:
        pickle.dump(model, model_file)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    x_train, y_train = load_training_data()

    print("Training KNN model...")
    knn = KNeighborsRegressor(n_neighbors=8)
    knn.fit(x_train, y_train)
    knn_path = base_dir / "house_knn.pkl"
    save_model(knn, knn_path)
    print(f"Saved {knn_path}")

    print("Training Random Forest model...")
    rf = RandomForestRegressor(
        n_estimators=40,
        max_depth=12,
        min_samples_leaf=4,
        random_state=42,
        n_jobs=-1,
    )
    rf.fit(x_train, y_train)
    rf_path = base_dir / "house_rf.pkl"
    save_model(rf, rf_path)
    print(f"Saved {rf_path}")

    print("Model files are ready.")


if __name__ == "__main__":
    main()
