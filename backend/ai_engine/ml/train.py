import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

from ai_engine.ml.dataset import build_weekly_demand_dataset
from ai_engine.ml.features import build_features



MODEL_PATH = "ai_engine/ml/model.pkl"


def train_demand_model():
    # Step 1: Build dataset
    data = build_weekly_demand_dataset()
    df = build_features(data)

    if df.empty:
        raise ValueError("Not enough data to train the model")

    # Step 2: Select features and target
    X = df[["lag_1", "lag_2", "rolling_mean_3"]]
    y = df["target_next_week"]

    # Step 3: Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )


    # Step 4: Train model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Step 5: Predict
    y_pred = model.predict(X_test)

    # Step 6: Evaluate
    from ai_engine.ml.evaluation import evaluate_model
    metrics = evaluate_model(y_test, y_pred)

    # Step 7: Save model
    joblib.dump(model, MODEL_PATH)

    score = model.score(X_test, y_test)


    return {
    "status": "Model trained successfully",
    "r2_score": round(score, 3),
    "evaluation": metrics,
    "samples_used": len(df)
}

    


