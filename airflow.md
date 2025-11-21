| Use Case                           | Use ETL | Use ELT |
| ---------------------------------- | ------- | ------- |
| Legacy system (small compute)      | ✔       | ❌       |
| Modern cloud warehouse             | ❌       | ✔       |
| You need clean data before storage | ✔       | ❌       |
| You need scalability               | ❌       | ✔       |


🚀 6. Where Airflow Fits In

Airflow is not a transformation engine.
Airflow is an orchestrator.

Meaning:

It schedules

It orders tasks

It retries failed tasks

It monitors workflows

It connects all tools together

Airflow will:

✔ Extract data
✔ Load data
✖️ NOT transform heavy data directly (instead it triggers Spark/DBT/Snowflake to do so)


4. Airflow Workflows = DAGs

Your slide says:

Workflows in Airflow are implemented as DAGs (Directed Acyclic Graphs).
(Page 3) 

apache-airflow-introduction

A DAG is:

Directed → has order

Acyclic → cannot loop

Graph → nodes (tasks) and edges (dependencies)

This structure ensures:

reliable execution

clear flow

no infinite loops


🧩 Airflow exists because real pipelines are complex.

Real data workflows need:

conditional logic

retries

parallel execution

waiting for files

polling for APIs

connecting to databases

kicking off Spark jobs

sending emails

running ML pipelines

managing time zones

tracking what succeeded/failed

Cron cannot do this.

Airflow can.



Below is a **complete, super-detailed Airflow Cheat Sheet** covering EVERYTHING in your two lecture PDFs, with **clear explanations of every function, concept, operator, sensor, hook, and rule**.

This is formatted like a **professional GitHub README**, ready to paste into a repo.

---

# 📘 **Apache Airflow — Complete Cheat Sheet**

### *ENSF 612 — Based on Lecture PDFs*

(Introduction + Branching, Trigger Rules, XComs, TaskFlow, Sensors, Hooks)
✔ Explains every concept
✔ Deep explanations
✔ Easy to memorize
✔ GitHub-ready formatting

---

# # 🧭 **1. What Airflow Is**

**Airflow = Workflow Orchestrator**
It manages **when**, **how**, and **in what order** tasks run.

Airflow does *not* transform heavy data — it **orchestrates** jobs such as:

* Spark jobs
* SQL scripts
* Python code
* Bash scripts
* Machine Learning pipelines

---

# # 🚀 **2. Key Airflow Components**

From slides (Introduction PDF, p.4):

### ⚙ Scheduler

* Decides **when** tasks should run.
* Triggers DAGs based on schedule interval.
* Sends tasks to the executor.

### ⚙ Executor

* Actually **runs** the tasks.
* Can be:

  * SequentialExecutor
  * LocalExecutor
  * CeleryExecutor (distributed)
  * KubernetesExecutor

### 🌐 Webserver

* UI dashboard.
* Shows DAGs, tasks, logs, graph views, retries, failures.

### 🗄 Metadata Database

* Tracks:

  * DAG runs
  * Task states
  * XComs
  * Schedules
  * Logs metadata

### 📁 DAGs Folder

* Directory containing all `.py` DAG files.
* Airflow continuously scans it.

---

# # 📂 **3. Core Concepts**

### **DAG (Directed Acyclic Graph)**

A workflow with:

* **Nodes** → Tasks
* **Edges** → Dependencies
* **No cycles**

Defines *how tasks depend on one another* — not the logic itself.

---

### **Task**

Smallest execution unit.

3 types:

1. **Operators** → Predefined task templates
2. **Sensors** → Wait for external events
3. **@task (TaskFlow)** → Python function as task

---

# # ✍️ **4. How to Define a DAG (3 Methods)**

Slides (Advanced PDF p.3):

---

### **Method 1: Context Manager (Most Common)**

```python
from airflow import DAG

with DAG(
    dag_id="my_dag",
    start_date=datetime(2023, 1, 1),
    schedule_interval="@daily"
):
    t1 = EmptyOperator(task_id="start")
```

---

### **Method 2: Classic Constructor**

```python
dag = DAG("my_dag", start_date=..., schedule_interval="...")

t1 = EmptyOperator(task_id="task1", dag=dag)
```

---

### **Method 3: TaskFlow API (@dag)**

```python
@dag(schedule="@daily")
def my_dag():
    @task
    def run():
        print("hi")

    run()

my_dag()
```

---

# # 🔧 **5. Operators (Tasks That DO Something)**

Slides (Intro p.10)

Operators = **blueprints/templates** for tasks.

Common operators:

---

### 🐍 **PythonOperator**

Runs a Python function.

```python
from airflow.operators.python import PythonOperator

def extract():
    print("Extracting...")

PythonOperator(
    task_id="extract",
    python_callable=extract
)
```

---

### 💥 **BashOperator**

Runs a bash command.

```python
BashOperator(
    task_id="list_files",
    bash_command="ls -la"
)
```

---

### 📧 **EmailOperator**

Sends email.

```python
EmailOperator(
    task_id='notify',
    to='admin@example.com',
    subject='DAG Done',
    html_content='All tasks finished.'
)
```

---

# # 🔁 **6. Setting Dependencies**

Slides (Intro p.11)

### **Bitshift Operators**

```python
task1 >> task2   # task1 runs BEFORE task2
task3 << task1   # task1 runs AFTER task3
```

### **Lists supported**

```python
task1 >> [task2, task3]
```

### **Explicit Methods**

```python
task1.set_downstream(task2)
task2.set_upstream(task3)
```

---

# # 🌲 **7. Branching — Choose Which Task Runs**

Slides (Advanced PDF p.5)

Used to *pick a path* dynamically.

### Using `@task.branch`

```python
from airflow.decorators import task

@task.branch
def choose_path():
    if datetime.now().weekday() == 0:
        return "task_monday"
    return "task_other"
```

### IMPORTANT Rules

* Must return a **task_id** string (or list of task_ids)
* Downstream tasks not chosen → **skipped**
* Cannot return a task object, only its ID

---

# # 🎯 **8. Trigger Rules — When a Task Should Run**

Slides (Advanced PDF p.6)

Default:

```
all_success
```

Means:

* Task runs **only** if all upstream tasks succeeded.

---

### Full list you must memorize:

| Trigger Rule               | Meaning                                           |
| -------------------------- | ------------------------------------------------- |
| **all_success (default)**  | Run only if *all* upstream tasks succeed          |
| **all_failed**             | Run only if *all* upstream tasks failed           |
| **one_success**            | Run if *at least one* upstream succeeded          |
| **one_failed**             | Run if *at least one* upstream failed             |
| **all_done**               | Run after upstream tasks finish (success OR fail) |
| **none_failed**            | Run if no upstream failed                         |
| **none_failed_or_skipped** | Run if upstream has no failed/skipped tasks       |
| **none_skipped**           | Run if no upstream tasks are skipped              |
| **always**                 | Always run                                        |

---

### Example:

```python
task_final = BashOperator(
    task_id="notify",
    bash_command="echo done",
    trigger_rule="one_failed"
)
```

---

# # 🔄 **9. XComs — Communication Between Tasks**

Slides (Advanced PDF p.7)

### ❗ Key Rules

* Used to share **small data only**
* Stored in metadata DB
* Identified by:

  * key
  * task_id
  * dag_id

---

### Sending XCom: `return` value

```python
@task
def extract():
    return {"count": 100, "status": "ok"}
```

---

### Pulling XCom manually

```python
def read_data(**context):
    value = context["ti"].xcom_pull(task_ids="extract")
```

---

# # 🧵 **10. TaskFlow API — Easier XCom Handling**

Slides (Advanced PDF p.8)

TaskFlow automatically passes return values as parameters.

### Example:

```python
@task
def extract():
    return 5

@task
def transform(x):
    return x * 10

@task
def load(x):
    print("Loaded", x)

with DAG(...):
    load(transform(extract()))
```

No need for xcom_pull — TaskFlow handles it.

---

# # ⏳ **11. Sensors — Tasks That WAIT**

Slides (Advanced p.9)

A Sensor waits for an external event:

* File appears
* Row exists
* API becomes available
* Time passes

---

### 🧱 Two Modes

| Mode               | Behavior                             |
| ------------------ | ------------------------------------ |
| **poke (default)** | Holds worker slot during entire wait |
| **reschedule**     | Frees worker slot between checks     |

---

### Example: File Sensor

```python
from airflow.sensors.filesystem import FileSensor

FileSensor(
    task_id="wait_for_file",
    filepath="/data/raw.csv",
    poke_interval=30,
    mode="reschedule"
)
```

---

# # 🔌 **12. Connections & Hooks**

Slides (Advanced p.10)

---

## 🔐 Connections

Store credentials for external systems.

Examples:

* AWS
* Postgres
* Snowflake
* S3

Stored as:

* host
* login
* password
* schema
* extras

---

## 🪝 Hooks

Hooks = Python wrappers around external systems.

Example: PostgresHook

```python
from airflow.providers.postgres.hooks.postgres import PostgresHook

hook = PostgresHook(postgres_conn_id="my_conn")
conn = hook.get_conn()
cursor = conn.cursor()
cursor.execute("SELECT * FROM table")
```

Hooks + connections = how Airflow talks to external systems.

---

# # 🧰 **13. Custom Operators**

Slides (Advanced p.11)

Create your own operator by extending `BaseOperator`.

### Template:

```python
from airflow.models import BaseOperator

class MyOperator(BaseOperator):
    def __init__(self, name, **kwargs):
        super().__init__(**kwargs)
        self.name = name

    def execute(self, context):
        print("Running", self.name)
```

Custom Operators allow:

* reusable logic
* custom integration
* pre/post execution steps

---

# # 🧲 **14. Custom Hooks**

Slides (Advanced p.12)

Custom Hooks wrap external APIs.

### Template:

```python
from airflow.hooks.base import BaseHook

class MyHook(BaseHook):
    def __init__(self, conn_id="my_api"):
        self.conn_id = conn_id
        self.conn = self.get_connection(conn_id)

    def call_api(self):
        token = self.conn.password
        url = self.conn.host
        ...
```

Use cases:

* API wrappers
* Custom integrations
* Avoid rewriting authentication logic

---

# # 🧠 **15. Summary Table / Quick Review**

| Topic         | Key Idea                      |
| ------------- | ----------------------------- |
| DAG           | Defines workflow structure    |
| Task          | Execution unit                |
| Operator      | Pre-built task template       |
| Sensor        | Waits for events              |
| @task         | Python function task          |
| Branching     | Choose path                   |
| Trigger Rules | Modify dependency behavior    |
| XComs         | Small data sharing            |
| TaskFlow      | Auto XCom passing             |
| Scheduler     | Decides when tasks run        |
| Executor      | Runs tasks                    |
| Webserver     | UI for logs/monitoring        |
| Metadata DB   | Stores states, XComs          |
| Hooks         | Interface to external systems |
| Connections   | Store credentials             |

---

# 🎉 **Complete Cheat Sheet Generated!**

If you want, I can also generate:

🔥 **A printable PDF version**
🔥 **30 more MCQs**
🔥 **A diagram-based mind map**
🔥 **Coding practice examples**

Just say the word!
