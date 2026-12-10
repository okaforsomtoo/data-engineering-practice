from datetime import datetime, timedelta
from airflow.sdk import DAG, task, get_current_context


with DAG(                           #defining the workflow and its schedule(settings)
    dag_id="my_first_dag",           
    schedule=None,                  #don't run the DAG automatically, only when I trigger it manually
    start_date=datetime(2026, 1,1),
    catchup=False,                   #don't run the DAG for any dates before the start date
) as dag:

    @task                           #turns the function into a task that can be executed by Airflow
    def extract():
        print("Reading people.csv")
        return 10
    
    @task(retries=2, retry_delay=timedelta(seconds=10))  #specifies that the task should be retried up to 2 times with a 10 second delay between retries. This is also known as a decorator, which is a way to modify the behavior of a function without changing its code.
    def transform(row_count):
        """Simulate a transient failure on the first attempt."""
        context = get_current_context()
        attempt = context["ti"].try_number
        print(f"This is attempt {attempt}")
        if attempt ==1:
            raise ValueError("Temporary failure, simulating a network blip") #simulate an error during the transformation step
        return row_count  

    @task
    def load(row_count):
        print(f"Writing {row_count} rows to high_earners.csv")

    load(transform(extract()))          #specifies the order of execution, extract runs first, then transform, then load