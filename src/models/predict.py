import joblib

def predict(model_path, X):

    model = joblib.load(model_path)

    predictions = model.predict(X)
    print(predictions)
    return predictions