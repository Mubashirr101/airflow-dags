from airflow.sdk import dag,task
from datetime import datetime

@dag(start_date=datetime(2026,1,1),schedule="@daily")
def my_dag():
    
    @task
    def ml_model_1():
        return 1
    @task
    def ml_model_2():
        return 2
    @task
    def ml_model_3():
        return 3

    @task.branch
    def choose_model(accuracies:list[int]):
        if max(accuracies) > 2:
            return "accurate"
        return "inaccurate"
    
    @task.bash
    def accurate():
        return "echo 'accurate'"
    
    @task.bash
    def inaccurate():
        return "echo 'inaccurate'"
    

    accuracies = [ml_model_1(),ml_model_2(),ml_model_3()]
    choose_model(accuracies) >> [accurate(),inaccurate()]
    
my_dag()