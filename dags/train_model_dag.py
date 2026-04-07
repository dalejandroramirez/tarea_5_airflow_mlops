from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd

from src.data.load_data import load_dataset
from src.data.validate import validate_date
from src.data.preprocess import prepare_features
from src.models.train import train_model
from src.utils.email_notification import send_status_email, success_email, failure_email 


DATA_PATH = "/opt/airflow/data/house_data.csv"
MODEL_PATH = "/opt/airflow/src/weigths/house_model.pkl"


def load_task(ti):
    df = load_dataset(DATA_PATH)
    if df is None:
        raise ValueError("load_dataset returned None")
    ti.xcom_push(key="data", value=df.to_dict())
    return df.to_dict()

def validate_task(ti):

    data = ti.xcom_pull(task_ids="load_dataset", key="data")

    df = pd.DataFrame(data)
    

    df = validate_date(df)

    ti.xcom_push(key="validated_data", value=df.to_dict())


def preprocess_task(ti):

    data = ti.xcom_pull(task_ids="validate_dataset",    
        key="validated_data")

    df = pd.DataFrame(data)

    X, y = prepare_features(df)

    ti.xcom_push(
        key="processed_data",
        
        value={
            "X": X.values.tolist(),
            "y": y.tolist()
        }
    )


def train_task(ti):

    data = ti.xcom_pull(
        task_ids="preprocess_features",
        key="processed_data")

    X = pd.DataFrame(data["X"])
    y = data["y"]
    
    print(X,y)

    status = train_model(X, y, MODEL_PATH)

    ti.xcom_push(key="status", value=status)




with DAG(

    dag_id="train_model_pipeline",

    start_date=datetime(2024,1,1),
    schedule="* * * * *",
    catchup=False,
    tags=["ml","training"]

) as dag:


    load = PythonOperator(
        task_id="load_dataset",
        python_callable=load_task
    )


    validate = PythonOperator(
        task_id="validate_dataset",
        python_callable=validate_task
    )


    preprocess = PythonOperator(
        task_id="preprocess_features",
        python_callable=preprocess_task
    )


    train = PythonOperator(
        task_id="train_model",
        python_callable=train_task,
        on_success_callback=success_email,
        on_failure_callback=failure_email
    )


    load >> validate >> preprocess >> train