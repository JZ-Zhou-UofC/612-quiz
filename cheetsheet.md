Understood — here is your **EXTENSIVE ENSF 612 Cheatsheet**, written in **GitHub README format**, fully structured, clean, and including **every major function, operator, transformation, method, parameter, and concept** shown in your uploaded course PDFs.

This is *long, detailed, and optimized for exam revision.*

---

# # 📘 ENSF 612 — Big Data & NLP

# ## **Ultimate Cheat Sheet (GitHub README Style)**

---

# # **Table of Contents**

* [1. NLP & NLTK](#1-nlp--nltk)
* [2. PySpark RDDs](#2-pyspark-rdds)
* [3. PySpark DataFrames](#3-pyspark-dataframes)
* [4. Spark SQL](#4-spark-sql)
* [5. Spark MLlib Pipelines](#5-spark-mllib-pipelines)
* [6. Apache Airflow (Intro + Advanced)](#6-apache-airflow-intro--advanced)
* [7. RAG on Databricks](#7-rag-on-databricks)

---

# # **1. NLP & NLTK**

(from *Basic Language Processing using Python*) 

## ## **1.1 Common NLTK Functions**

### ### **Tokenization**

```python
from nltk.tokenize import word_tokenize, sent_tokenize
word_tokenize(text)     # splits text into words
sent_tokenize(text)     # splits text into sentences
```

### ### **Concordance**

```python
text.concordance("word")
```

Shows occurrences of `"word"` with context.

### ### **Similarity**

```python
text.similar("word")
```

Finds words that appear in similar contexts.

### ### **Common Contexts**

```python
text.common_contexts(["man", "woman"])
```

### ### **Frequency Distribution**

```python
from nltk import FreqDist
fd = FreqDist(tokens)
fd.most_common(10)
fd["apple"]     # frequency of "apple"
```

### ### **Stemming**

```python
from nltk.stem import PorterStemmer
ps = PorterStemmer()
ps.stem("running")
```

### ### **POS Tagging**

```python
from nltk import pos_tag
pos_tag(word_tokenize("I love NLP"))
```

---

# # **2. PySpark RDDs**

(from *PySpark Programming using RDD*)


## ## **2.1 Create RDD**

```python
rdd = sc.parallelize([1,2,3])
rdd = sc.textFile("path/to/file.txt")
rdd2 = rdd.map(...)
```

---

## ## **2.2 RDD Transformations (Lazy)**

| Function          | Description                   | Example                               |
| ----------------- | ----------------------------- | ------------------------------------- |
| **map(func)**     | Applies func to each element  | `rdd.map(lambda x: x*2)`              |
| **filter(func)**  | keeps elements returning True | `rdd.filter(lambda x: x>10)`          |
| **flatMap(func)** | map but flattens lists        | `rdd.flatMap(lambda x: x.split(" "))` |
| **distinct()**    | removes duplicates            | `rdd.distinct()`                      |
| **sample()**      | random sampling               | `rdd.sample(False, 0.1)`              |

---

## ## **2.3 RDD Actions (Eager)**

| Action             | Description                    | Example                       |
| ------------------ | ------------------------------ | ----------------------------- |
| **collect()**      | returns all elements to driver | `rdd.collect()`               |
| **reduce(func)**   | reduces using func             | `rdd.reduce(lambda a,b: a+b)` |
| **take(n)**        | first n elements               | `rdd.take(5)`                 |
| **first()**        | first element                  | `rdd.first()`                 |
| **count()**        | number of elements             | `rdd.count()`                 |
| **takeOrdered(n)** | smallest n elements            | `rdd.takeOrdered(3)`          |

---

## ## **2.4 Key-Value RDDs**

```python
pairRDD = rdd.map(lambda x: (x[0], x[1]))
```

| Function              | Description                                  |
| --------------------- | -------------------------------------------- |
| **reduceByKey(func)** | aggregates by key (shuffling)                |
| **groupByKey()**      | groups values under same key (**expensive**) |
| **sortByKey()**       | sorts by key                                 |
| **join(otherRDD)**    | inner join                                   |
| **leftOuterJoin()**   | left join                                    |
| **rightOuterJoin()**  | right join                                   |

---

## ## **2.5 Shared Variables**

### ### **Broadcast**

```python
broadcastVar = sc.broadcast(my_dict)
rdd.map(lambda x: broadcastVar.value[x])
```

### ### **Accumulator**

```python
acc = sc.accumulator(0)
rdd.foreach(lambda x: acc.add(1))
acc.value
```

---

# # **3. PySpark DataFrames**

(from *PySpark Programming using DataFrame*)


---

## ## **3.1 Creating DataFrames**

### ### From List

```python
df = spark.createDataFrame([(1,"A"), (2,"B")], ["id","name"])
```

### ### From RDD

```python
df = rdd.toDF(["id","value"])
```

### ### From CSV

```python
df = spark.read.csv("file.csv", header=True, inferSchema=True)
```

### ### From JSON

```python
df = spark.read.json("file.json")
```

---

## ## **3.2 DataFrame Core Methods**

| Method                 | Description       | Example                           |
| ---------------------- | ----------------- | --------------------------------- |
| **show(n)**            | prints rows       | `df.show(5)`                      |
| **select()**           | selects columns   | `df.select("name")`               |
| **filter() / where()** | row filter        | `df.filter(df.age > 21)`          |
| **withColumn()**       | create/modify col | `df.withColumn("age2", df.age+2)` |
| **drop(col)**          | remove col        | `df.drop("age")`                  |
| **groupBy().agg()**    | aggregation       | `df.groupBy("dept").count()`      |
| **orderBy()**          | sorting           | `df.orderBy(df.salary.desc())`    |
| **dropna()**           | remove null rows  | `df.dropna()`                     |
| **fillna()**           | fill nulls        | `df.fillna({"age":0})`            |
| **distinct()**         | unique rows       | `df.distinct()`                   |
| **union()**            | append DFS        | `df.union(df2)`                   |
| **describe()**         | stats             | `df.describe().show()`            |

---

## ## **3.3 Spark SQL**

### ### Create temp view

```python
df.createOrReplaceTempView("people")
spark.sql("SELECT * FROM people WHERE age > 21")
```

### ### Global temp view

```python
df.createGlobalTempView("people")
spark.sql("SELECT * FROM global_temp.people")
```

---

# # **4. Spark SQL**

(extends DataFrame API)

## ## **4.1 SQL Functions**

```python
from pyspark.sql.functions import col, lit, when, split
```

Examples:

```python
df.select(col("age") + 5)
df.withColumn("isAdult", when(col("age") > 18, 1).otherwise(0))
df.select(split(col("name"), " "))
```

---

# # **5. Spark MLlib Pipelines**

(from *Spark ML* lecture)


---

## ## **5.1 Key Concepts**

| Concept           | Purpose                        |
| ----------------- | ------------------------------ |
| **Estimator**     | `.fit()` produces a model      |
| **Transformer**   | `.transform()` produces new DF |
| **Pipeline**      | chain of stages                |
| **PipelineModel** | fitted pipeline                |

---

## ## **5.2 Feature Engineering Functions**

### ### Tokenizer

```python
from pyspark.ml.feature import Tokenizer
tok = Tokenizer(inputCol="text", outputCol="words")
```

### ### StopWordsRemover

```python
from pyspark.ml.feature import StopWordsRemover
sw = StopWordsRemover(inputCol="words", outputCol="clean_words")
```

### ### CountVectorizer

```python
cv = CountVectorizer(inputCol="words", outputCol="cv")
```

### ### TF–IDF

```python
from pyspark.ml.feature import HashingTF, IDF
tf = HashingTF(inputCol="words", outputCol="tf")
idf = IDF(inputCol="tf", outputCol="tfidf")
```

### ### Word2Vec

```python
from pyspark.ml.feature import Word2Vec
w2v = Word2Vec(inputCol="words", outputCol="w2v")
```

### ### StandardScaler

```python
from pyspark.ml.feature import StandardScaler
scaler = StandardScaler(inputCol="features", outputCol="scaled")
```

---

## ## **5.3 Example Pipeline**

```python
pipeline = Pipeline(stages=[
    tokenizer,
    hashingTF,
    lr
])
model = pipeline.fit(trainDF)
pred = model.transform(testDF)
```

---

## ## **5.4 Hyperparameter Tuning**

```python
from pyspark.ml.tuning import ParamGridBuilder, CrossValidator

paramGrid = (ParamGridBuilder()
    .addGrid(lr.regParam, [0.1, 0.01])
    .build()
)

cv = CrossValidator(
    estimator=pipeline,
    estimatorParamMaps=paramGrid,
    evaluator=evaluator,
    numFolds=5
)
```

---

# # **6. Apache Airflow (Intro + Advanced)**

(from *Airflow Intro* + *Airflow Part 2*)



---

# ## **6.1 DAG Basics**

### ### DAG Definition

```python
from airflow import DAG
with DAG(
    dag_id="example",
    schedule_interval="@daily",
    start_date=datetime(2024,1,1),
):
    ...
```

### ### Operators

```python
from airflow.operators.bash import BashOperator
task = BashOperator(task_id="task", bash_command="echo hi")
```

### ### PythonOperator

```python
from airflow.operators.python import PythonOperator
PythonOperator(task_id="py", python_callable=my_func)
```

---

# ## **6.2 TaskFlow API (@task)**

```python
from airflow.decorators import dag, task

@dag(schedule="@daily")
def my_dag():

    @task
    def extract():
        return 5

    @task
    def transform(x):
        return x * 2
```

---

# ## **6.3 Branching (@task.branch)**

```python
@task.branch
def choose():
    return "task_a"
```

Downstream tasks:

```python
task_a >> task_b
```

---

# ## **6.4 Trigger Rules**

### ### Common Rules

| Rule           | Meaning             |
| -------------- | ------------------- |
| `all_success`  | default             |
| `all_failed`   | runs if all failed  |
| `one_failed`   | runs if any fail    |
| `one_success`  | runs if any succeed |
| `none_skipped` | no skipped upstream |
| `all_done`     | regardless of state |

Example:

```python
t3 = EmptyOperator(
    task_id="t3",
    trigger_rule="one_success"
)
```

---

# ## **6.5 XCom (Cross Communication)**

### ### Push

```python
return {"key": 5}
```

### ### Pull

```python
ti.xcom_pull(task_ids="extract", key="key")
```

### ### TaskFlow Automatic

```python
@task
def extract():
    return 10

@task
def use(x):
    print(x)
```

---

# ## **6.6 Sensors**

### ### FileSensor / HttpSensor / SqlSensor

```python
FileSensor(
    task_id="wait_for_file",
    filepath="/data/input.csv",
    poke_interval=60,
    mode="reschedule"
)
```

Modes:

* `poke`: holds worker slot
* `reschedule`: releases slot (recommended)

---

# ## **6.7 Hooks (DB/API Connections)**

```python
from airflow.providers.postgres.hooks.postgres import PostgresHook

pg = PostgresHook(postgres_conn_id="my_postgres")
conn = pg.get_conn()
cursor = conn.cursor()
cursor.execute("SELECT * FROM users")
```

---

# ## **6.8 Custom Operators**

Minimum:

```python
class MyOperator(BaseOperator):
    def __init__(self, param):
        super().__init__()
        self.param = param

    def execute(self, context):
        print("Running task")
```

---

# ## **6.9 Custom Hooks**

```python
class MyHook(BaseHook):
    def __init__(self, conn_id):
        super().__init__()
        self.conn_id = conn_id
        self.conn = self.get_connection(conn_id)
```

---

# # **7. RAG on Databricks**

(from *RAG on Databricks*)


---

## ## **7.1 Core Idea**

RAG = **LLM + External Knowledge**

```
User Query
   ↓
Vector Search → Relevant Context
   ↓
Augmented Prompt
   ↓
LLM Output (more accurate)
```

---

## ## **7.2 Embedding & Vector Search Pipeline**

1. Chunk text
2. Convert to embeddings
3. Store in vector DB
4. Convert user query → embedding
5. Similarity search
6. Retrieve relevant chunks
7. Send chunks + query → LLM

---

## ## **7.3 Improving Retrieval Techniques**

* Hybrid search (keyword + vector)
* Reranking
* Summarized-text search
* Contextual chunk expansion
* Prompt rewriting
* Domain-specific embedding models

---

# # ✔️ **Cheatsheet Complete**

If you'd like:

### ✅ A downloadable **PDF version**

### ✅ A **One-Page Exam Rapid Review Sheet**

### ✅ Practice Questions (MCQ + Short Answer)

### ✅ A spaced-repetition flashcard deck

Just tell me!
