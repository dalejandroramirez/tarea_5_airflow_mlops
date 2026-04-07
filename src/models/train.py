from sklearn.linear_model import LinearRegression
import joblib

def train_model(X, y, model_path):

    model = LinearRegression()

    model.fit(X, y)

    joblib.dump(model, model_path)

    return "success"