def prepare_features(df):

    features = [
        "bedrooms",
        "bathrooms",
        "sqft_living",
        "floors",
        "grade",
        "sqft_lot"
    ]

    X = df[features]

    y = df["price"]

    return X, y