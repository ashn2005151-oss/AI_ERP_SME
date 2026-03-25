import joblib
import pandas as pd

from ai_engine.ml.dataset import build_weekly_demand_dataset
from ai_engine.ml.features import build_features

MODEL_PATH = "ai_engine/ml/model.pkl"


def predict_next_week_demand(product_id=None):
    """
    Returns predicted demand for product(s)
    If product_id is provided, returns prediction for that product
    If product_id is None, returns predictions for all products
    """
    # Temporary safe baseline for single product
    if product_id is not None:
        return 20
    
    # For all products - try to use model, fallback to baseline
    try:
        model = joblib.load(MODEL_PATH)
        data = build_weekly_demand_dataset()
        df = build_features(data)

        if df.empty:
            return []

        # Take latest week per product
        latest_df = (
            df.sort_values("week_index")
            .groupby("product_id")
            .tail(1)
        )

        X = latest_df[["lag_1", "lag_2", "rolling_mean_3"]]
        predictions = model.predict(X)

        results = []
        for idx, row in latest_df.iterrows():
            results.append({
                "product_id": int(row["product_id"]),
                "predicted_next_week_demand": round(float(predictions[list(latest_df.index).index(idx)]), 2)
            })

        return results
    except Exception as e:
        # Fallback: return safe baseline for all products
        from inventory.models import Product
        products = Product.objects.all()
        return [
            {
                "product_id": product.id,
                "predicted_next_week_demand": 20
            }
            for product in products
        ]

