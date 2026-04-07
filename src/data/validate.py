from datetime import datetime

def validate_date(df):

    today = datetime.now().strftime("%Y-%m-%d")

    if today not in df["date"].values:
        print("Dataset is not from today's date")

    return df