from datetime import datetime, timedelta
import time

from airflow.sdk import DAG
# from airflow.operators.postgres_operator import PostgresOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator, BranchPythonOperator

from utils import dag_doc, task_1_doc


default_args={
    "owner": "ensf612-team",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
    # 'queue': 'bash_queue',
    # 'pool': 'backfill',
    # 'priority_weight': 10,
    # 'end_date': datetime(2016, 1, 1),
    # 'wait_for_downstream': False,
    # 'execution_timeout': timedelta(seconds=300),
    # 'on_failure_callback': some_function, # or list of functions
    # 'on_success_callback': some_other_function, # or list of functions
    # 'on_retry_callback': another_function, # or list of functions
    # 'sla_miss_callback': yet_another_function, # or list of functions
    # 'on_skipped_callback': another_function, #or list of functions
    # 'trigger_rule': 'all_success'
}

def choose_branch():
    import random

    time.sleep(3)
    condition = random.choice([True, False])
    if condition:
        return "task_a"
    else:
        return "task_b"


with DAG(
    "A_First_Dag_with_Branching",
    description="A simple tutorial DAG with branching",
    schedule=timedelta(days=1),
    start_date=datetime(2021, 1, 1),
    catchup=False,
    tags=["example"],
    default_args=default_args,
) as dag:
    dag.doc_md = dag_doc
    task_1 = BashOperator(
        task_id="print_date",
        bash_command="echo Dag Triggered on: $(date)",
    )
    task_1.doc_md = task_1_doc

    branch = BranchPythonOperator(
        task_id="branch_task",
        python_callable=choose_branch
    )

    task_a = BashOperator(
        task_id="task_a",
        bash_command="echo Task A was executed",
    )

    task_b = PythonOperator(
        task_id="task_b",
        python_callable=lambda: print("Task B was executed"),
    )

    final_task = BashOperator(
        task_id="final_task",
        bash_command="echo This is the final task executed after branching",
        trigger_rule="none_failed_min_one_success", # Ensures execution if at least one upstream task succeeded
    )

    task_1 >> branch >> [task_a, task_b] >> final_task

