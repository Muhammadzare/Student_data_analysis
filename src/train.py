from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

def main():
    project_root = Path(__file__).resolve().parent.parent
    data_path = project_root / "data" / "students.csv"

    if not data_path.exists():
        raise FileNotFoundError(f"Dataset not found at: {data_path}")

    df = pd.read_csv(data_path)

    X = df[["study_hours_per_week", "attendance_percent", "previous_grade"]]
    y = df["final_grade"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(random_state=42)
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    print("MAE:", mean_absolute_error(y_test, pred))
    print("R2 :", r2_score(y_test, pred))

if __name__ == "__main__":
    main()
