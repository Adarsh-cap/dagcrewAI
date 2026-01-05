from airflow.decorators import dag, task
from datetime import datetime
import requests

@dag(
    dag_id='welcome_dag_taskflow',
    start_date=datetime(2024, 8, 20),
    schedule='@hourly',  # Use 'schedule' instead of 'schedule_interval'
    catchup=False,
    tags=['example']
)
def welcome_dag():

    @task()
    def print_welcome():
        print('Welcome to Airflow!')

    @task()
    def print_date():
        print(f'Today is {datetime.totday().date()}')

    @task()
    def print_random_quote():
        response = requests.get("https://api.quotable.io/random", verify=False)
        quote = response.json()['content']
        print(f'Quote of the day: \"{quote}\"')

    @task()
    def print_final():
        print('Goodbye from Airflow!')


    print_welcome() >> print_date() >> print_random_quote() >> print_final()

welcome_dag()