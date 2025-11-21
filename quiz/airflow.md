Below is a **GitHub-README-style study guide** containing **30 multiple-choice questions**, **immediate answers**, and **clear explanations** — all based on **Topic 2: What Airflow Is & Why It Exists** from your slides (Intro PDF page 3). 

You can copy + paste this into a README.md file.

---

# 📘 Apache Airflow — Topic 2: *What Airflow Is & Why It Exists*

### **30 MCQs with Answers + Explanations**

---

## ## 📚 **Multiple Choice Questions**

---

### **1. What is Apache Airflow primarily used for?**

A. Storing data
B. Orchestrating workflows
C. Running machine learning models
D. Replacing Python scripts

**Answer: B**
**Explanation:** Airflow orchestrates workflows (scheduling, running, monitoring). It does *not* process or store data. (Slide page 3) 

---

### **2. What core concept represents a workflow in Airflow?**

A. Table
B. DataFrame
C. DAG
D. File

**Answer: C**
**Explanation:** Airflow workflows are implemented as DAGs (Directed Acyclic Graphs). (Page 3) 

---

### **3. Why was Airflow created?**

A. To replace databases
B. To orchestrate complex data pipelines that cron jobs couldn’t handle
C. To replace Spark
D. To build front-end apps

**Answer: B**
**Explanation:** Cron jobs fail with complex dependencies, retries, and monitoring. Airflow solves this.

---

### **4. Airflow workflows are written in what language?**

A. Java
B. Python
C. C++
D. SQL

**Answer: B**
**Explanation:** DAG definitions and tasks are authored in Python. (Page 3) 

---

### **5. Airflow is best described as a ____?**

A. Visualization engine
B. Data warehouse
C. Workflow orchestrator
D. Real-time streaming platform

**Answer: C**
**Explanation:** Airflow orchestrates (controls) when and how tasks run.

---

### **6. What major Airflow component visually monitors tasks?**

A. Scheduler
B. Webserver
C. Executor
D. Worker

**Answer: B**
**Explanation:** The webserver provides the UI for DAGs, logs, task views. (Page 4) 

---

### **7. Which component decides when to run tasks?**

A. Metadata DB
B. Webserver
C. Scheduler
D. Sensor

**Answer: C**
**Explanation:** The scheduler determines when tasks should run based on DAG timing.

---

### **8. Which component runs tasks?**

A. Executor
B. Scheduler
C. DAG folder
D. Webserver

**Answer: A**
**Explanation:** Executors dispatch tasks to workers. (Page 4) 

---

### **9. What is a DAG composed of?**

A. Processes
B. Machines
C. Tasks
D. Tables

**Answer: C**
**Explanation:** A DAG is a collection of tasks with dependencies. (Page 5) 

---

### **10. Airflow tasks represent:**

A. Units of execution
B. Python classes
C. Files on disk
D. Database tables

**Answer: A**
**Explanation:** A task is the smallest unit of work in Airflow.

---

### **11. Why does Airflow use DAGs instead of loops?**

A. DAGs look nicer
B. DAGs prevent infinite cycles
C. DAGs run faster
D. It is required by Python

**Answer: B**
**Explanation:** DAG = Directed Acyclic Graph → ensures no infinite loops.

---

### **12. Airflow is NOT meant for:**

A. Scheduling tasks
B. Orchestrating pipelines
C. Storing data
D. Monitoring tasks

**Answer: C**
**Explanation:** Airflow does not store or warehouse data.

---

### **13. Airflow tasks can run in which languages?**

A. Only Python
B. Any language (bash, SQL, Python, etc.)
C. Only Java
D. Only SQL

**Answer: B**
**Explanation:** Tasks can execute scripts in any language via operators.

---

### **14. Which term describes “when a task should run following upstream tasks”?**

A. Trigger interval
B. Dependency rule
C. Scheduling pattern
D. Trigger rule

**Answer: D**
**Explanation:** Trigger rules define how upstream states affect execution.

---

### **15. Which is a reason Airflow replaced cron jobs?**

A. Cron is too fast
B. Cron cannot visualize dependencies
C. Cron requires Python
D. Cron uses too much memory

**Answer: B**
**Explanation:** Cron lacks dependency and monitoring capabilities.

---

### **16. Airflow ensures tasks with dependencies run in what order?**

A. Alphabetical
B. Random
C. Defined DAG order
D. Parallel only

**Answer: C**
**Explanation:** DAG edges specify execution order.

---

### **17. What kind of system is Airflow in modern data engineering?**

A. Transformation engine
B. Storage engine
C. Orchestration engine
D. SQL engine

**Answer: C**

---

### **18. Airflow is best used for:**

A. Real-time low-latency streaming
B. Batch workflows
C. GPU-based ML training
D. Hosting websites

**Answer: B**
**Explanation:** Airflow is *not* real-time; it’s for scheduled batch jobs.

---

### **19. Airflow DAG files are stored where?**

A. On Airflow’s API
B. In the metadata DB
C. In the DAGs folder
D. Inside the executor

**Answer: C**
**Explanation:** All DAG code lives inside the DAG folder. (Page 4) 

---

### **20. Airflow tasks should be:**

A. Long-running in-memory computations
B. Idempotent and retry safe
C. Multi-threaded loops
D. Written in Java by default

**Answer: B**
**Explanation:** Tasks must be retryable and safe to run multiple times.

---

### **21. What is one major benefit of Airflow’s UI?**

A. Write SQL queries
B. Monitor DAG runs
C. Edit Python code directly
D. Manage cloud billing

**Answer: B**
**Explanation:** The UI is for insight into DAGs, tasks, logs.

---

### **22. Airflow stores task state information in:**

A. JSON files
B. The metadata database
C. Worker logs only
D. Environment variables

**Answer: B**
**Explanation:** The metadata DB tracks all DAG/task states. (Page 4) 

---

### **23. Why are tasks separated from DAGs?**

A. For UI rendering
B. To allow parallel and distributed execution
C. To reduce Python imports
D. For faster cron compatibility

**Answer: B**

---

### **24. Which is a key Airflow advantage?**

A. No need for Python
B. Automatic SQL optimization
C. Clear dependency graph visualization
D. Real-time streaming

**Answer: C**

---

### **25. Airflow integrates with:**

A. Only Snowflake
B. Only Databricks
C. Many systems via providers
D. Only AWS

**Answer: C**
**Explanation:** Airflow includes hundreds of provider integrations.

---

### **26. A DAG is considered “acyclic” because:**

A. It moves only forward
B. It uses only Python operators
C. It runs only once
D. It uses YAML configuration

**Answer: A**
**Explanation:** “Directed Acyclic Graph” prevents backward loops.

---

### **27. Which problem does Airflow solve?**

A. Storing petabyte-scale data
B. Scheduling and orchestrating multi-step pipelines
C. Replacing container orchestrators
D. Visualizing dashboards

**Answer: B**

---

### **28. Airflow tasks are:**

A. Always synchronous
B. Potentially distributed across workers
C. Only local processes
D. Only database queries

**Answer: B**

---

### **29. What tool does Airflow rely on for user interaction?**

A. Terminal
B. Webserver UI
C. JSON logs
D. Notebook interface

**Answer: B**

---

### **30. Why is Python ideal for defining workflows?**

A. It’s the fastest language
B. It has simple syntax and integrates well with operators
C. Airflow cannot use other languages
D. It compiles to C

**Answer: B**

---

# ✅ **All 30 Questions Completed**

This set is fully based on your official course slides and aligns perfectly with ENSF 612 expectations.

---

# Want more?

I can also generate:

✔ **Flashcards**
✔ **Another set of 30 harder MCQs**
✔ **DAG-building coding exercises**
✔ **A printable PDF version**

Just tell me!

Below are **20 NEW MCQs on Airflow**, focusing specifically on **how functions, operators, sensors, XComs, TaskFlow, branching, trigger rules, hooks, and scheduler/executor behaviors are used**.

Format: **GitHub README**, with **answers + full explanations**.

---

# 📘 **Apache Airflow — 20 Function-Focused MCQs**

### *Usage of Operators, Sensors, XComs, TaskFlow, Branching, Hooks, Scheduler, Executor*

---

# ## ❓ Multiple Choice Questions (with Answers + Explanations)

---

### **1. What does `PythonOperator(python_callable=my_func)` do?**

A) Runs Python in a virtual machine
B) Executes the function immediately when DAG loads
C) Schedules Airflow to call `my_func()` during task execution
D) Converts Python to SQL

**Answer: C**
**Explanation:** Airflow does NOT execute functions at DAG load time. `PythonOperator` stores the callable and executes it only when the task runs.

---

### **2. The function passed to `PythonOperator` must:**

A) Return JSON only
B) Contain no parameters
C) Accept `**kwargs` if it needs context
D) Be an async function

**Answer: C**
**Explanation:** Airflow injects runtime context using keyword arguments (`**context`). This is how you access XComs, task instance, execution date, etc.

---

### **3. What does the `bash_command` parameter in `BashOperator` do?**

A) Executes Python code
B) Validates syntax
C) Runs the provided command string inside a shell
D) Executes SQL

**Answer: C**
**Explanation:** `bash_command="ls -l"` executes exactly that command on worker machines.

---

### **4. What does the operator syntax `task1 >> task2` do?**

A) Runs tasks in parallel
B) Declares task2 must run *after* task1
C) Skips task1
D) Merges tasks

**Answer: B**
**Explanation:** It sets a downstream dependency so `task1` must finish before `task2` runs.

---

### **5. In branching, the `@task.branch` function must return:**

A) A Boolean
B) A Python object
C) A task_id string (or list of task_ids)
D) A DAG object

**Answer: C**
**Explanation:** Airflow decides which task(s) to run based on the task_id(s) returned. All non-selected downstream tasks are marked as `skipped`.

---

### **6. What happens to tasks not chosen by a Branch task?**

A) They fail
B) They are executed later
C) They are skipped
D) They loop back to the start

**Answer: C**
**Explanation:** Branching enforces deterministic paths. Unchosen tasks get `skipped`.

---

### **7. What does a trigger rule of `"all_done"` do?**

A) Runs only if all upstream succeed
B) Runs even if upstream tasks failed or were skipped
C) Never runs automatically
D) Runs only if all upstream failed

**Answer: B**
**Explanation:** `"all_done"` means ANY upstream state (success, fail, skip) still allows the task to execute.

---

### **8. What does `trigger_rule="one_failed"` mean?**

A) Task only runs when all tasks fail
B) Skips if any task fails
C) Runs if at least one upstream task failed
D) Runs only if none fail

**Answer: C**
**Explanation:** This is used in failover or error notification logic.

---

### **9. What is the main purpose of XCom?**

A) Storing DAG files
B) Communication between Airflow workers
C) Passing small pieces of data between tasks
D) Logging system events

**Answer: C**
**Explanation:** XCom stands for *cross communication* and holds small values returned or pushed by tasks.

---

### **10. Using TaskFlow API, returning a value from a `@task` function:**

A) Does nothing
B) Writes to local disk
C) Automatically pushes it to XCom
D) Sends an email

**Answer: C**
**Explanation:** TaskFlow abstracts XCom handling, so `return x` becomes an XCom push automatically.

---

### **11. What does `ti.xcom_pull(task_ids="extract")` do?**

A) Deletes XCom entries
B) Retrieves the return value from the `extract` task
C) Runs the extract task again
D) Clears downstream dependencies

**Answer: B**
**Explanation:** Pulling retrieves previously pushed values (via return or explicit push).

---

### **12. What does a Sensor do?**

A) Runs SQL queries
B) Waits for an external event or condition
C) Converts CSV to Parquet
D) Schedules DAGs

**Answer: B**
**Explanation:** Sensors block execution until something becomes true (file exists, partition ready, API available).

---

### **13. In a Sensor, `poke_interval=30` means:**

A) It retries 30 times
B) It runs every 30 DAG runs
C) It checks the condition every 30 seconds
D) Waits exactly 30 minutes before running

**Answer: C**
**Explanation:** A “poke” is a single check for the condition.

---

### **14. What is the benefit of Sensor `mode="reschedule"`?**

A) Makes the sensor run faster
B) Frees worker slots between checks
C) Skips failures
D) Retries immediately

**Answer: B**
**Explanation:** `reschedule` returns the worker to the pool, preventing wasted resources during long waits.

---

### **15. What does a Hook do?**

A) Defines a DAG
B) Executes tasks
C) Provides reusable wrappers for external systems (DBs, APIs, cloud services)
D) Determines task states

**Answer: C**
**Explanation:** Hooks give a Python abstraction layer over external systems (PostgresHook, S3Hook, etc.)

---

### **16. In a `PostgresHook`, what does `get_conn()` return?**

A) A SQL file
B) A database connection object
C) A DAG run ID
D) A trigger rule

**Answer: B**
**Explanation:** `get_conn()` gives you a live DB connection you can use to run queries.

---

### **17. What does the Airflow Scheduler do?**

A) Execute tasks directly
B) Monitor workers only
C) Determine *when* tasks should run
D) Update metadata database only

**Answer: C**
**Explanation:** The scheduler interprets DAG structure + schedule interval and queues tasks accordingly.

---

### **18. What does the Executor do?**

A) Schedules tasks
B) Runs tasks on workers
C) Stores DAGs
D) Validates code

**Answer: B**
**Explanation:** Executors dispatch tasks to worker processes (Local, Celery, Kubernetes executors).

---

### **19. In TaskFlow API, what does this do?**

`result = transform(extract())`
A) Runs extract and skips transform
B) Builds a dependency chain: extract → transform
C) Runs both immediately
D) Removes XCom

**Answer: B**
**Explanation:** TaskFlow uses functional composition; calling a task with another task creates a dependency graph.

---

### **20. What is the purpose of `@dag()` decorator?**

A) Creates a new worker
B) Enables defining a DAG using a Python function
C) Runs tasks instantly
D) Deletes DAG metadata

**Answer: B**
**Explanation:** The decorator marks a function as a DAG factory and allows cleaner DAG definitions using TaskFlow API.

---

# 🎉 Want another 20?

I can generate:

🔥 **20 harder MCQs (Exam style)**
🔥 **20 scenario-based MCQs (debugging DAGs, XCom issues, branching traps)**
🔥 **20 code-completion MCQs**

Just tell me!
