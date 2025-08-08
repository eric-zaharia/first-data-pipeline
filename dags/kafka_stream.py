from datetime import datetime

from airflow.decorators import dag
from airflow.providers.standard.operators.python import PythonOperator

default_args = {
    'owner': 'eric',
    'start_date': datetime(2025, 8, 4),
    'log_remote': False,
}

def get_data():
    import requests

    res = requests.get("https://randomuser.me/api/")
    res = res.json()
    res = res["results"][0]

    return res

def format_data(response):
    data = {
        'first_name': response["name"]["first"],
        'last_name': response["name"]["last"],
        'email': response["email"],
        'gender': response["gender"],
        'postcode': response['location']['postcode'],
        'dob': response["dob"]["date"],
        'registered_date': response["registered"]["date"],
        'picture': response["picture"]["medium"],
    }

    return data


def stream_data():
    import json
    from kafka import KafkaProducer
    import time
    import logging

    producer = KafkaProducer(
        bootstrap_servers=['broker:29092'],
        max_block_ms=5000
    )

    curr_time = time.time()
    while True:
        if time.time() - curr_time > 60:
            break
        try:
            response = get_data()
            data = format_data(response)
            producer.send('users_created', json.dumps(data).encode('utf-8'))
        except Exception as e:
            logging.error("Error: ", e)
            continue


@dag(
    default_args=default_args,
    schedule='@daily',
    catchup=False,
)
def user_automation():
    streaming_task = PythonOperator(
        task_id='stream_data_from_api',
        python_callable=stream_data
    )

user_automation()