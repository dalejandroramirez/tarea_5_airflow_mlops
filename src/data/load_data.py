import pandas as pd


def load_dataset(path):

    df = pd.read_csv(path)

    # convertir fecha
    df["date"] = pd.to_datetime(df["date"], format="%Y%m%dT%H%M%S")

    # convertir a formato requerido
    df["date"] = df["date"].dt.strftime("%Y-%m-%d")

    return df