import pandas as pd

def build_features(data):
    if not data:
        return pd.DataFrame()

    df = pd.DataFrame(data)

    # Sort correctly
    df = df.sort_values(by=["product_id", "week_index"])

    # Lag features
    df["lag_1"] = df.groupby("product_id")["total_sold"].shift(1)
    df["lag_2"] = df.groupby("product_id")["total_sold"].shift(2)

    # Rolling mean
    df["rolling_mean_3"] = (
        df.groupby("product_id")["total_sold"]
        .rolling(window=3)
        .mean()
        .reset_index(level=0, drop=True)
    )

    # Drop rows with NaNs (created by lag/rolling)
    df = df.dropna()

    return df
